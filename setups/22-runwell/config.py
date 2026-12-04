"""Setup 22 — Orbit Digital (International / US): AI automation kits for small businesses, agencies and operators.
Concept: canvas-pro. Professional catalog + conversion-focused product pages (one per kit) + walkthrough video."""
import json
import os
from html import escape
import filegen

BRAND = dict(
    name="Orbit Digital", wordmark="orbit digital", domain="orbitdigital.co", market="intl", concept="canvas-pro",
    extra_fonts=["Plus Jakarta Sans:wght@500;600;700;800"],
    tagline="AI automation kits that keep your business in motion",
    promise="16 ready-to-build AI automation kits for sales, marketing, support and operations — each with a workflow map, build guide for Zapier, Make or n8n, AI prompts, test checklist and guardrails.",
    name_story="'Orbit' — automations that circle your business nonstop, in the background, while you do the real work.",
    primary="#2E5BFF", accent="#14B88F", highlight="#DCE3FF", green="#14B88F", ink="#0E1116", paper="#F6F7F9", soft="#EEF2FF",
    display_font="Plus Jakarta Sans", jpeg=True, handle="@orbitdigital.co",
    support="Questions? Reply to your receipt email — we answer within 1 business day (US Eastern).",
    license_note="Single-business licence: use the kits in your own business, or build them for your clients. Reselling or sharing the kit files is not allowed.",
    contact_line="hello@orbitdigital.co",
    banner_line="Your business, [[on autopilot.]]",
    banner_sub="16 AI automation kits for sales, marketing, support & ops",
    banners={"og-image": (1200, 630), "linkedin-banner": (1584, 396), "x-header": (1500, 500)},
)

CATEGORIES = {"start": "Start here", "sales": "Sales & CRM", "marketing": "Marketing", "support": "Customer Support", "ops": "Operations"}
CAT_STYLE = {"start": ("#2E5BFF", "#FFFFFF", "#DCE3FF"), "sales": ("#14B88F", "#FFFFFF", "#CDF3E5"), "marketing": ("#FF6B4A", "#FFFFFF", "#FFDCCD"),
             "support": ("#7A4DFF", "#FFFFFF", "#E4D7FF"), "ops": ("#E0A100", "#0E1116", "#FFEDB8")}

TOOLS = "Zapier, Make or n8n · any major AI model (OpenAI, Anthropic, Google) · your existing apps"

# slug, name, cat, price, mrp, tagline, nodes(4), setup, level, steps(6), prompt, fields, checks, outcomes, badge
K = [
    ("ai-lead-enrichment-routing", "AI Lead Enrichment & Routing", "sales", 49, 99, "Score, enrich and route every inbound lead in seconds.",
     [("form", "New lead from form"), ("ai", "AI summarizes need + fit score"), ("crm", "CRM record + owner"), ("chat", "Alert to the right rep")], "2–3 hrs", "Intermediate",
     ["Map your form fields and CRM fields (name, company, role, need, budget, timeline, source).", "Trigger on new form submission; normalize email, phone and company name.",
      "Send the message to the AI step with the scoring prompt; ask for strict JSON output.", "Create/update the CRM contact with summary, fit score (A/B/C) and source.",
      "Route by rules: A-leads to senior rep + instant alert, B to queue, C to nurture list.", "Log every run to a sheet; review 20 leads by hand in week 1 to tune the prompt."],
     'Return JSON only: {"summary": "<one sentence>", "need": "", "budget": "stated amount or unknown", "timeline": "", "fit": "A|B|C", "reason": "<why>"}. Score A only if need AND budget or timeline are stated. Do not guess missing data. Lead message: {{message}}',
     "name, email, company, role, message, source, fit, owner", ["Scores match a human on 20 sample leads", "No data is invented when fields are missing", "Leads are never dropped when the AI step fails (fallback route)"],
     ["Faster first response to good leads", "Clean CRM records", "Reps focus on A-leads"], "Best seller"),
    ("instant-lead-responder", "Instant Lead Responder", "sales", 39, 79, "A personal, accurate first reply within minutes — reviewed or auto-sent.",
     [("form", "Lead submits form"), ("ai", "AI drafts tailored reply"), ("check", "Approve (or auto-send rules)"), ("mail", "Email sent + logged")], "1–2 hrs", "Beginner",
     ["Write an 'offer facts' block: services, prices or ranges, booking link, hours.", "Trigger on new lead; pass the message + offer facts to the AI step.",
      "Generate a short reply that answers their question and offers one next step.", "Choose mode: draft-for-approval (recommended) or auto-send for simple FAQs only.",
      "Send from your business inbox with signature and unsubscribe/opt-out line where required.", "Log replies and bookings to measure response time and booked calls."],
     "Using ONLY these offer facts: {{facts}}, write a reply under 110 words to this inquiry: {{message}}. Answer their question, suggest one next step with this link: {{booking_link}}. No discounts or promises not in the facts.",
     "name, email, message, draft, status, sent_at", ["Replies only use facts you provided", "Pricing never invented", "Opt-out respected"], ["Replies in minutes, not hours", "Consistent tone", "More booked calls"], None),
    ("call-notes-crm-updater", "Call Notes → CRM Updater", "sales", 39, 79, "Turn call transcripts into CRM notes, next steps and follow-up drafts.",
     [("cal", "Call ends · transcript ready"), ("ai", "AI extracts notes + next steps"), ("crm", "Deal updated"), ("mail", "Follow-up draft")], "2 hrs", "Intermediate",
     ["Get transcripts from your meeting tool (with consent from all participants).", "Trigger when a transcript file/text is available.",
      "AI extracts pains, objections, decision makers, budget, next steps with dates.", "Update the matching CRM deal: stage, notes, next step, close date (if stated).",
      "Draft a follow-up email for the rep to edit and send.", "Weekly: compare AI notes with rep notes on 5 calls."],
     "From this sales call transcript, return JSON: pains[], objections[], decision_makers[], budget (or null), next_steps[{task, owner, due}], deal_stage_suggestion. Only include what was said. Transcript: {{transcript}}",
     "deal_id, pains, objections, next_steps, stage, follow_up_draft", ["Recording consent obtained", "Stage changes need rep approval", "Nothing invented"], ["No more lost call notes", "Accurate pipeline", "Faster follow-ups"], None),
    ("proposal-generator", "Proposal Generator", "sales", 49, 99, "From discovery notes to a branded proposal draft in one click.",
     [("form", "Discovery form done"), ("ai", "AI drafts scope + timeline"), ("doc", "Proposal doc from template"), ("check", "You review + send")], "2–3 hrs", "Intermediate",
     ["Build a proposal template (Google Docs/Word) with placeholders.", "Collect discovery answers through a form.",
      "AI drafts problem statement, scope, deliverables, timeline from your service menu only.", "Fill the template; pricing comes from your price list, not the AI.",
      "Send the draft to you for review; track status in the sheet.", "Save winning proposals as examples for the prompt."],
     "Using our service menu {{menu}} and these discovery notes {{notes}}, write: problem summary (3 sentences), recommended scope (bullets from the menu only), deliverables, timeline in weeks, assumptions. Do not set prices.",
     "client, notes, scope, price (from list), status", ["Prices from your list only", "Scope limited to services you offer", "Human review before sending"], ["Proposals same day", "Consistent quality", "Fewer pricing mistakes"], None),
    ("content-repurposing-engine", "Content Repurposing Engine", "marketing", 49, 99, "One long-form piece becomes a week of platform-ready posts.",
     [("doc", "New blog / video transcript"), ("ai", "AI cuts 10 platform pieces"), ("sheet", "Content calendar rows"), ("check", "Edit + schedule")], "1–2 hrs", "Beginner",
     ["Trigger on a new blog post (RSS) or a transcript file in a folder.", "AI creates LinkedIn posts, X posts, a carousel outline, a newsletter blurb and short-video hooks.",
      "Write each piece as a row in the content calendar with platform, date and status.", "Edit in your voice; check every fact against the source.",
      "Schedule with your social tool.", "Track saves/shares; feed the best formats back into the prompt."],
     "From this source {{content}}, create: 3 LinkedIn posts (≤200 words), 3 X posts (≤270 chars), 1 carousel outline (7 slides), 1 newsletter blurb (≤90 words), 3 short-video hooks. Use only facts from the source; keep the author's voice.",
     "source_url, platform, copy, scheduled_for, status", ["Facts only from the source", "Credit original sources", "A human edits before posting"], ["A week of posts per article", "Consistent publishing", "More reach from existing work"], "Popular"),
    ("seo-brief-generator", "SEO Content Brief Generator", "marketing", 39, 79, "Keyword in, writer-ready brief out — intent, outline, FAQs.",
     [("sheet", "Keyword added to sheet"), ("ai", "AI drafts intent + outline"), ("doc", "Brief doc created"), ("chat", "Writer notified")], "1–2 hrs", "Beginner",
     ["List target keywords in a sheet with audience and product notes.", "Trigger on a new row; send keyword + notes to the AI step.",
      "Generate search intent, H2/H3 outline, FAQs, internal-link ideas and a CTA.", "Create a brief doc from a template and link it in the sheet.",
      "Notify the writer; set a due date.", "After publishing, record rankings/traffic in the sheet (from your own analytics)."],
     "Keyword: {{keyword}}. Audience: {{audience}}. Our product: {{product}}. Write a content brief: search intent, angle, H2/H3 outline, 5 FAQs, 3 internal-link ideas from {{pages}}, CTA. Do not invent statistics — mark places that need a sourced number.",
     "keyword, intent, brief_url, writer, due, status", ["No invented statistics", "Outline matches search intent", "Brief reviewed by an editor"], ["Faster briefs", "Consistent articles", "Less writer back-and-forth"], None),
    ("social-scheduler-pipeline", "Social Post Approval Pipeline", "marketing", 39, 79, "Drafts, approvals and scheduling — without the group-chat chaos.",
     [("sheet", "Idea added to board"), ("ai", "AI drafts copy variants"), ("check", "Approver signs off"), ("cal", "Scheduled + logged")], "1–2 hrs", "Beginner",
     ["Create an ideas sheet/board: idea, platform, asset link, due date, status.", "AI drafts 2 copy variants per idea in your brand voice.",
      "Send to the approver with Approve/Changes buttons (form or chat).", "On approval, schedule in your social tool or add to the publishing queue.",
      "Log the post URL and date.", "Monthly: review top posts and update the voice guide."],
     "Brand voice: {{voice}}. Write 2 variants for {{platform}} about {{idea}} (≤{{limit}} characters), each with a hook in the first line and one CTA. No claims we can't prove.",
     "idea, platform, variant_a, variant_b, approver, status", ["Every post approved by a person", "Claims are provable", "Brand voice guide followed"], ["Fewer missed posts", "Clear approvals", "On-brand copy"], None),
    ("ai-support-ticket-triage", "AI Support Ticket Triage", "support", 49, 99, "Classify, prioritize and route tickets — with a suggested reply.",
     [("mail", "New ticket / email"), ("ai", "AI: topic, urgency, sentiment"), ("crm", "Tagged + routed"), ("chat", "Suggested reply for agent")], "2–3 hrs", "Intermediate",
     ["List your ticket categories and urgency rules (e.g. billing, bug, how-to, cancel).", "Trigger on new ticket in your help desk or support inbox.",
      "AI returns category, urgency, sentiment and a suggested reply from your help docs.", "Tag and route in the help desk; urgent tickets alert on-call.",
      "Agents edit and send — no auto-send for refunds, legal or account issues.", "Weekly: check 20 tickets for misroutes; adjust categories."],
     'Classify this ticket. Return JSON: {"category": one of {{categories}}, "urgency": "low|normal|high", "sentiment": "neg|neutral|pos", "suggested_reply": "<using only these docs: {{docs}}>"}. Ticket: {{ticket}}',
     "ticket_id, category, urgency, sentiment, assignee", ["Sensitive topics never auto-sent", "Misroute rate reviewed weekly", "Customer data stays in your tools"], ["Faster first response", "Right agent, first time", "Less manual sorting"], "Popular"),
    ("help-center-answer-drafts", "Help Center Answer Drafts", "support", 39, 79, "Turn repeated questions into reviewed help-center articles.",
     [("sheet", "Repeated questions log"), ("ai", "AI drafts article"), ("check", "Support lead reviews"), ("doc", "Published to help center")], "1–2 hrs", "Beginner",
     ["Tag repeated questions in your help desk; export weekly to a sheet.", "Group by topic; pick the top 5 without an article.",
      "AI drafts each article from your product docs and past answers.", "Support lead reviews for accuracy; add screenshots.",
      "Publish and link the article in saved replies.", "Track whether tickets on that topic drop."],
     "Write a help-center article answering: {{question}}. Use only this source material: {{sources}}. Structure: short answer, step-by-step, troubleshooting, related links. Plain English, ≤400 words.",
     "question, count, draft_url, reviewer, published_url", ["Accuracy checked by support lead", "Screenshots current", "No undocumented features"], ["Fewer repeat tickets", "Better self-service", "Consistent answers"], None),
    ("review-feedback-analyzer", "Review & Feedback Analyzer", "support", 29, 59, "Weekly themes from reviews, surveys and support — in plain English.",
     [("form", "Reviews + survey responses"), ("ai", "AI groups themes"), ("sheet", "Theme tracker"), ("mail", "Weekly summary email")], "1 hr", "Beginner",
     ["Collect feedback you own: survey responses, support tags, your own review exports.", "Weekly, send the batch to the AI step.",
      "AI groups into themes with counts and example quotes (verbatim).", "Write themes to a tracker sheet with week number.",
      "Email a short summary to the team.", "Turn the top theme into one action each week."],
     "Group this feedback into themes. For each: theme, count, 2 verbatim quotes, suggested action. Don't merge unrelated issues; don't invent quotes. Feedback: {{batch}}",
     "week, theme, count, quotes, action", ["Quotes are verbatim", "Counts add up", "Personal data removed before sharing"], ["Know what customers say", "Prioritized fixes", "Team alignment"], None),
    ("returns-refund-workflow", "Returns & Refund Request Flow", "support", 29, 59, "Collect, check and route return requests consistently.",
     [("form", "Return request form"), ("ai", "AI checks policy fit"), ("check", "Human approves"), ("mail", "Customer updated")], "1–2 hrs", "Beginner",
     ["Write your return policy as clear rules (window, condition, exceptions).", "Use a request form: order number, item, reason, photos.",
      "AI checks the request against the policy and drafts a recommendation.", "A person approves or declines; refunds are never issued automatically.",
      "Customer gets a clear update with next steps.", "Track reasons to spot product issues."],
     "Policy: {{policy}}. Request: {{request}}. Return: eligible (yes/no/needs review), reason citing the policy rule, missing info, a polite customer message. If unsure, choose 'needs review'.",
     "order, item, reason, eligible, decision, decided_by", ["Refunds approved by a person", "Policy cited in every decision", "Reasons tracked"], ["Consistent decisions", "Faster replies", "Product insights"], None),
    ("invoice-receipt-processing", "Invoice & Receipt Processing", "ops", 49, 99, "Extract invoice data, file it and flag anything unusual.",
     [("mail", "Invoice arrives by email"), ("ai", "AI extracts vendor, totals"), ("sheet", "Ledger row + file saved"), ("check", "Flags for review")], "2–3 hrs", "Intermediate",
     ["Create a dedicated inbox/label for bills and receipts.", "Trigger on new attachment; save the file to a dated folder.",
      "AI extracts vendor, invoice number, date, due date, subtotal, tax, total, currency.", "Write a ledger row; flag duplicates, totals that don't add up, or new vendors.",
      "Flagged items go to a person; others sync to your accounting tool as drafts.", "Monthly: reconcile with your bank feed."],
     'Extract from this invoice text and return JSON: vendor, invoice_number, invoice_date, due_date, subtotal, tax, total, currency, line_items[]. Use null if missing. Do not calculate missing values. Text: {{text}}',
     "vendor, number, date, due, total, file_url, flag", ["Totals checked (subtotal + tax = total)", "Duplicates flagged", "Drafts only — a person posts to accounting"], ["Less data entry", "Fewer missed bills", "Clean records"], "Best seller"),
    ("meeting-to-tasks", "Meeting → Tasks Automation", "ops", 29, 59, "Decisions, owners and deadlines from every meeting, automatically.",
     [("cal", "Meeting transcript ready"), ("ai", "AI extracts decisions + tasks"), ("sheet", "Tasks in project tool"), ("chat", "Recap to channel")], "1 hr", "Beginner",
     ["Get transcripts with participants' consent.", "Trigger when the transcript is saved.", "AI extracts decisions, tasks (owner, due), open questions.",
      "Create tasks in your project tool; unknown owners go to the organizer.", "Post a short recap in the team channel.", "Check open tasks at the next meeting."],
     "From this transcript list: decisions[], tasks[{task, owner, due}], open_questions[]. Use 'TBD' for missing owners/dates. Don't add tasks nobody mentioned. Transcript: {{transcript}}",
     "meeting, decision, task, owner, due, status", ["Consent for transcripts", "TBD items assigned by a person", "Recap reviewed before posting"], ["No lost action items", "Clear owners", "Shorter follow-ups"], None),
    ("employee-onboarding-workflow", "Employee Onboarding Workflow", "ops", 39, 79, "Accounts, checklists and a personal welcome plan for every new hire.",
     [("form", "New hire added"), ("ai", "AI drafts 30-day plan"), ("sheet", "Checklist tasks created"), ("mail", "Welcome email")], "2 hrs", "Intermediate",
     ["Create a new-hire form: name, role, start date, manager, equipment.", "Generate a checklist for IT, manager and HR with due dates relative to start date.",
      "AI drafts a 30-day plan from the role description; manager edits.", "Send a welcome email with first-day details.",
      "Reminders for overdue checklist items.", "Collect feedback at day 30 and improve the template."],
     "Role description: {{role}}. Draft a 30-day onboarding plan: week-by-week goals, people to meet, tools to learn, a first small project. Keep it realistic; the manager will edit.",
     "hire, role, start, task, owner, due, done", ["Manager edits the plan", "Personal data handled per your HR policy", "No account access before start date"], ["Smooth first weeks", "Nothing forgotten", "Consistent experience"], None),
    ("automation-playbook", "The AI Automation Playbook", "start", 59, 119, "How to plan, build, test and maintain AI automations that don't break.",
     [("sheet", "Pick the right process"), ("ai", "Add AI where judgment helps"), ("check", "Test + human review"), ("crm", "Monitor + improve")], "Self-paced", "Beginner",
     ["Map a process: trigger, steps, decisions, outputs.", "Decide where AI helps (reading, summarizing, drafting, classifying) and where rules are better.",
      "Choose a platform: Zapier (fastest), Make (visual + flexible), n8n (self-hostable).", "Design prompts with strict output formats and 'unknown' options.",
      "Test with 20 real examples; add error paths and human review.", "Monitor runs, costs and errors monthly."],
     "You are helping design an automation. Process: {{process}}. Suggest: trigger, steps, where AI adds value, where a rule is better, human review points, failure handling. Be specific and conservative.",
     "process, trigger, ai_step, review_point, owner", ["Every automation has an owner", "Error paths exist", "Data privacy reviewed"], ["A clear build method", "Fewer broken zaps/scenarios", "Confident client delivery"], "Start here"),
    ("automation-roi-planner", "Automation ROI & Inventory Planner", "start", 29, 59, "Find the automations worth building first — and track what they save.",
     [("sheet", "List repeated tasks"), ("ai", "Score time × frequency"), ("check", "Pick top 5"), ("sheet", "Track before/after")], "30 min", "Beginner",
     ["List repeated tasks with minutes each and times per month.", "Add error-prone and customer-facing flags.",
      "The sheet calculates hours/month and a priority score.", "Match top tasks to kits in this library.",
      "Record actual minutes before and after building.", "Review monthly; retire automations that don't help."],
     "For this task: {{task}}, suggest the simplest automation: trigger, AI step (if any), action, human check. Estimate build complexity (low/med/high). Don't promise time savings.",
     "task, minutes, per_month, hours, score, kit", ["Real minutes, measured", "Before/after recorded", "Owner per automation"], ["Clear priorities", "Measured results", "Better client pitches"], None),
]

PROMPT_NOTE = "> Treat AI output as a draft. Keep a person in the loop wherever money, customer promises, personal data or legal matters are involved."


def guide(k):
    slug, name, cat, price, mrp, tag, nodes, setup, level, steps, prompt, fields, checks, outcomes, badge = k
    chain = " → ".join(f"**{t}**" for _, t in nodes)
    return (f"# {name}\n{tag}\n\n**Setup time:** {setup} · **Level:** {level}\n\n## The workflow\n{chain}\n\n{PROMPT_NOTE}\n\n"
            f"## Tools\n- Automation platform: Zapier, Make or n8n (build notes for each below)\n- AI step: any major model with structured (JSON) output\n- Your existing apps (forms, CRM, help desk, sheets, email)\n\n"
            f"## Data fields\n`{fields}`\n\n## Build it — step by step\n" + "\n".join(f"{i}. {s}" for i, s in enumerate(steps, 1))
            + f"\n\n## The AI prompt\nReplace the {{{{variables}}}} with mapped fields from earlier steps.\n\n> {prompt}\n\n"
            "## Platform notes\n| Platform | Trigger | AI step | Tips |\n|---|---|---|---|\n"
            "| Zapier | App trigger or Webhooks | AI by Zapier or an OpenAI/Anthropic action | Use Formatter + Paths for routing; Filter for failures |\n"
            "| Make | Watch module or Webhook | OpenAI / Anthropic / HTTP module | Parse JSON module; add an error handler route |\n"
            "| n8n | Trigger node or Webhook | AI Agent / LLM node or HTTP Request | Use IF/Switch nodes; Error Trigger workflow for alerts |\n\n"
            "## Test checklist\n- [ ] Run 10–20 real examples before switching on\n- [ ] Empty, messy and very long inputs handled\n- [ ] AI step failure has a fallback path\n"
            + "\n".join(f"- [ ] {c}" for c in checks)
            + "\n\n## Guardrails\n- Only send the data the AI step needs; check your AI provider's data settings.\n- Follow your industry's rules (e.g. CAN-SPAM for commercial email, HIPAA if you handle health data — don't send protected data to tools not approved for it).\n"
              "- Costs vary by platform plan and model usage — check current pricing before you scale.\n\n"
              "## Measure it\n| Week | Runs | Errors | Minutes saved (your estimate) | Notes |\n|---|---|---|---|---|\n| 1 | | | | |\n| 2 | | | | |\n| 3 | | | | |\n| 4 | | | | |\n")


def x_roi(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Automation ROI & Inventory Planner", [
        dict(name="Tasks", intro="One row per repeated task. Score = hours/month × (1.5 if error-prone) × (1.5 if customer-facing). Example rows are fictional — replace with your own measurements.",
             headers=["Task", "Minutes each", "Times / month", "Error-prone?", "Customer-facing?", "Hours / month", "Priority score", "Priority", "Matching kit", "Owner"],
             rows=[["Example: Typing invoice data", 6, 120, "Yes", "No", None, None, None, "Invoice & Receipt Processing", ""],
                   ["Example: Replying to new leads", 8, 60, "No", "Yes", None, None, None, "Instant Lead Responder", ""],
                   ["Example: Writing meeting recaps", 15, 12, "No", "No", None, None, None, "Meeting → Tasks Automation", ""]],
             fill_rows=37, widths=[34, 11, 12, 12, 14, 12, 12, 10, 30, 14], dropdowns={"D": ["Yes", "No"], "E": ["Yes", "No"]},
             formulas={"F": '=IF(A{r}="","",ROUND(B{r}*C{r}/60,1))', "G": '=IF(A{r}="","",ROUND(F{r}*IF(D{r}="Yes",1.5,1)*IF(E{r}="Yes",1.5,1),1))',
                       "H": '=IF(A{r}="","",IF(G{r}>=10,"HIGH",IF(G{r}>=4,"MEDIUM","LOW")))'},
             highlight_rules={"H": ("equal", '"HIGH"', "DCE3FF")}),
        dict(name="Before-After", intro="Measure real minutes before and after each automation. Hourly cost is your own number.",
             headers=["Automation", "Minutes / month before", "Minutes / month after", "Hours saved", "Hourly cost ($)", "Value / month ($)", "Tool cost / month ($)", "Net / month ($)"],
             rows=[["Example: Invoice processing", 720, 120, None, 35, None, 30, None]], fill_rows=19, widths=[30, 14, 14, 12, 12, 14, 14, 13],
             formulas={"D": '=IF(A{r}="","",ROUND((B{r}-C{r})/60,1))', "F": '=IF(A{r}="","",D{r}*E{r})', "H": '=IF(A{r}="","",F{r}-G{r})'},
             money_cols=["E", "F", "G", "H"], money_fmt='"$"#,##0', totals={"D": "sum", "F": "sum", "G": "sum", "H": "sum"}),
    ])


PRODUCTS = []
for i, k in enumerate(K, 1):
    slug, name, cat, price, mrp, tag, nodes, setup, level, steps, prompt, fields, checks, outcomes, badge = k
    p = dict(id=i, slug=slug, name=name, cat=cat, fmt="pdf", price=price, mrp=mrp, tagline=tag, nodes=nodes, setup=setup, level=level, steps=steps, prompt=prompt,
             checks=checks, fields=fields, outcomes=outcomes, tools_short="Zapier · Make · n8n", files_label="Build guide + prompt",
             desc=f"{tag} Includes the workflow map, a step-by-step build guide for Zapier, Make or n8n, the AI prompt with structured output, a test checklist and guardrails.",
             includes=["Workflow map", f"{len(steps)}-step build guide", "AI prompt (JSON output)", "Zapier / Make / n8n notes", "Test checklist + guardrails"], content=guide(k))
    if badge:
        p["badge"] = badge
    PRODUCTS.append(p)
# order: start-here first
PRODUCTS.sort(key=lambda p: (p["cat"] != "start", K.index(next(x for x in K if x[0] == p["slug"]))))
for i, p in enumerate(PRODUCTS, 1):
    p["id"] = i
for p in PRODUCTS:
    if p["slug"] == "automation-roi-planner":
        p.update(fmt="xlsx", content=x_roi, kind_label="Excel planner", files_label="Excel workbook + guide", tools_short="Excel / Google Sheets",
                 includes=["Task inventory + priority score", "Before/after savings sheet", "Example rows", "PDF guide"])
    if p["slug"] == "automation-playbook":
        p.update(kind_label="Playbook", files_label="PDF playbook", includes=["Planning method", "Platform comparison", "Prompt design rules", "Testing + monitoring checklists"])


def EXTRA_PRODUCT_FILES(out, cfg):
    import pdfgen
    for p in cfg.PRODUCTS:
        if p["fmt"] == "xlsx":
            k = next(x for x in K if x[0] == p["slug"])
            pdfgen.build_pdf(os.path.join(out, f"{p['id']:02d}-{p['slug']}-guide.pdf"), dict(p, cat=cfg.CATEGORIES[p["cat"]], style=cfg.CAT_STYLE[p["cat"]]), guide(k))


BUNDLE = dict(name="Orbit Digital Complete Library", tagline="All 16 AI automation kits + the playbook and ROI planner.", price=199, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Complete Library: all 16 kits for [[$199]]",
    kicker="AI automation kits",
    h1=("Put your business", "on autopilot."),
    lead="Ready-to-build AI automation kits for sales, marketing, support and operations. Workflow maps, build guides for Zapier, Make and n8n, tested prompts and [[human review built in.]]",
    trust=["Instant download", "Zapier · Make · n8n", "14-day file guarantee"],
    hero_covers=["ai-lead-enrichment-routing", "ai-support-ticket-triage", "invoice-receipt-processing"],
    hero_slides=["ai-lead-enrichment-routing", "ai-support-ticket-triage", "content-repurposing-engine", "invoice-receipt-processing", "automation-playbook"],
    how_title="Pick. Build. Run.",
    steps=[("Pick a kit", "Start with the ROI planner — it ranks your repeated tasks by hours and risk."),
           ("Build in an afternoon", "Follow the step-by-step guide in Zapier, Make or n8n with the included prompt."),
           ("Test, then run", "Run 20 real examples, keep human review where it matters, then switch it on.")],
    products_title="The automation library",
    products_sub="16 kits across sales, marketing, support and operations. Click any kit for the full breakdown.",
    bundle_points=["All 16 automation kits", "The AI Automation Playbook", "ROI & inventory planner (Excel)", "Free updates as platforms change"],
    faq_title="Questions",
    faq=[("Do I need to code?", "No. Every kit is built with no-code platforms (Zapier, Make or n8n). n8n notes include optional self-hosting."),
         ("Which AI model do I need?", "Any major model with structured output works — OpenAI, Anthropic or Google. You use your own account."),
         ("Are these importable templates?", "They're build guides with prompts and field maps, so they work across platforms and your own apps. Most kits take 1–3 hours to build."),
         ("How much time will it save?", "We don't promise numbers — it depends on your volume. The ROI planner helps you measure before and after."),
         ("Can I build these for clients?", "Yes. The licence covers building kits for your own clients."),
         ("Refunds?", "If a file doesn't open or isn't as described, email us within 14 days for a refund.")],
    labels=dict(all="All kits", view="View kit", includes="What's inside", buy="Buy now", bundle_link="See the Complete Library", nav_products="Library",
                nav_how="How it works", nav_bundle="Complete Library", cta1="Browse the library", save="Save", one_time="One-time payment · instant download",
                buy_bundle="Get the Complete Library"),
    og_banner="og-image",
)


# ---------------------------------------------------------------- conversion-focused product pages
def SITE_EXTRA(E, cfg, out, img):
    b, S = cfg.BRAND, cfg.SITE
    os.makedirs(os.path.join(out, "products"), exist_ok=True)
    site = f"https://{b['domain']}"
    urls = [site + "/"]
    ICON = {"trigger": "⚡", "ai": "AI", "crm": "CRM", "sheet": "▦", "mail": "@", "chat": "✎", "doc": "¶", "check": "✓", "form": "☰", "cal": "◷"}
    for p in cfg.PRODUCTS:
        price, mrp = E.money(cfg, p["price"]), E.money(cfg, p["mrp"])
        save = round(100 - 100 * p["price"] / p["mrp"])
        title = f"{p['name']} — AI Automation Kit for Zapier, Make & n8n | {b['name']}"
        meta = f"{p['tagline']} Step-by-step build guide, AI prompt, test checklist. {p['setup']} setup. {price} — instant download."
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "Product", "name": p["name"], "description": meta, "image": f"{site}/{img(p)}", "sku": f"RW-{p['id']:02d}", "brand": {"@type": "Brand", "name": b["name"]},
             "category": cfg.CATEGORIES[p["cat"]], "offers": {"@type": "Offer", "price": p["price"], "priceCurrency": "USD", "availability": "https://schema.org/InStock",
                                                              "url": f"{site}/products/{p['slug']}.html", "hasMerchantReturnPolicy": {"@type": "MerchantReturnPolicy", "merchantReturnDays": 14, "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow"}}},
            {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": site + "/"},
                                                             {"@type": "ListItem", "position": 2, "name": cfg.CATEGORIES[p["cat"]], "item": site + "/#products"},
                                                             {"@type": "ListItem", "position": 3, "name": p["name"]}]},
            {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in S["faq"][:4]]}]}
        flow = "".join(f'<li class="reveal"><span class="pd-ic k-{k}">{ICON.get(k, "AI")}</span><div><small>Step {j+1}</small><b>{escape(t)}</b></div></li>' for j, (k, t) in enumerate(p["nodes"]))
        rel = [x for x in cfg.PRODUCTS if x["cat"] == p["cat"] and x["slug"] != p["slug"]]
        rel = (rel + [x for x in cfg.PRODUCTS if x["slug"] not in {p["slug"]} | {r["slug"] for r in rel}])[:3]
        relh = "".join(f'<a class="pd-rel reveal" href="{x["slug"]}.html"><img src="../{img(x)}" alt="{escape(x["name"])}" loading="lazy" width="640" height="360"><span>{escape(cfg.CATEGORIES[x["cat"]])}</span><b>{escape(x["name"])}</b><em>{E.money(cfg, x["price"])}</em></a>' for x in rel)
        faqh = "".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in S["faq"])
        buy = f"#buy-{p['slug']}"
        html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(meta)}"><link rel="canonical" href="{site}/products/{p['slug']}.html">
<meta property="og:type" content="product"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(meta)}"><meta property="og:image" content="{site}/{img(p)}">
<meta property="product:price:amount" content="{p['price']}"><meta property="product:price:currency" content="USD"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{b["ink"]}"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">{E.fonts_link(b)}<link rel="stylesheet" href="../assets/style.css"><link rel="stylesheet" href="../assets/product.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body>
<div class="bar">{E.hl(S["bar"])} · <a href="../index.html#bundle">{escape(S["labels"]["bundle_link"])}</a></div>
<header class="nav"><div class="wrap nav-in"><a class="logo" href="../index.html">{E.mark_svg(b)}<span>{escape(b["wordmark"])}</span></a>
<nav><a href="../index.html#products">Library</a><a href="../index.html#how">How it works</a><a href="../index.html#bundle">Complete Library</a><a href="../index.html#faq">FAQ</a></nav>
<a class="btn" href="{buy}">Buy · {price}</a></div></header>
<main class="wrap">
<nav class="pd-crumb" aria-label="Breadcrumb"><a href="../index.html">Home</a><span>/</span><a href="../index.html#products">{escape(cfg.CATEGORIES[p["cat"]])}</a><span>/</span><b>{escape(p["name"])}</b></nav>
<section class="pd-top">
<div class="pd-gallery fade"><img src="../{img(p)}" alt="{escape(p["name"])} automation kit" width="640" height="360"><div class="pd-flowcard"><b>How it runs</b><ol>{flow}</ol></div></div>
<aside class="pd-buy fade d2"><div class="pd-tags"><span>{escape(cfg.CATEGORIES[p["cat"]])}</span>{f"<span class=hot>{escape(p['badge'])}</span>" if p.get("badge") else ""}</div>
<h1 class="pd-h1">{escape(p["name"])}</h1><p class="pd-sub">{escape(p["tagline"])}</p>
<div class="pd-price"><span class="now">{price}</span><s>{mrp}</s><span class="off">Save {save}%</span></div>
<ul class="pd-facts"><li><b>Setup</b>{escape(p["setup"])}</li><li><b>Level</b>{escape(p["level"])}</li><li><b>Works with</b>{escape(p["tools_short"])}</li><li><b>Format</b>{escape(p["files_label"])}</li></ul>
<a class="btn btn-lg pd-cta" href="{buy}">Get instant access · {price}</a>
<a class="pd-upsell" href="../index.html#bundle"><b>Or get all 16 kits for {E.money(cfg, cfg.BUNDLE["price"])}</b><span>Complete Library — save {E.money(cfg, cfg.BUNDLE["mrp"] - cfg.BUNDLE["price"])}</span></a>
<ul class="pd-trust"><li>✓ Instant download after checkout</li><li>✓ 14-day file guarantee</li><li>✓ Free updates when platforms change</li></ul></aside>
</section>
<section class="pd-sec pd-out"><div class="reveal"><span class="eyebrow">What it does</span><h2>Results you can expect</h2></div>
<div class="pd-cards">{"".join(f'<div class="reveal"><span>0{i+1}</span><b>{escape(o)}</b></div>' for i, o in enumerate(p["outcomes"]))}</div>
<p class="pd-note">Results depend on your volume and setup — use the test checklist and ROI planner to measure your own numbers.</p></section>
<section class="pd-sec pd-two"><div class="reveal pd-box"><span class="eyebrow">What's inside</span><h2>Everything to build it</h2><ul class="pd-check">{"".join(f"<li>{escape(x)}</li>" for x in p["includes"])}</ul></div>
<div class="reveal pd-box"><span class="eyebrow">Build preview</span><h2>The first steps</h2><ol class="pd-steps">{"".join(f"<li>{escape(s)}</li>" for s in p["steps"][:3])}</ol><p class="pd-more">+ {len(p["steps"]) - 3} more steps, the full prompt and platform notes in the kit.</p></div></section>
<section class="pd-sec pd-two"><div class="reveal pd-box"><span class="eyebrow">Built for</span><h2>Who it's for</h2><ul class="pd-check"><li>Small businesses and teams using {escape(cfg.CATEGORIES[p["cat"]].lower())} tools</li><li>Agencies and freelancers building automations for clients</li><li>Operators who want AI with human review, not black boxes</li></ul></div>
<div class="reveal pd-box pd-dark"><span class="eyebrow">Guardrails</span><h2>Safe by design</h2><ul class="pd-check">{"".join(f"<li>{escape(c)}</li>" for c in p["checks"])}</ul></div></section>
<section class="pd-sec"><div class="reveal"><span class="eyebrow">FAQ</span><h2>Common questions</h2></div><div class="faq">{faqh}</div></section>
<section class="pd-sec"><div class="reveal"><span class="eyebrow">Related kits</span><h2>Pairs well with</h2></div><div class="pd-rels">{relh}</div></section>
<section class="pd-final reveal"><h2>Build it this afternoon.</h2><p>{escape(p["tagline"])}</p><a class="btn btn-lg" href="{buy}">Get {escape(p["name"])} · {price}</a></section>
</main>
<div class="pd-sticky"><div><b>{escape(p["name"])}</b><span>{price} <s>{mrp}</s></span></div><a class="btn" href="{buy}">Buy now</a></div>
<footer><div class="wrap foot"><a class="logo" href="../index.html">{E.mark_svg(b)}<span>{escape(b["wordmark"])}</span></a><p>{escape(b["tagline"])} · {escape(b["contact_line"])}</p></div></footer>
<script src="../assets/product.js" defer></script></body></html>'''
        open(os.path.join(out, "products", f"{p['slug']}.html"), "w", encoding="utf-8").write(html)
        urls.append(f"{site}/products/{p['slug']}.html")
    open(os.path.join(out, "assets", "product.css"), "w").write(PDP_CSS)
    open(os.path.join(out, "assets", "product.js"), "w").write(PDP_JS)
    open(os.path.join(out, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(out, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {site}/sitemap.xml\n")


PDP_CSS = """
main.wrap{padding-bottom:40px}
.pd-crumb{display:flex;gap:8px;flex-wrap:wrap;font-size:13px;color:#5B6472;padding:22px 0 14px}.pd-crumb a{color:#2E5BFF;text-decoration:none}.pd-crumb b{color:#0E1116;font-weight:600}
.pd-top{display:grid;grid-template-columns:1.15fr 1fr;gap:36px;align-items:start}
.pd-gallery img{width:100%;height:auto;border-radius:18px;border:1.5px solid #E6E8EE;display:block;background:#fff}
.pd-flowcard{margin-top:16px;background:#fff;border:1.5px solid #E6E8EE;border-radius:18px;padding:18px 20px}.pd-flowcard>b{font-family:'Plus Jakarta Sans',sans-serif;font-size:15px}
.pd-flowcard ol{list-style:none;padding:0;margin:12px 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.pd-flowcard li{display:flex;gap:10px;align-items:center;background:#F6F7F9;border-radius:12px;padding:10px}.pd-flowcard small{display:block;font-size:11px;color:#5B6472}.pd-flowcard li b{font-size:13px;line-height:1.25}
.pd-ic{flex:none;width:32px;height:32px;border-radius:9px;display:grid;place-items:center;color:#fff;font-weight:800;font-size:12px;background:#2E5BFF}
.k-trigger,.k-form{background:#FF6B4A}.k-crm,.k-check{background:#14B88F}.k-sheet{background:#1F9D55}.k-mail{background:#E0A100}.k-chat{background:#7A4DFF}.k-doc{background:#5B6472}.k-cal{background:#2E5BFF}
.pd-buy{position:sticky;top:84px;background:#fff;border:1.5px solid #E6E8EE;border-radius:22px;padding:26px;box-shadow:0 30px 60px -40px rgba(14,17,22,.35)}
.pd-tags{display:flex;gap:8px}.pd-tags span{font-size:12px;font-weight:700;background:#EEF2FF;color:#2E5BFF;border-radius:7px;padding:5px 9px}.pd-tags .hot{background:#0E1116;color:#fff}
.pd-h1{font-size:clamp(30px,3.4vw,42px);line-height:1.05;margin:14px 0 8px}.pd-sub{color:#5B6472;font-size:17px;margin:0 0 16px}
.pd-price{display:flex;align-items:baseline;gap:10px}.pd-price .now{font-family:'Plus Jakarta Sans',sans-serif;font-weight:800;font-size:38px}.pd-price s{color:#8A93A3}.pd-price .off{font-size:13px;font-weight:700;color:#14B88F;background:#E8FBF4;border-radius:7px;padding:4px 8px}
.pd-facts{list-style:none;padding:0;margin:16px 0;display:grid;grid-template-columns:1fr 1fr;gap:8px}.pd-facts li{background:#F6F7F9;border-radius:12px;padding:10px 12px;font-size:14px}.pd-facts b{display:block;font-size:11px;color:#5B6472;text-transform:uppercase;letter-spacing:.06em}
.pd-cta{display:flex;justify-content:center;width:100%;box-sizing:border-box;background:#2E5BFF!important;font-size:17px}
.pd-upsell{display:flex;flex-direction:column;gap:2px;margin-top:12px;border:1.5px dashed #C9D3FF;border-radius:14px;padding:12px 14px;text-decoration:none;color:#0E1116;background:#F7F9FF}.pd-upsell span{font-size:13px;color:#2E5BFF}
.pd-trust{list-style:none;padding:0;margin:16px 0 0;display:grid;gap:6px;font-size:14px;color:#3B4350}
.pd-sec{margin-top:72px}.pd-sec h2{font-size:clamp(26px,3vw,36px);margin:6px 0 18px}
.pd-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.pd-cards>div{background:#fff;border:1.5px solid #E6E8EE;border-radius:18px;padding:22px}.pd-cards span{font-family:'Plus Jakarta Sans',sans-serif;font-weight:800;color:#2E5BFF}.pd-cards b{display:block;font-size:18px;margin-top:8px}
.pd-note{font-size:13px;color:#5B6472;margin-top:12px}
.pd-two{display:grid;grid-template-columns:1fr 1fr;gap:18px}.pd-box{background:#fff;border:1.5px solid #E6E8EE;border-radius:20px;padding:26px}.pd-box h2{font-size:26px}
.pd-dark{background:#0E1116;color:#fff;border-color:#0E1116}.pd-dark h2{color:#fff}.pd-dark .eyebrow{color:#8FB0FF}
.pd-check{list-style:none;padding:0;margin:0;display:grid;gap:10px}.pd-check li{padding-left:28px;position:relative;line-height:1.45}.pd-check li::before{content:"✓";position:absolute;left:0;top:0;width:20px;height:20px;border-radius:6px;background:#E8FBF4;color:#14B88F;font-weight:800;font-size:12px;display:grid;place-items:center}
.pd-dark .pd-check li::before{background:#1E2A23}
.pd-steps{padding-left:20px;margin:0;display:grid;gap:10px;line-height:1.5}.pd-more{color:#2E5BFF;font-weight:700;font-size:14px;margin:12px 0 0}
.pd-rels{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.pd-rel{display:flex;flex-direction:column;gap:4px;background:#fff;border:1.5px solid #E6E8EE;border-radius:18px;padding:10px 10px 14px;text-decoration:none;color:#0E1116;transition:transform .3s,box-shadow .3s}
.pd-rel:hover{transform:translateY(-5px);box-shadow:0 24px 40px -28px rgba(14,17,22,.45)}.pd-rel img{width:100%;height:auto;border-radius:12px;margin-bottom:6px}.pd-rel span{font-size:12px;color:#5B6472}.pd-rel em{font-style:normal;font-weight:800;color:#2E5BFF}
.pd-final{margin-top:72px;text-align:center;background:#0E1116;color:#fff;border-radius:26px;padding:48px 24px}.pd-final h2{color:#fff;font-size:clamp(28px,4vw,44px);margin:0}.pd-final p{color:#B8BFCC}.pd-final .btn{background:#2E5BFF}
.pd-sticky{position:fixed;left:0;right:0;bottom:0;display:flex;align-items:center;justify-content:space-between;gap:12px;background:#fff;border-top:1.5px solid #E6E8EE;padding:10px 16px;z-index:60;transform:translateY(110%);transition:transform .35s}
.pd-sticky.on{transform:none}.pd-sticky b{display:block;font-size:14px}.pd-sticky span{font-size:13px;color:#2E5BFF;font-weight:700}.pd-sticky s{color:#8A93A3;font-weight:400}.pd-sticky .btn{background:#2E5BFF}
.w{display:inline-block;opacity:0;transform:translateY(.5em);transition:opacity .5s,transform .5s cubic-bezier(.2,.8,.2,1)}.w.in{opacity:1;transform:none}
.cp-progress{position:fixed;left:0;top:0;height:3px;width:100%;transform-origin:0 50%;transform:scaleX(0);background:#2E5BFF;z-index:100}
@media(max-width:900px){.pd-top,.pd-two{grid-template-columns:1fr}.pd-buy{position:static;order:1}.pd-gallery{display:contents}.pd-gallery img{order:0}.pd-flowcard{order:2;margin-top:0}.pd-flowcard ol{grid-template-columns:1fr 1fr}.pd-cards,.pd-rels{grid-template-columns:1fr}}
html,body{overflow-x:clip}.pd-top{position:relative}.pd-top::before{content:"";position:absolute;right:-120px;top:-80px;width:520px;height:520px;border-radius:50%;border:1.5px dashed rgba(46,91,255,.18);animation:spin 40s linear infinite;z-index:-1}
.pd-top::after{content:"";position:absolute;left:-160px;top:40px;width:460px;height:460px;border-radius:50%;background:#C8F5E6;filter:blur(80px);opacity:.45;z-index:-1;animation:blob 16s ease-in-out infinite}
@keyframes spin{to{transform:rotate(360deg)}}@keyframes blob{50%{transform:translate(60px,40px) scale(1.1)}}
.pd-gallery img{transition:transform .5s cubic-bezier(.2,.8,.2,1)}.pd-gallery img:hover{transform:scale(1.02)}
.pd-flowcard ol{position:relative}.pd-flowcard li{position:relative;opacity:0;transform:translateY(16px);transition:opacity .5s,transform .5s cubic-bezier(.2,.8,.2,1)}.pd-flowcard li.in{opacity:1;transform:none}
.pd-flowcard li.in .pd-ic{animation:icpop .6s cubic-bezier(.3,1.6,.5,1) both,glow 2.8s ease-in-out infinite 1s}
@keyframes icpop{0%{transform:scale(.3)}100%{transform:scale(1)}}@keyframes glow{50%{box-shadow:0 0 0 6px rgba(46,91,255,.12)}}
.pd-cta{position:relative;overflow:hidden;animation:ctaglow 2.6s ease-in-out infinite}@keyframes ctaglow{50%{box-shadow:0 0 0 7px rgba(46,91,255,.16)}}
.btn{position:relative;overflow:hidden;transition:transform .25s,box-shadow .25s}.btn:hover{transform:translateY(-2px)}
.btn::after{content:"";position:absolute;top:0;left:-60%;width:40%;height:100%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.45),transparent);transform:skewX(-20deg);animation:shine 3.4s ease-in-out infinite}
@keyframes shine{0%,60%{left:-60%}100%{left:130%}}
.pd-buy{animation:buyin .8s cubic-bezier(.2,.8,.2,1) .15s forwards}@keyframes buyin{from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:none}}
.pd-price .now{display:inline-block;animation:pricepop .7s cubic-bezier(.3,1.6,.5,1) both .6s}@keyframes pricepop{from{transform:scale(.6);opacity:0}}
.pd-cards>div,.pd-box,.pd-rel{transition:transform .35s cubic-bezier(.2,.8,.2,1),box-shadow .35s}.pd-cards>div:hover,.pd-box:hover{transform:translateY(-4px);box-shadow:0 24px 40px -30px rgba(14,17,22,.45)}
.pd-final{position:relative;overflow:hidden}.pd-final::before{content:"";position:absolute;inset:-40%;background:conic-gradient(from 0deg,transparent,rgba(46,91,255,.35),transparent 30%);animation:spin 8s linear infinite}.pd-final>*{position:relative}
@media (prefers-reduced-motion:reduce){.w{opacity:1;transform:none}.pd-top::before,.pd-top::after,.pd-cta,.btn::after,.pd-final::before{animation:none}.pd-flowcard li{opacity:1;transform:none}}
"""

PDP_JS = r"""
(function(){
  const bar = document.createElement('div'); bar.className = 'cp-progress'; document.body.appendChild(bar);
  const sticky = document.querySelector('.pd-sticky'), cta = document.querySelector('.pd-cta');
  const onS = () => { const h = document.documentElement; bar.style.transform = 'scaleX(' + (h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight)) + ')';
    if (sticky && cta) sticky.classList.toggle('on', cta.getBoundingClientRect().bottom < 0); };
  addEventListener('scroll', onS, { passive: true }); onS();
  const split = el => { el.innerHTML = el.textContent.trim().split(/\s+/).map((w, i) => '<span class="w" style="transition-delay:' + i * 60 + 'ms">' + w.replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c])) + '</span>').join(' '); };
  document.querySelectorAll('.pd-h1, .pd-sec h2, .pd-final h2').forEach(split);
  const show = el => { el.classList.add('in'); el.querySelectorAll('.w').forEach(w => w.classList.add('in')); };
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { show(e.target); io.unobserve(e.target); } }), { threshold: .15 }) : null;
  document.querySelectorAll('.reveal, .pd-h1, .pd-sec h2').forEach((el, i) => { if (el.matches('.pd-flowcard li, .pd-cards>div')) el.style.transitionDelay = (i % 4) * 160 + 'ms'; io ? io.observe(el) : show(el); });
  const card = document.querySelector('.pd-gallery img');
  if (card && matchMedia('(hover:hover)').matches) { card.addEventListener('mousemove', e => { const r = card.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
    card.style.transform = `perspective(1000px) rotateY(${x * 6}deg) rotateX(${-y * 6}deg) scale(1.02)`; }); card.addEventListener('mouseleave', () => card.style.transform = ''); }
})();
"""

POSTS = [
    dict(slug="launch", kind="flow", tint="start", tag="launch", head="Your business, [[on autopilot.]]", size=96, sub="16 AI automation kits for Zapier, Make and n8n.",
         nodes=[("form", "New lead submitted"), ("ai", "AI scores + summarizes"), ("crm", "CRM updated, owner assigned"), ("mail", "Personal reply drafted")]),
    dict(slug="first", kind="list", tint="sales", tag="start here", head="Automate [[these]] first", size=96,
         items=["Replying to new leads", "Sorting support tickets", "Typing invoice data", "Writing meeting recaps", "Repurposing content"]),
    dict(slug="compare", kind="compare", tint="support", tag="support", head="Ticket triage, [[before vs after]]", size=84,
         left=("Manual", ["Read every ticket", "Guess the urgency", "Forward to the right person", "Write each reply from scratch"]),
         right=("With the kit", ["AI tags topic + urgency", "Routed automatically", "Suggested reply from your docs", "Agent reviews + sends"])),
    dict(slug="invoice", kind="flow", tint="ops", tag="operations", head="Invoices, [[filed themselves]]", size=92,
         nodes=[("mail", "Invoice arrives by email"), ("ai", "AI extracts vendor + totals"), ("sheet", "Ledger row + file saved"), ("check", "Unusual items flagged")]),
    dict(slug="rule", kind="list", tint="marketing", tag="the rule", head="AI drafts. [[People decide.]]", size=100,
         items=["Strict JSON outputs", "'Unknown' beats a guess", "Fallback path for failures", "Human review on money + customers", "Test 20 real examples first"]),
    dict(slug="library", kind="offer", tint="start", tag="complete library", head="All 16 kits. [[$199]]", size=96, cta="Get it"),
]
CAPTIONS = [
    "Your business, on autopilot. ⚙️\nOrbit Digital: 16 AI automation kits for sales, marketing, support and ops — workflow maps, Zapier/Make/n8n build guides, tested prompts, human review built in. Link in bio.\n#automation #nocode #AI #smallbusiness",
    "Not sure what to automate first? Start with what you repeat daily: lead replies, ticket sorting, invoice entry, meeting recaps, content repurposing.\n#productivity #operations",
    "Ticket triage before vs after: AI tags topic and urgency, routes it, and suggests a reply from your docs. Your agent still sends it.\n#customersupport #AI",
    "Invoices that file themselves: extract vendor and totals, save the file, flag anything unusual for a person.\n#bookkeeping #automation",
    "Our rule: AI drafts, people decide. Strict outputs, 'unknown' over guesses, and fallbacks for failures.\n#responsibleAI #nocode",
    "The Complete Library: all 16 kits + playbook + ROI planner for $199.\n#orbitdigital #zapier #n8n #make",
]
POSTING_NOTE = "Posting plan: LinkedIn + X first (operators, founders, agencies), then Instagram. One post a day for 6 days; show your own builds, never clients' data."

ADS = [
    dict(slug="library", kind="offer", tint="start", tag="complete library", head="16 AI automation kits. [[$199]]", size=84, cta="Get the library"),
    dict(slug="lead-routing", kind="product", tint="sales", product="ai-lead-enrichment-routing", tag="sales", head="Every lead, [[scored + routed]]", size=88, cta="Get the kit"),
    dict(slug="ticket-triage", kind="product", tint="support", product="ai-support-ticket-triage", tag="support", head="Tickets that [[sort themselves]]", size=88, cta="Get the kit"),
]
AD_COPY = [
    ("16 ready-to-build AI automation kits for sales, marketing, support and ops. Zapier, Make and n8n guides, tested prompts, human review built in. $199.", "Orbit Digital Complete Library", "Shop now"),
    ("New lead → AI summary + fit score → CRM record → alert to the right rep. Build it in an afternoon.", "AI Lead Enrichment & Routing", "Shop now"),
    ("AI tags topic, urgency and sentiment, routes the ticket and suggests a reply from your docs. Agents stay in control.", "AI Support Ticket Triage", "Shop now"),
]
AD_NOTE = ("Campaign: Sales → website. US (add CA, UK, AU later), 25–55, interests: small business owners, operations, marketing automation, Zapier, SaaS (or Advantage+). "
           "$30–50/day; start with ads 01 and 02. No time-saving or revenue guarantees.")

RESEARCH_SUMMARY = ("**Why this niche:** US small businesses and agencies use no-code automation platforms (Zapier, Make, n8n) and want practical AI steps — lead handling, ticket triage, document extraction — "
                    "with human review. Kits are tool-agnostic build guides with structured prompts, which stay useful as platform features change.")
LAUNCH_LOCAL = ""
LAUNCH_INTL = """1. **Checkout** — create the 16 kits + Complete Library on Gumroad / Lemon Squeezy / Stripe Payment Links; upload files from `01-Products`.
2. **Website** — replace every `#buy-<slug>` link (home page and `products/*.html`) with your checkout links, then drag `02-Website` onto app.netlify.com/drop; connect orbitdigital.co (or your domain).
3. **SEO** — submit `sitemap.xml` in Google Search Console; each kit has its own page with Product + FAQ structured data.
4. **Socials** — logo + banners from `03-Logo-and-Banners`; post the 6 posts with captions (LinkedIn + X first).
5. **Ads** — ads 01 and 02 (`Ad-Copy.pdf`), Sales objective, $30–50/day."""
OPEN_ITEMS = ("- Name: 'Orbit Digital' was chosen by the owner. Web search (4 Dec 2026) found an existing New York agency called Orbit Digital (web development + digital marketing) — run a USPTO trademark search and consider a distinct domain/handle (e.g. orbitdigital.co) before launch.\n"
              "- Checkout links are `#buy-<slug>` placeholders.\n"
              "- Platform names (Zapier, Make, n8n, OpenAI, Anthropic, Google) are used only to describe compatibility; no affiliation is implied.")

VIDEO_JS = r"""
const { chromium, devices } = require('playwright');
const OUT = process.argv[2], BASE = process.argv[3], LOGO = process.argv[4], NAME = process.argv[5], BG = process.argv[6];
const CUR = `(()=>{const a=()=>{if(document.getElementById('__c'))return;const c=document.createElement('div');c.id='__c';c.style.cssText='position:fixed;z-index:99999;width:22px;height:22px;border-radius:50%;background:rgba(0,0,0,.18);border:2.5px solid #fff;box-shadow:0 0 0 1.5px rgba(0,0,0,.4);pointer-events:none;transform:translate(-50%,-50%)';document.body.appendChild(c);document.addEventListener('mousemove',e=>{c.style.left=e.clientX+'px';c.style.top=e.clientY+'px'})};document.body?a():document.addEventListener('DOMContentLoaded',a)})();`;
const intro = s => `<body style="margin:0;height:100vh;display:grid;place-items:center;background:#F6F7F9;font-family:sans-serif;color:#0E1116"><div style="text-align:center;animation:i 1s ease both"><div style="width:110px;margin:0 auto 18px">${LOGO}</div><div style="font-size:64px;font-weight:800;letter-spacing:-2px">${NAME}</div><div style="font-size:24px;opacity:.65;margin-top:8px">${s}</div></div><style>@keyframes i{from{opacity:0;transform:translateY(20px)}}</style></body>`;
const w = (p, ms) => p.waitForTimeout(ms);
async function sc(p, t, d = 2000) { await p.evaluate(async ({ t, d }) => { const s = scrollY, e = typeof t === 'number' ? t : document.querySelector(t).getBoundingClientRect().top + scrollY - 80; const t0 = performance.now();
  await new Promise(r => { const f = n => { const k = Math.min(1, (n - t0) / d), q = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; scrollTo(0, s + (e - s) * q); k < 1 ? requestAnimationFrame(f) : r(); }; requestAnimationFrame(f); }); }, { t, d }); }
async function mv(p, s) { const b = await p.locator(s).first().boundingBox(); await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2, { steps: 22 }); }
async function ck(p, s) { await mv(p, s); await w(p, 300); await p.locator(s).first().click(); }
(async () => { const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 1440, height: 900 }, recordVideo: { dir: OUT, size: { width: 1440, height: 900 } } }); await c.addInitScript(CUR); const p = await c.newPage();
  await p.setContent(intro('AI automation kits · website preview'), { waitUntil: 'networkidle' }); await w(p, 2400);
  await p.goto(BASE, { waitUntil: 'networkidle' }); await p.mouse.move(1050, 420, { steps: 20 }); await w(p, 7000);
  await sc(p, '#how'); await w(p, 2000); await sc(p, '#products'); await w(p, 1500);
  await ck(p, '.chip >> nth=2'); await w(p, 1300); await ck(p, '.chip >> nth=4'); await w(p, 1300); await ck(p, '.chip >> nth=0'); await w(p, 700);
  await sc(p, '#products', 600); await mv(p, '.card >> nth=1'); await w(p, 900); await mv(p, '.card >> nth=2'); await w(p, 900);
  await sc(p, 2300, 1500); await w(p, 1000); await sc(p, '#products', 1200);
  await ck(p, '.card >> nth=2'); await p.waitForLoadState('networkidle'); await w(p, 3500);
  for (const y of [700, 1400, 2100, 2900, 3700]) { await sc(p, y, 1500); await w(p, 1300); }
  await p.goBack({ waitUntil: 'networkidle' }); await w(p, 800);
  await sc(p, '#bundle', 2000); await w(p, 2600); await sc(p, '#faq', 1600); await ck(p, '.faq details >> nth=0'); await w(p, 2000);
  const dv = p.video(); await c.close();
  const m = await b.newContext({ ...devices['iPhone 13'], viewport: { width: 390, height: 844 }, recordVideo: { dir: OUT, size: { width: 390, height: 844 } } }); const mp = await m.newPage();
  await mp.goto(BASE, { waitUntil: 'networkidle' }); await w(mp, 2600); for (const y of [800, 1700, 2700]) { await sc(mp, y, 1400); await w(mp, 900); }
  await mp.tap('.card >> nth=1'); await mp.waitForLoadState('networkidle'); await w(mp, 2400); for (const y of [900, 1800, 2700]) { await sc(mp, y, 1400); await w(mp, 900); }
  const mvid = mp.video(); await m.close(); await b.close();
  console.log(JSON.stringify({ d: await dv.path(), m: await mvid.path() })); })();
"""
