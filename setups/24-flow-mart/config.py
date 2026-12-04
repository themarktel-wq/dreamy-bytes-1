"""Setup 24 — Flow Mart (international). A premium store of 25 ready-made AI systems: importable n8n automations,
AI agents (n8n backend + chat widget), growth playbooks and operator kits — USD pricing, checkout links (Lemon Squeezy /
Gumroad / Payhip) pasted into CHECKOUT. Concept: market. Website hand-built below (home + one SEO page per product)."""
import io
import json
import os
import sys
import uuid
import zipfile
from html import escape
import filegen

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, "tools"))
import n8n_workflows as N  # noqa: E402  (shared n8n node helpers: WF, code, openai, sheets, gmail, form…)

BRAND = dict(
    name="Flow Mart", wordmark="flowmart", domain="flowmart.co", market="intl", concept="market",
    extra_fonts=["Geist:wght@400;500;600;700", "Instrument Serif:ital@0;1", "Geist Mono:wght@400;500"],
    tagline="Ready-made AI systems, built to run",
    promise="25 ready-made AI systems — importable n8n automations, AI agents, growth playbooks and operator kits, each with a setup guide, prompts and a test checklist. Instant download.",
    name_story="Flow (automated workflows that run on their own) + Mart (a well-stocked store). A premium marketplace of AI systems you download, connect and switch on.",
    primary="#0F3D2E", accent="#C9F25C", highlight="#C9F25C", ink="#0B1A14", paper="#F7F7F3", soft="#EEF1EA",
    muted="#5D6B63", line="#DCE3DC", display_font="Geist", jpeg=True, handle="@flowmart",
    support="Questions? Email support@flowmart.co — a person replies within one business day.",
    license_note="Licence: use in your own business or to deliver work for your clients. Reselling, sharing or re-publishing the files is not allowed.",
    contact_line="Instant download · secure checkout",
    banner_line="Ready-made AI systems, [[built to run.]]",
    banner_sub="25 n8n automations, AI agents, playbooks & operator kits",
    banners={"linkedin-banner": (1584, 396), "x-header": (1500, 500), "og-image": (1200, 630), "instagram-story": (1080, 1920)},
)

CATEGORIES = {"auto": "Automations", "agents": "AI Agents", "growth": "Growth Systems", "ops": "Operator Kits"}
CAT_STYLE = {k: ("#0B1A14", "#FFFFFF", c) for k, c in {"auto": "#C9F25C", "agents": "#8FD3FF", "growth": "#FFB86B", "ops": "#C9B8FF"}.items()}

# Paste real checkout links here (Lemon Squeezy / Gumroad / Payhip) and rebuild. Empty = "#buy-<slug>" placeholder.
CHECKOUT = {}
CHECKOUT_ALL = ""


def buy_link(slug):
    return CHECKOUT.get(slug) or f"#buy-{slug}"


# ---------------------------------------------------------------- brand mark everywhere (site, logo files, PDFs)
E = sys.modules.get("__main__")
if E is not None and hasattr(E, "mark_svg"):
    import pdfgen
    from reportlab.lib import colors as _rc

    def _mark(b, size=None, fill=None):
        s = f' width="{size}" height="{size}"' if size else ""
        return (f'<svg viewBox="0 0 64 64"{s} xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect width="64" height="64" rx="16" fill="#0F3D2E"/>'
                '<path d="M17 22h8c8 0 8 20 16 20h6" fill="none" stroke="#C9F25C" stroke-width="5.2" stroke-linecap="round"/>'
                '<circle cx="17" cy="22" r="6" fill="#C9F25C"/><circle cx="47" cy="42" r="6" fill="#C9F25C"/></svg>')

    def _brand_html(cfg, size, fs, color, bg=None):
        dark = color.lower() in ("#fff", "#ffffff")
        r, st = ("#C9F25C", "#0B1A14") if dark else ("#0F3D2E", "#C9F25C")
        m = (f'<svg viewBox="0 0 64 64" width="{size}" height="{size}"><rect width="64" height="64" rx="16" fill="{r}"/><path d="M17 22h8c8 0 8 20 16 20h6" fill="none" stroke="{st}" stroke-width="5.2" stroke-linecap="round"/>'
             f'<circle cx="17" cy="22" r="6" fill="{st}"/><circle cx="47" cy="42" r="6" fill="{st}"/></svg>')
        return (f'<div class="brand" style="display:flex;align-items:center;gap:{fs*0.3:.0f}px;font-family:Geist,Inter,sans-serif;font-weight:600;letter-spacing:-.045em;font-size:{fs}px;color:{color}">'
                f'{m}<span>flowmart</span></div>')

    def _pdf_logo(c, x, y, s, ink=None):
        c.saveState()
        c.setFillColor(_rc.HexColor("#0F3D2E")); c.roundRect(x, y, s, s, s * 0.25, stroke=0, fill=1)
        k = s / 64.0
        P = lambda px, py: (x + px * k, y + (64 - py) * k)
        c.setStrokeColor(_rc.HexColor("#C9F25C")); c.setLineWidth(5.2 * k); c.setLineCap(1)
        p = c.beginPath(); p.moveTo(*P(17, 22)); p.lineTo(*P(25, 22)); p.curveTo(*P(33, 22), *P(33, 42), *P(41, 42)); p.lineTo(*P(47, 42))
        c.drawPath(p, stroke=1, fill=0)
        c.setFillColor(_rc.HexColor("#C9F25C"))
        for cx, cy in ((17, 22), (47, 42)):
            c.circle(*P(cx, cy), 6 * k, stroke=0, fill=1)
        c.restoreState()

    _orig_cover = pdfgen._cover

    def _pdf_cover(c, doc):
        """Default cover, with the brand mark in place of the generic initial-in-a-circle."""
        _orig_cover(c, doc)
        W_, H_ = pdfgen.W, pdfgen.H
        mm = 72 / 25.4
        cx, cy = W_ - 16 * mm - 40 * mm, H_ - 34 * mm - 52 * mm
        c.saveState()
        c.setFillColor(_rc.HexColor(doc.meta["style"][0])); c.circle(cx, cy, 28 * mm, stroke=0, fill=1)
        c.restoreState()
        _pdf_logo(c, cx - 22 * mm, cy - 22 * mm, 44 * mm)

    E.mark_svg, E.brand_html, pdfgen._logo, pdfgen._cover = _mark, _brand_html, _pdf_logo, _pdf_cover

# ---------------------------------------------------------------- 25 systems
# fields: slug, name, cat, price, tagline, flow[(kind,label)], tools, steps, prompt, checks, badge, extra
W = [
    # ---------------- Automations (n8n workflow + setup guide + sheet template)
    ("inbound-lead-router", "Inbound Lead Router", "auto", 59, "Every form lead scored, logged and routed — hot ones reach you in minutes.",
     [("trigger", "Lead form submitted"), ("ai", "AI scores fit + intent"), ("data", "Row added to Leads"), ("action", "Hot lead email to you")],
     ["n8n (cloud or self-hosted)", "OpenAI API key", "Google Sheets", "Gmail"],
     ["Import the workflow JSON into n8n and open the Settings node: business name, what you sell, ideal customer, your email.",
      "Copy the Sheet template to Google Drive and pick it in the 'Save lead' node (tab: Leads).",
      "Connect credentials: OpenAI (HTTP node), Google Sheets and Gmail.",
      "Open the form URL from the trigger node, submit three test leads (one great fit, one poor fit, one spam) and check the scores.",
      "Tune the scoring rubric in Settings until the scores match your judgement, then switch the workflow to Active.",
      "Embed the form link on your site or link it from ads; review the Leads tab daily."],
     "You qualify inbound leads for [business], which sells [offer] to [ideal customer]. Score fit 1–5 and intent 1–5 using this rubric: [rubric]. Return JSON {score, fit, intent, segment, summary, next_step, reply_draft}. Use only the lead's answers; if information is missing, say what to ask.",
     ["Scores spot-checked against your own judgement weekly", "Reply drafts are reviewed before sending", "Form states how lead data is used"], "Best seller",
     dict(wf="lead", tabs={"Leads": ["Date", "Name", "Email", "Company", "Website", "Need", "Budget", "Timeline", "Score", "Segment", "Summary", "Next step", "Reply draft", "Status"]})),
    ("inbox-triage", "Inbox Triage Agent", "auto", 49, "Every new email labelled, prioritised and summarised — with reply drafts waiting.",
     [("trigger", "New email in Gmail"), ("ai", "AI labels, scores, drafts"), ("data", "Logged to Inbox sheet"), ("check", "Draft waits for you")],
     ["n8n", "OpenAI API key", "Gmail", "Google Sheets"],
     ["Import the workflow and set your labels and VIP senders in the Settings node.",
      "Connect Gmail (trigger + draft node), Google Sheets and OpenAI credentials.",
      "Pick the Sheet template's 'Inbox' tab in the log node.",
      "Send yourself five test emails (client question, invoice, newsletter, urgent issue, cold pitch) and check labels and drafts.",
      "Activate. Drafts appear in Gmail threads — nothing is sent automatically.",
      "Once a week, scan the Inbox tab for wrong labels and add an example to the prompt."],
     "Classify this email for [role] at [business]. Labels: [labels]. Return JSON {label, priority (1-3), summary (1 line), needs_reply, draft_reply (under 90 words, in my tone: [tone])}. Never promise dates, prices or refunds in drafts.",
     ["Drafts only — you press send", "Sensitive senders excluded by filter", "Weekly label accuracy check"], None,
     dict(wf="inbox", tabs={"Inbox": ["Date", "From", "Subject", "Label", "Priority", "Summary", "Needs reply"]})),
    ("invoice-chaser", "Invoice Chaser", "auto", 49, "Overdue invoices found every morning, with polite reminder drafts ready to send.",
     [("trigger", "Every weekday, 9:00"), ("data", "Read unpaid invoices"), ("ai", "AI writes the reminder"), ("check", "Draft in Gmail for you")],
     ["n8n", "OpenAI API key", "Google Sheets (invoice list)", "Gmail"],
     ["Import the workflow; in Settings set your company name, payment link and tone (friendly / firm).",
      "Copy the Sheet template and list open invoices on the 'Invoices' tab (number, client, email, amount, due date, status).",
      "Connect Google Sheets, Gmail and OpenAI credentials.",
      "Run once manually: invoices past due and not marked Paid get a reminder draft; the tab records the date.",
      "Review drafts in Gmail and send. Mark invoices Paid in the sheet when money arrives.",
      "Activate the schedule. Reminders escalate politely by days overdue (7 / 14 / 30)."],
     "Write a payment reminder for invoice [number] to [client]. Amount [amount], due [date], [days] days overdue. Tone: [tone]. Include the payment link [link]. 3 short paragraphs, no threats, offer to help if there is a problem.",
     ["Drafts reviewed before sending", "Paid invoices marked in the sheet the same day", "No more than one reminder per week per invoice"], None,
     dict(wf="invoice", tabs={"Invoices": ["Invoice #", "Client", "Email", "Amount", "Currency", "Due date", "Status", "Last reminder", "Reminders sent"]})),
    ("meeting-notes-to-actions", "Meeting Notes → Action Items", "auto", 39, "Paste a transcript, get decisions, owners and deadlines in your task sheet.",
     [("trigger", "Transcript submitted"), ("ai", "AI extracts decisions + tasks"), ("data", "Tasks added to sheet"), ("action", "Summary emailed")],
     ["n8n", "OpenAI API key", "Google Sheets", "Gmail", "Any recorder that gives a transcript (Zoom, Meet, Otter…)"],
     ["Import the workflow and set your team names and email in Settings.",
      "Pick the Sheet template's 'Tasks' tab in the save node; connect credentials.",
      "Open the form URL, paste a real transcript and submit.",
      "Check the Tasks tab: one row per task with owner and due date; the summary arrives by email.",
      "Fix owner names the AI misread by adding aliases to Settings.",
      "Bookmark the form; use it after every meeting."],
     "From this meeting transcript, extract: a 5-line summary, decisions, and tasks as JSON {summary, decisions[], tasks[{task, owner, due}]}. Owners must be people named in the transcript; if no due date was said, use 'not set'. Transcript: [paste]",
     ["Owners confirmed by the meeting lead", "Nothing invented — 'not set' when unclear", "Confidential meetings stay out"], None,
     dict(wf="meeting", tabs={"Tasks": ["Meeting", "Date", "Task", "Owner", "Due", "Status"]})),
    ("content-repurposer", "Content Repurposer", "auto", 49, "One long piece in — LinkedIn post, X thread, newsletter blurb and hooks out.",
     [("trigger", "Article or transcript in"), ("ai", "AI rewrites per channel"), ("data", "Drafts saved to Content"), ("check", "You edit and post")],
     ["n8n", "OpenAI API key", "Google Sheets", "Gmail"],
     ["Import the workflow; describe your voice, audience and banned words in Settings.",
      "Pick the 'Content' tab of the Sheet template; connect credentials.",
      "Submit one of your best existing articles through the form as a test.",
      "Compare the drafts with your voice; add two of your real posts as examples in Settings.",
      "Use it weekly: every long piece becomes 4 channel drafts in the sheet.",
      "Mark drafts Posted in the sheet so you can see what you used."],
     "Repurpose this source for [audience] in my voice: [voice notes + 2 example posts]. Return JSON {linkedin_post (≤1,300 chars), x_thread (5–7 posts), newsletter_blurb (≤120 words), hooks (5)}. Keep facts from the source only; no hashtags walls, no fake stats.",
     ["Facts match the source", "Each draft edited before posting", "Credit sources and guests"], None,
     dict(wf="repurpose", tabs={"Content": ["Date", "Title", "LinkedIn post", "X thread", "Newsletter blurb", "Hooks", "Status"]})),
    ("weekly-kpi-digest", "Weekly KPI Digest", "auto", 39, "Monday 8:00 — your numbers, explained in plain English, in your inbox.",
     [("trigger", "Every Monday, 8:00"), ("data", "Read the Metrics sheet"), ("ai", "AI explains changes"), ("action", "Digest emailed")],
     ["n8n", "OpenAI API key", "Google Sheets (weekly numbers)", "Gmail"],
     ["Import the workflow; set recipients and the metrics that matter most in Settings.",
      "Copy the Sheet template; add one row per week on the 'Metrics' tab (or point other automations at it).",
      "Connect credentials and run the workflow manually once.",
      "Check that every number in the email matches the sheet — the AI only explains, it never calculates totals.",
      "Activate the Monday schedule.",
      "After four weeks, add the questions you keep asking to Settings so the digest answers them."],
     "Here are the last 6 weeks of metrics: [rows]. Write a digest for [team]: a headline, 3 wins, 3 risks, and 3 actions for this week. Quote numbers exactly as given; calculate nothing new except week-over-week change shown in the data.",
     ["Numbers copied from the sheet, never generated", "First month checked by hand", "Recipients limited to the team"], None,
     dict(wf="kpi", tabs={"Metrics": ["Week", "Revenue", "New customers", "Leads", "Conversion %", "Churned", "Support tickets", "Notes"]})),
    ("feedback-analyzer", "Customer Feedback Analyzer", "auto", 39, "Reviews and survey answers tagged by theme and sentiment, summarised weekly.",
     [("trigger", "Every Friday, 16:00"), ("data", "Read new feedback"), ("ai", "AI tags theme + sentiment"), ("action", "Summary + tags saved")],
     ["n8n", "OpenAI API key", "Google Sheets", "Gmail"],
     ["Import the workflow; list your product areas (themes) in Settings.",
      "Paste or sync feedback into the 'Feedback' tab of the Sheet template (ID, date, source, text).",
      "Connect credentials and run once: each new row gets a theme, sentiment and one-line summary.",
      "Read the weekly email: top themes with counts and two real, anonymous quotes each.",
      "Activate the Friday schedule.",
      "Turn the top theme into one fix or one FAQ each week."],
     "Tag each feedback item with one theme from [themes], sentiment (positive / neutral / negative) and a 1-line summary. Then write a weekly summary: top 5 themes with counts and 2 short anonymous quotes each. Return JSON {items[{id, theme, sentiment, summary}], digest}. Use only the text given.",
     ["Quotes are real and anonymised", "Counts match the sheet", "Each top theme gets an owner"], None,
     dict(wf="feedback", tabs={"Feedback": ["ID", "Date", "Source", "Text", "Theme", "Sentiment", "Summary", "Tagged"]})),
    # ---------------- AI Agents (n8n backend + chat widget + agent playbook)
    ("website-support-agent", "Website Support Agent", "agents", 79, "A chat agent on your site that answers from your FAQ — and hands off to a human.",
     [("trigger", "Visitor sends a message"), ("data", "Loads your FAQ sheet"), ("ai", "AI answers, cites the FAQ"), ("check", "Human handoff + log")],
     ["n8n (cloud or self-hosted, public webhook URL)", "OpenAI API key", "Google Sheets (FAQ)", "Gmail", "Any website (paste one script)"],
     ["Import the workflow; set company name, tone, handoff email and opening hours in Settings.",
      "Fill the 'FAQ' tab of the Sheet template: question, answer, link. Start with your top 20 questions.",
      "Connect credentials, activate, and copy the production webhook URL.",
      "Paste the URL into chat-widget.html, then paste the widget snippet before </body> on your site.",
      "Run the 20 test conversations in the playbook (including off-topic and angry messages).",
      "Read the Conversations tab weekly and add missing answers to the FAQ."],
     "You are the support assistant for [company]. Answer ONLY from the FAQ below. If the answer isn't there, say you'll connect them with the team and set handoff=true. Be warm, under 80 words, link the FAQ source when useful. Never invent prices, policies or dates. FAQ: [rows]",
     ["Agent says it's an AI assistant", "Handoff email reaches a person", "Answers match the FAQ sheet"], "Popular",
     dict(wf="support", tabs={"FAQ": ["Question", "Answer", "Link"], "Conversations": ["Time", "Session", "Message", "Reply", "Handoff"]}, widget=True,
          chat=("Can I change my plan mid-month?", "Yes — upgrades apply right away and are prorated. Want the link to your billing page?"), chips=["Talk to a person", "Pricing"])),
    ("sdr-research-agent", "AI SDR Research Agent", "agents", 69, "Give it a company — get an account brief, likely pains and three personal openers.",
     [("trigger", "Company submitted"), ("ai", "AI builds the account brief"), ("data", "Saved to Accounts"), ("check", "You personalise + send")],
     ["n8n", "OpenAI API key", "Google Sheets", "Gmail"],
     ["Import the workflow; describe your offer, ideal customer and proof points in Settings.",
      "Pick the 'Accounts' tab; connect credentials.",
      "Submit five real target accounts with what you know (site copy, job posts, news).",
      "Read each brief critically: keep what's verifiable, delete guesses.",
      "Use the openers as a starting point and personalise every message.",
      "Log replies in the sheet to learn which angles work."],
     "Research brief for selling [offer] to [company]. Use only the notes provided: [notes]. Return JSON {summary, likely_pains[3], why_now, openers[3] (≤40 words, specific, no flattery), questions[3], unknowns}. Mark anything that is a guess as 'to verify'.",
     ["Every claim verifiable or marked 'to verify'", "Messages personalised by a person", "Respect opt-outs and local email laws"], None,
     dict(wf="sdr", tabs={"Accounts": ["Date", "Company", "Website", "Contact role", "Summary", "Pains", "Why now", "Openers", "Questions", "Unknowns", "Status"]},
          chat=("Research northwind.io for our analytics pitch", "Brief saved: 3 likely pains, why-now, 3 openers. 2 claims marked 'to verify'."), chips=["Open sheet", "New account"])),
    ("recruiting-screener", "Recruiting Screener Agent", "agents", 59, "Applications scored against your rubric, with interview questions for each candidate.",
     [("trigger", "Application form"), ("ai", "AI scores vs rubric"), ("data", "Candidates sheet"), ("check", "You decide who to interview")],
     ["n8n", "OpenAI API key", "Google Sheets", "Gmail"],
     ["Import the workflow; write the role, must-haves and the 1–5 rubric in Settings.",
      "Share the form URL in your job post; connect credentials and pick the 'Candidates' tab.",
      "Submit three test applications (strong, average, off-topic) and compare scores with your own.",
      "Remove anything from the rubric that isn't job-related (age, gender, photos, names of schools).",
      "Activate. Strong matches trigger an email; every decision stays with you.",
      "Give every applicant an answer, including a polite no."],
     "Score this application for [role] against the rubric: [rubric]. Judge only job-related evidence in the application. Return JSON {score (1-5), strengths[3], gaps[3], recommendation ('interview' | 'maybe' | 'no'), interview_questions[3]}. Never infer age, gender, ethnicity or health.",
     ["Rubric is job-related only", "A person reviews every recommendation", "Candidates told how applications are reviewed"], None,
     dict(wf="screen", tabs={"Candidates": ["Date", "Name", "Email", "Role", "Score", "Strengths", "Gaps", "Recommendation", "Interview questions", "Decision"]},
          chat=("New application: Product Designer", "Scored 4/5 — strong systems thinking, light on research. 3 interview questions added."), chips=["Open candidate", "Rubric"])),
    ("knowledge-base-agent", "Internal Knowledge Agent", "agents", 69, "Your team asks in plain English; the agent answers from your docs, with sources.",
     [("trigger", "Teammate asks a question"), ("data", "Loads your Docs sheet"), ("ai", "Answers with sources"), ("action", "Logged for gaps")],
     ["n8n (public webhook)", "OpenAI API key", "Google Sheets (docs index)", "Chat widget or any internal tool"],
     ["Import the workflow; set the company name and who owns the knowledge base.",
      "Fill the 'Docs' tab: title, content (paste policy/process text), link. Keep each row under ~1,500 words.",
      "Connect credentials, activate and paste the webhook URL into the chat widget.",
      "Ask the 20 test questions in the playbook; every answer must cite a doc title.",
      "Share the widget page with your team (behind your login or VPN).",
      "Review unanswered questions weekly — each one is a doc to write."],
     "Answer the teammate's question using ONLY these docs: [docs]. Cite the doc titles you used. If the docs don't cover it, say so and suggest who to ask. Return JSON {answer, sources[], answered (true/false)}.",
     ["Answers cite sources", "Unanswered questions reviewed weekly", "No confidential HR/finance data in the Docs tab"], None,
     dict(wf="kb", tabs={"Docs": ["Title", "Content", "Link", "Owner"], "Questions": ["Time", "Question", "Answer", "Sources", "Answered"]}, widget=True,
          chat=("How many vacation days do new hires get?", "20 days a year, prorated in year one. Source: People Handbook › Time off."), chips=["Show source", "Ask another"])),
    ("order-support-agent", "E-commerce Order Agent", "agents", 69, "Answers 'where is my order?' from your order sheet and handles returns by policy.",
     [("trigger", "Customer asks about an order"), ("data", "Looks up the order"), ("ai", "AI replies by your policy"), ("check", "Refunds go to a human")],
     ["n8n (public webhook)", "OpenAI API key", "Google Sheets (orders export)", "Gmail", "Shopify/Woo export or any order source"],
     ["Import the workflow; write your shipping and returns policy in Settings.",
      "Export orders to the 'Orders' tab (order #, email, status, carrier, tracking, updated). Automate the export later.",
      "Connect credentials, activate and add the widget to your help page.",
      "Test: valid order + matching email, wrong email (must not reveal anything), return request, angry customer.",
      "Refund and damage cases email your team and the agent tells the customer a person will reply.",
      "Review the log weekly; add policy lines where the agent hesitated."],
     "You are the order assistant for [store]. Policy: [policy]. Order data (only if the email matches): [order]. Reply in under 70 words. Never share order details unless the email matches. For refunds, damage or complaints set handoff=true. Return JSON {reply, handoff}.",
     ["Order details only shown when email matches", "Refunds always decided by a person", "Policy text kept current"], None,
     dict(wf="order", tabs={"Orders": ["Order #", "Email", "Status", "Carrier", "Tracking", "Updated"], "Conversations": ["Time", "Order #", "Message", "Reply", "Handoff"]}, widget=True,
          chat=("Where's order #4821? (sam@mail.com)", "It shipped yesterday with DHL — tracking JD0142 — arriving Thursday. Anything else?"), chips=["Start a return", "Talk to a person"])),
    ("booking-agent", "Appointment Booking Agent", "agents", 59, "A chat agent that offers open slots, collects details and books — you get the summary.",
     [("trigger", "Visitor wants a slot"), ("data", "Reads open Slots"), ("ai", "AI collects details"), ("action", "Booking saved + email")],
     ["n8n (public webhook)", "OpenAI API key", "Google Sheets (slots)", "Gmail"],
     ["Import the workflow; set business name, services and booking rules in Settings.",
      "List open slots on the 'Slots' tab (date, time, service, status = open).",
      "Connect credentials, activate and add the chat widget to your booking page.",
      "Test a full booking, a slot that's taken and a request outside your hours.",
      "Confirmed bookings are written to 'Bookings', the slot is marked taken and you get an email.",
      "Keep the Slots tab current (or sync it from your calendar later)."],
     "You book appointments for [business]. Services: [services]. Open slots: [slots]. Collect name, email, service and one slot from the list — never offer a slot that isn't listed. When all four are confirmed, return booking details. Return JSON {reply, booking: {name, email, service, slot} | null}.",
     ["Only listed slots offered", "Bookings confirmed by email", "Personal data kept to the minimum"], None,
     dict(wf="booking", tabs={"Slots": ["Slot ID", "Date", "Time", "Service", "Status"], "Bookings": ["Time", "Name", "Email", "Service", "Slot ID"]}, widget=True,
          chat=("Can I get a consultation on Thursday?", "Thursday has 10:00 and 15:30 open. Which suits you — and may I have your name and email?"), chips=["10:00", "15:30"])),
    # ---------------- Growth Systems
    ("cold-email-system", "Cold Email System", "growth", 49, "List, research, write, send and follow up — an outbound system that respects inboxes.",
     [("data", "Build a tight list"), ("ai", "AI drafts personal first lines"), ("action", "4-step sequence"), ("check", "Track replies weekly")],
     ["A separate sending domain (warmed)", "Any sequencer (Instantly, Smartlead, Lemlist, Apollo…)", "AI assistant", "The included reply tracker sheet"],
     ["Define one ideal customer and one problem; write it in a sentence before you touch a tool.",
      "Set up a secondary domain with SPF, DKIM and DMARC; warm it for 2–3 weeks.",
      "Build a list of 100–200 people who match exactly; note one real detail per company.",
      "Use the prompt to draft first lines from those details; rewrite each one yourself.",
      "Send the 4-step sequence (day 1, 3, 7, 14) at low daily volume; every email has an opt-out.",
      "Review replies weekly: change one thing at a time (offer, subject, first line)."],
     "Write a first line for a cold email to [name], [role] at [company]. Real detail: [detail]. Offer: [offer]. Max 25 words, specific, no flattery, no 'I hope this finds you well'. Then a 60-word email body with one question as CTA.",
     ["Opt-out in every email", "Local email laws checked (CAN-SPAM, GDPR, CASL)", "No purchased lists or scraping personal emails"], None,
     dict(body="""## The 4-step sequence
| Day | Email | Goal |
|---|---|---|
| 1 | Personal first line + problem + one question | Start a conversation |
| 3 | Short bump with one useful resource | Give value |
| 7 | Case-style example (real, anonymised) | Proof |
| 14 | Polite close-the-loop | Respect their time |

## 12 subject lines that sound human
1. question about [team]
2. [company] + [your category]
3. idea for [goal]
4. quick one, [first name]
5. re: [their recent post/launch]
6. [mutual context]
7. worth a look?
8. [problem] at [company]
9. for your [role] team
10. 2 ideas for [goal]
11. [city] [industry] teams
12. closing the loop

## Deliverability rules
- Never send from your main domain.
- Start at 20 emails/day per inbox; grow slowly.
- Plain text, one link max, no images or tracking pixels at first.
- Remove bounces immediately; pause if bounce rate goes above 3%.
""")),
    ("linkedin-authority-engine", "LinkedIn Authority Engine", "growth", 39, "30 post frameworks, a voice guide and a weekly rhythm to build authority without burning out.",
     [("data", "Collect raw ideas"), ("ai", "AI shapes them into frameworks"), ("check", "You add the real story"), ("action", "3 posts a week")],
     ["LinkedIn", "AI assistant", "Notes app or the included idea sheet"],
     ["Write your positioning line: who you help, with what, and what you believe that others don't.",
      "Fill your idea bank: 20 lessons, mistakes, client questions and opinions from your real work.",
      "Pick 3 frameworks per week from the 30 below and draft with the prompt.",
      "Rewrite every draft with one specific detail only you could know.",
      "Post Tue/Wed/Thu; spend 20 minutes replying to comments and commenting on 5 peers' posts.",
      "Monthly: keep the 3 formats that started real conversations, drop the rest."],
     "Turn this raw idea into a LinkedIn post using the [framework] structure. My voice: [voice]. Audience: [audience]. Under 1,200 characters, short paragraphs, one clear takeaway, end with a genuine question. Don't invent results or clients.",
     ["Every post has a real detail", "No fake numbers or engagement bait", "Reply to comments within a day"], None,
     dict(body="""## 30 post frameworks
1. The mistake I made (and the fix)
2. What I'd do if I started again
3. Myth vs reality in [field]
4. A client question, answered properly
5. My process in 5 steps
6. Before / after (with the boring middle)
7. The tool stack I actually use
8. One number that changed my mind
9. Unpopular opinion — with reasons
10. Lessons from a failed project
11. A checklist people can save
12. How I'd explain [concept] to a new hire
13. The question I ask every client
14. What I stopped doing this year
15. A framework with a name
16. A template, shared in full
17. Behind the scenes of a real deliverable
18. 3 signs you need [solution]
19. What good looks like (with an example)
20. Respond to an industry trend
21. A story from the first job I ever had
22. The cost of not doing [thing]
23. Debate: two sides, my pick
24. Small wins this month
25. Reading list with one line each
26. Hiring / working-with lesson
27. A simple diagram post
28. Answering a comment from last week
29. The FAQ I wish I'd written sooner
30. A thank-you post that teaches something

## Weekly rhythm
| Day | Task | Time |
|---|---|---|
| Mon | Pick 3 frameworks, draft with AI | 30 min |
| Tue–Thu | Post + reply to comments | 20 min/day |
| Fri | Save ideas from the week | 10 min |
""")),
    ("seo-content-pipeline", "SEO Content Pipeline", "growth", 49, "Keyword to brief to draft to human edit — articles that deserve to rank.",
     [("data", "Keyword + search intent"), ("ai", "AI brief, outline, draft"), ("check", "Expert edit + facts"), ("action", "Publish + refresh")],
     ["Google Search Console", "Any keyword tool", "AI assistant", "Your CMS"],
     ["List 30 keywords from Search Console and customer questions; tag each with intent.",
      "For one keyword, read the top 5 results and note what they miss.",
      "Generate the brief with the prompt: intent, angle, outline, questions to answer, sources needed.",
      "Draft section by section; add real examples, screenshots and your own data.",
      "Edit for accuracy and voice; add internal links; publish.",
      "Refresh after 90 days using Search Console queries for the page."],
     "Create a content brief for the keyword '[keyword]' (intent: [intent]). Audience: [audience]. Include: angle that beats current results [notes], H2/H3 outline, 8 questions to answer, examples needed, internal links to [pages]. No made-up statistics — list facts that need a source.",
     ["Every fact sourced", "Written for people first", "Refresh date set on publish"], None,
     dict(body="""## Brief template
| Field | Your answer |
|---|---|
| Keyword / intent | |
| Reader & their situation | |
| Angle (what's missing today) | |
| Outline (H2/H3) | |
| Proof: examples, data, screenshots | |
| Internal links | |
| CTA | |

## Editor's checklist
[ ] The first 100 words answer the query
[ ] At least one original example or data point
[ ] Every statistic has a source link
[ ] Headings read as a useful outline on their own
[ ] Title under 60 characters, meta description under 155
""")),
    ("ugc-ad-script-studio", "UGC Ad Script Studio", "growth", 39, "Hooks, angles and 20 script templates for short-form ads — creator or AI-avatar ready.",
     [("data", "Customer language"), ("ai", "AI writes hook + script variants"), ("check", "Claims + compliance check"), ("action", "Test 3 hooks per angle")],
     ["AI assistant", "Reviews / survey answers / sales calls", "Any editor or AI video tool"],
     ["Collect 50 real customer phrases from reviews, DMs and calls; group them into 5 angles.",
      "For each angle, generate 10 hooks with the prompt; keep the 3 that sound like customers.",
      "Pick a script template (problem-solution, demo, objection, before-after, unboxing…).",
      "Check every claim: only say what's true and what you can show.",
      "Film or generate 3 hook variants per script; keep the body the same.",
      "Judge by hold rate and cost per result, not likes; iterate weekly."],
     "Write 10 hooks (under 8 words) and one 30-second UGC script for [product] using the [angle] angle. Customer language: [phrases]. Format: hook / problem / demo / proof / CTA with on-screen text. No claims we can't prove, no fake testimonials, disclose if it's an ad.",
     ["Real customer language, no invented reviews", "Claims provable on screen", "Ads disclosed as ads; AI avatars labelled where required"], None,
     dict(body="""## 20 script templates
1. Problem → product → proof
2. 'I tried X so you don't have to'
3. Three reasons I switched
4. Objection busting: 'But isn't it…?'
5. Before / after (honest)
6. Unboxing with first impressions
7. Day-in-the-life with the product
8. Mistakes people make with [category]
9. Comparison with the old way
10. Founder explains why it exists
11. Customer question answered on camera
12. 'Here's how it works' demo
13. Myth vs fact
14. What's in the box / what you get
15. 30-day check-in
16. Gift idea angle
17. 'Who this is NOT for'
18. Price breakdown — why it costs that
19. Step-by-step tutorial
20. Reacting to a real review

## Testing grid
| Angle | Hook A | Hook B | Hook C | Winner |
|---|---|---|---|---|
| | | | | |
""")),
    ("ad-creative-test-tracker", "Ad Creative Test Tracker", "growth", 39, "Log every creative, see CTR, CPA and ROAS — and a clear Scale / Keep / Kill call.",
     [("data", "Log spend + results"), ("ai", "Formulas score each ad"), ("check", "Scale / Keep / Kill"), ("action", "Brief the next round")],
     ["Excel or Google Sheets", "Your ads manager export"],
     ["Set your target CPA and minimum spend per test on the Settings tab.",
      "Log each creative: platform, angle, hook, format, spend, impressions, clicks, purchases, revenue.",
      "CTR, CPC, CPA and ROAS calculate automatically; the Verdict column says SCALE, KEEP, KILL or WAIT.",
      "Only judge creatives that reached the minimum spend (WAIT until then).",
      "Use the Angles tab to see which angle wins on average.",
      "Brief the next 5 creatives from the winning angle and hooks."],
     "Here are this week's creative results: [paste rows]. Using target CPA [target], suggest which angles to double down on and write 5 new hook ideas in the same style as the winners. Don't recommend changes on creatives below minimum spend.",
     ["Judge only after minimum spend", "One variable changed per test", "Numbers from the ads manager, not memory"], None,
     dict(xl="ads")),
    ("newsletter-engine", "Newsletter Engine", "growth", 29, "A repeatable weekly newsletter: format, idea bank, AI-assisted drafting, 1 hour a week.",
     [("data", "Save ideas all week"), ("ai", "AI drafts from your notes"), ("check", "You add the story"), ("action", "Send + measure")],
     ["Any email platform (beehiiv, Kit, Mailchimp…)", "AI assistant", "Notes app"],
     ["Choose one promise: what readers get every week in one sentence.",
      "Pick the format: 1 idea, 1 example, 1 resource, 1 question (template included).",
      "Save ideas all week; on writing day paste notes into the prompt.",
      "Rewrite the draft with one personal story or real example.",
      "Send the same day and time each week; reply to every reader reply.",
      "Monthly: look at opens and clicks per section; keep what readers use."],
     "Draft this week's [newsletter] issue from my notes: [notes]. Format: subject line options (5), intro (2 lines), one idea (150 words), one example, one resource with why it's useful, one question for readers. My voice: [voice]. Nothing invented.",
     ["Every issue has a real example", "Subscribers opted in", "Easy unsubscribe"], None,
     dict(body="""## Issue template
- **Subject:** 5 options, pick the clearest
- **Intro:** 2 lines, why this matters this week
- **The idea:** 150 words
- **Example:** a real case, screenshot or story
- **Resource:** one link + why it's worth their time
- **Question:** one thing to reply with

## Writing-day checklist
[ ] Notes pasted, draft generated
[ ] Personal story added
[ ] Links checked
[ ] Test email sent to yourself
[ ] Scheduled for the usual time
""")),
    # ---------------- Operator Kits
    ("team-prompt-library", "Team Prompt Library", "ops", 39, "100 tested prompts for sales, marketing, ops, people and finance — in one editable doc.",
     [("data", "Pick the department"), ("ai", "Fill the [brackets]"), ("check", "Review the output"), ("action", "Save team favourites")],
     ["Word or Google Docs", "ChatGPT, Claude or Gemini"],
     ["Share the doc with your team in Google Docs or SharePoint.",
      "Each department lead picks 5 prompts to try this week.",
      "Fill every [bracket] with real context — the more specific, the better the output.",
      "Ask for 2–3 options, pick one, edit it.",
      "Save the best edited versions in the 'Team favourites' section.",
      "Review monthly: remove prompts nobody uses."],
     "Act as [role]. Context: [context]. Task: [task]. Constraints: [constraints]. Give me 3 options, then recommend one and explain why in one sentence.",
     ["No confidential data pasted into AI tools without approval", "Outputs reviewed before use", "Favourites owned by a named person"], None,
     dict(doc="prompts")),
    ("sop-builder-kit", "SOP Builder Kit", "ops", 39, "Turn messy know-how into clear SOPs — template, interview script and AI prompts.",
     [("data", "Record the expert"), ("ai", "AI structures the SOP"), ("check", "Expert approves"), ("action", "Publish + review date")],
     ["Word or Google Docs", "AI assistant", "Screen recorder (Loom or similar)"],
     ["List your 10 most repeated processes; start with the one that breaks most often.",
      "Run the 15-minute interview script with the person who does it best (record it).",
      "Paste the transcript into the prompt to get a draft SOP in the template.",
      "Have the expert correct it; add screenshots for every tricky step.",
      "Publish in one shared folder with an owner and a review date.",
      "Test it: someone new follows the SOP while you watch silently."],
     "Turn this process transcript into an SOP using the template: purpose, owner, when to use, tools, numbered steps (one action each), checks, common mistakes, escalation. Keep the expert's wording where it's precise. Transcript: [paste]",
     ["Every SOP has an owner and review date", "Tested by someone new", "Sensitive steps (payments, access) double-checked"], None,
     dict(doc="sop")),
    ("client-onboarding-os", "Client Onboarding OS", "ops", 49, "Welcome pack, intake questionnaire, kickoff agenda and 30-day checklist for service businesses.",
     [("trigger", "Contract signed"), ("action", "Welcome pack + intake"), ("check", "Kickoff call"), ("data", "30-day checklist")],
     ["Word or Google Docs", "Your email + calendar", "Optional: form tool for the intake"],
     ["Customise the welcome email and pack with your process, contacts and response times.",
      "Turn the intake questionnaire into a form (or send the doc).",
      "Send both within one hour of the contract being signed.",
      "Run the kickoff with the agenda: goals, success measures, access, timeline, communication.",
      "Work the 30-day checklist; tick items in the shared doc so the client sees progress.",
      "At day 30, run the check-in questions and adjust the plan."],
     "Using this client's intake answers [paste], write a kickoff brief: their goals in their words, success measures, risks, what we need from them by when, and 5 questions to ask on the call.",
     ["Access requests use least privilege", "Client sees the timeline in writing", "Day-30 check-in booked at kickoff"], None,
     dict(doc="onboarding")),
    ("automation-roi-calculator", "Automation ROI Calculator", "ops", 29, "Rank your repetitive tasks by hours and dollars — know what to automate first.",
     [("data", "List repeated tasks"), ("ai", "Formulas calculate cost"), ("check", "Payback in months"), ("action", "Automate HIGH first")],
     ["Excel or Google Sheets"],
     ["Set the hourly cost of the person doing the work on the Settings tab.",
      "List every task done more than weekly: minutes each, times per week, setup hours to automate.",
      "Hours/month, $/month and payback months calculate automatically.",
      "Priority flags HIGH for 10+ hours a month.",
      "Automate the top HIGH task first; log the real time saved after a month.",
      "Re-rank quarterly."],
     "Here are my repeated tasks with time per week: [list]. Suggest which could be automated with no-code tools, which need a human, and what the first automation should be. Don't estimate savings — I'll measure them.",
     ["Estimates based on your real timings", "Measure after automating", "Keep a human where judgement matters"], None,
     dict(xl="roi")),
    ("ai-tool-stack-audit", "AI Tool Stack Audit", "ops", 29, "Every AI and SaaS subscription in one sheet — cost, usage, owner and a Keep / Review / Cancel call.",
     [("data", "List every subscription"), ("ai", "Formulas annualise cost"), ("check", "Keep / Review / Cancel"), ("action", "Cancel before renewal")],
     ["Excel or Google Sheets", "Card / bank statements"],
     ["Pull 3 months of card statements and list every software subscription.",
      "Add owner, monthly cost, seats, uses per week and a 1–5 value score.",
      "Annual cost and verdict calculate automatically (KEEP, REVIEW, CANCEL).",
      "Check the Renewals tab: anything renewing in the next 30 days is flagged.",
      "Cancel or downgrade before renewal dates; reassign unused seats.",
      "Repeat the audit every quarter."],
     "Here is our tool list with cost, seats and usage: [rows]. Find overlaps (tools doing the same job), suggest which to consolidate, and list questions to ask each owner before cancelling.",
     ["Owner confirms before cancelling", "Data export done before closing an account", "Renewal dates in the calendar"], None,
     dict(xl="stack")),
    ("agency-proposal-kit", "AI Agency Proposal & Pricing Kit", "ops", 59, "Productised offers, a 3-tier pricing builder and a proposal template that closes clearly.",
     [("data", "Discovery call notes"), ("ai", "AI drafts the proposal"), ("check", "You set scope + price"), ("action", "Send + follow up")],
     ["Word or Google Docs", "AI assistant", "E-signature tool (optional)"],
     ["Pick 1–3 productised offers from the offer menu (audit, build, retainer).",
      "Set prices with the 3-tier builder: what's included, timeline, price per tier.",
      "After each discovery call, paste notes into the prompt for a first draft.",
      "Edit scope, assumptions and timeline yourself — never let AI set the price.",
      "Send within 24 hours with a clear next step and expiry date.",
      "Follow up on day 3 and day 7 with the included messages."],
     "Using these discovery notes [notes], draft a proposal: client goal in their words, recommended package [tier], scope (in/out), timeline, assumptions, next step. Keep it under 2 pages. Don't promise results or time saved.",
     ["Prices set by you, not AI", "Scope and out-of-scope explicit", "No guaranteed outcomes"], None,
     dict(doc="proposal")),
]

# ---------------------------------------------------------------- product documents
NOTE = "> Results depend on your data, volume and how you use the system. Keep a person in the loop wherever output reaches a customer, candidate or employee."
WF_FILES = {}  # slug -> workflow dict (filled when building)


def guide_md(w, extra):
    slug, name, cat, price, tag, flow, tools, steps, prompt, checks = w[:10]
    md = f"# {name}\n{tag}\n\n## How it runs\n" + " → ".join(f"**{k.upper()}**: {t}" for k, t in flow) + f"\n\n{NOTE}\n\n## What you need\n" + "\n".join(f"- {t}" for t in tools)
    if extra.get("wf"):
        md += ("\n\n## What's in the download\n| File | What it is |\n|---|---|\n"
               f"| `{slug}.json` | The n8n workflow — import it via Workflows → ⋯ → Import from File |\n"
               f"| `{slug}-sheet-template.xlsx` | Google Sheets template with the exact tabs and headers the workflow uses |\n"
               + ("| `chat-widget.html` | A small chat widget for your website — paste your webhook URL into it |\n" if extra.get("widget") else "")
               + "| This guide | Setup, prompt, tests and troubleshooting |\n")
        md += "\n## Sheet tabs\n" + "\n".join(f"- **{t}**: " + ", ".join(h) for t, h in extra["tabs"].items())
    md += "\n\n## Set it up — step by step\n" + "\n".join(f"{i}. {s}" for i, s in enumerate(steps, 1))
    md += f"\n\n## The prompt\nReplace the [brackets]. In the workflow this lives in the Settings and 'Build AI request' nodes.\n\n> {prompt}\n"
    if extra.get("body"):
        md += "\n" + extra["body"]
    md += "\n## Quality checks\n" + "\n".join(f"[ ] {c}" for c in checks)
    if extra.get("wf"):
        md += ("\n\n## Test before you activate\n[ ] Run with 3–5 realistic test inputs, including one bad/empty one\n[ ] Check every output field lands in the right sheet column\n"
               "[ ] Turn on n8n error notifications (Settings → Error workflow)\n[ ] Note your OpenAI usage after a week and set a monthly limit in your OpenAI account\n\n"
               "## Troubleshooting\n| Problem | Fix |\n|---|---|\n| 'AI response was not valid JSON' | The model must support JSON mode; keep `response_format` as is and check the prompt still asks for JSON |\n"
               "| Sheet node can't find columns | Headers in row 1 must match the template exactly |\n| Credential errors | Reconnect the credential; Google tokens expire if the app is in testing mode |\n"
               "| Costs rising | Add an IF/filter before the AI step; use a smaller model in Settings |\n| Webhook not reachable | Use the Production URL and make sure the workflow is Active |\n")
    md += ("\n## Track it\n| Week | Runs | Minutes saved (your estimate) | Errors caught | Notes |\n|---|---|---|---|---|\n| 1 | | | | |\n| 2 | | | | |\n| 3 | | | | |\n| 4 | | | | |\n")
    return md


# ---------- n8n workflows (built with the shared helpers in tools/n8n_workflows.py)
SET = """// ⚙️ SETTINGS — edit once.
const config = {
  model: 'gpt-4.1-mini',             // any current OpenAI chat model
  businessName: 'Your Company',
  ownerEmail: 'you@example.com',     // alerts and summaries go here
__EXTRA__};
return $input.all().map(item => ({ json: { ...item.json, config }, pairedItem: item.pairedItem }));"""

PARSE = """// Parse the AI's JSON answer and keep the original fields.
return $input.all().map((item, i) => {
  const src = $('__SRC__').all()[i]?.json || {};
  let ai = {};
  try { ai = JSON.parse(item.json.choices[0].message.content); } catch (e) { ai = { error: 'AI response was not valid JSON' }; }
  return { json: { ...src, body: undefined, ai }, pairedItem: { item: i } };
});"""


def _settings(w, pos, extra):
    return N.code(w, "Settings", SET.replace("__EXTRA__", extra), pos)


def _parse(w, name, src, pos):
    return N.code(w, name, PARSE.replace("__SRC__", src), pos)


def _req(system_js, user_js, temp=0.3):
    return ("// Build the AI request (system rules + this item).\nconst cfg = $('Settings').first().json.config;\nreturn $input.all().map((item, i) => {\n  const d = item.json;\n"
            f"  const system = {system_js};\n  const user = {user_js};\n"
            f"  return {{ json: {{ ...d, body: {{ model: cfg.model, temperature: {temp}, response_format: {{ type: 'json_object' }}, messages: [{{ role: 'system', content: system }}, {{ role: 'user', content: user }}] }} }}, pairedItem: {{ item: i }} }};\n}});")


def _webhook(w, path, pos):
    return w.add("Chat message (webhook)", "webhook", 2, {"httpMethod": "POST", "path": path, "responseMode": "responseNode", "options": {"allowedOrigins": "*"}}, pos,
                 webhookId=str(uuid.uuid4()))


def _respond(w, pos, body="={{ JSON.stringify({ reply: $json.ai.reply || 'Sorry — something went wrong. Please try again.', handoff: !!$json.ai.handoff }) }}"):
    return w.add("Reply to chat", "respondToWebhook", 1.1, {"respondWith": "json", "responseBody": body, "options": {}}, pos)


def _if(w, name, expr, pos):
    return N.if_true(w, name, expr, pos)


def _gmail(w, name, to, subject, msg, pos):
    return N.gmail_send(w, name, to, subject, msg, pos)


def _sheet_tab(w, name, tab, pos):
    return N.sheet_append(w, name, tab, pos)


def _note(w, title, what, needs, tabs):
    w.note(f"## {title}\n{what}\n\n**Needs:** {needs}\n**Sheet tabs:** {', '.join('`' + t + '`' for t in tabs)}\n\n"
           "**Setup**\n1. Open **Settings** and fill in your details.\n2. Connect the credentials marked ⚠️ (OpenAI, Google Sheets, Gmail).\n"
           "3. In each Google Sheets node pick your copy of the sheet template.\n4. **Test workflow** with realistic inputs, then switch **Active** on.\n\n"
           "Flow Mart · flowmart.co", [-120, -520], 600, 460, 4)


def build_workflow(w_):
    slug, name = w_[0], w_[1]
    x = w_[11]
    kind, tabs = x["wf"], list(x["tabs"])
    w = N.WF(f"Flow Mart · {name}")
    if kind == "lead":
        _note(w, name, "Scores every form lead for fit and intent, saves it to your Leads sheet and emails you the hot ones with a reply draft.", "OpenAI key, Google Sheets, Gmail", tabs)
        N.form(w, "Lead form", "Tell us about your project", "We reply within one business day. Your details are only used to answer your request.",
               [("Name", None, {"requiredField": True}), ("Email", "email", {"requiredField": True}), ("Company", None), ("Website", None),
                ("What do you need?", "textarea", {"requiredField": True}),
                ("Monthly budget", "dropdown", {"fieldOptions": {"values": [{"option": "Under $1k"}, {"option": "$1k–$5k"}, {"option": "$5k–$20k"}, {"option": "$20k+"}]}}),
                ("Timeline", "dropdown", {"fieldOptions": {"values": [{"option": "This month"}, {"option": "This quarter"}, {"option": "Just exploring"}]}})], [0, 0], "lead-form")
        _settings(w, [240, 0], "  offer: 'What you sell, in one line',\n  idealCustomer: 'Who is a great fit',\n  rubric: '5 = clear need + budget + timeline this quarter; 1 = no fit or spam',\n")
        N.code(w, "Build AI request", _req("`You qualify inbound leads for ${cfg.businessName}, which sells: ${cfg.offer}. Ideal customer: ${cfg.idealCustomer}. Rubric: ${cfg.rubric}. Return JSON {score (1-5), fit (1-5), intent (1-5), segment, summary (1 line), next_step, reply_draft (under 90 words, friendly, no promises)}. Use only the answers given.`",
                                       "JSON.stringify({ name: d.Name, company: d.Company, website: d.Website, need: d['What do you need?'], budget: d['Monthly budget'], timeline: d.Timeline })"), [480, 0])
        N.openai(w, "AI scores lead", [720, 0])
        N.code(w, "Read AI answer", """return $input.all().map((item, i) => {
  const d = $('Build AI request').all()[i].json; let ai = {};
  try { ai = JSON.parse(item.json.choices[0].message.content); } catch (e) { ai = { score: 0, summary: 'AI response was not valid JSON' }; }
  return { json: { Date: new Date().toISOString().slice(0, 10), Name: d.Name, Email: d.Email, Company: d.Company || '', Website: d.Website || '',
    Need: d['What do you need?'], Budget: d['Monthly budget'] || '', Timeline: d.Timeline || '', Score: ai.score, Segment: ai.segment || '',
    Summary: ai.summary || '', 'Next step': ai.next_step || '', 'Reply draft': ai.reply_draft || '', Status: 'New', hot: Number(ai.score) >= 4 }, pairedItem: { item: i } };
});""", [960, 0])
        N.code(w, "Sheet columns", "return $input.all().map((it, i) => { const { hot, ...row } = it.json; return { json: row, pairedItem: { item: i } }; });", [1200, -140])
        _sheet_tab(w, "Save lead", "Leads", [1440, -140])
        _if(w, "Hot lead?", "={{ $json.hot }}", [1200, 140])
        _gmail(w, "Email me the hot lead", "={{ $('Settings').first().json.config.ownerEmail }}", "=🔥 Hot lead: {{ $json.Name }} ({{ $json.Company }}) — {{ $json.Score }}/5",
               "={{ $json.Summary }}\n\nNeed: {{ $json.Need }}\nBudget: {{ $json.Budget }} · Timeline: {{ $json.Timeline }}\nEmail: {{ $json.Email }}\n\nSuggested reply:\n{{ $json['Reply draft'] }}", [1440, 120])
        w.chain("Lead form", "Settings", "Build AI request", "AI scores lead", "Read AI answer", "Sheet columns", "Save lead")
        w.link("Read AI answer", "Hot lead?"); w.link("Hot lead?", "Email me the hot lead", 0)
    elif kind == "inbox":
        _note(w, name, "Labels and prioritises every new email, logs it, and leaves a reply draft in the thread when one is needed. Nothing is sent automatically.", "OpenAI key, Gmail, Google Sheets", tabs)
        w.add("New email", "gmailTrigger", 1.2, {"pollTimes": {"item": [{"mode": "everyMinute"}]}, "filters": {}}, [0, 0])
        _settings(w, [240, 0], "  labels: 'Client, Lead, Invoice, Team, Newsletter, Urgent, Other',\n  vipSenders: 'ceo@yourcompany.com',\n  tone: 'warm, concise, professional',\n")
        N.code(w, "Build AI request", _req("`You triage email for ${cfg.businessName}. Labels: ${cfg.labels}. VIP senders (priority 1): ${cfg.vipSenders}. Return JSON {label, priority (1-3), summary (1 line), needs_reply (boolean), draft_reply (under 90 words, tone: ${cfg.tone}; never promise dates, prices or refunds)}.`",
                                       "JSON.stringify({ from: d.From || d.from, subject: d.Subject || d.subject, text: (d.snippet || d.text || '').slice(0, 4000) })"), [480, 0])
        N.openai(w, "AI triages email", [720, 0])
        N.code(w, "Read AI answer", """return $input.all().map((item, i) => {
  const d = $('Build AI request').all()[i].json; let ai = {};
  try { ai = JSON.parse(item.json.choices[0].message.content); } catch (e) { ai = { label: 'Other', priority: 3, summary: 'AI response was not valid JSON', needs_reply: false }; }
  return { json: { Date: new Date().toISOString(), From: d.From || d.from, Subject: d.Subject || d.subject, Label: ai.label, Priority: ai.priority, Summary: ai.summary,
    'Needs reply': !!ai.needs_reply, threadId: d.threadId, draft: ai.draft_reply || '', needs: !!ai.needs_reply }, pairedItem: { item: i } };
});""", [960, 0])
        N.code(w, "Sheet columns", "return $input.all().map((it, i) => { const { threadId, draft, needs, ...row } = it.json; return { json: row, pairedItem: { item: i } }; });", [1200, -140])
        _sheet_tab(w, "Log to Inbox sheet", "Inbox", [1440, -140])
        _if(w, "Needs a reply?", "={{ $json.needs }}", [1200, 140])
        w.add("Create draft reply", "gmail", 2.1, {"resource": "draft", "subject": "=Re: {{ $json.Subject }}", "message": "={{ $json.draft }}",
                                                   "options": {"threadId": "={{ $json.threadId }}", "sendTo": "={{ $json.From }}"}}, [1440, 120])
        w.chain("New email", "Settings", "Build AI request", "AI triages email", "Read AI answer", "Sheet columns", "Log to Inbox sheet")
        w.link("Read AI answer", "Needs a reply?"); w.link("Needs a reply?", "Create draft reply", 0)
    elif kind == "invoice":
        _note(w, name, "Every weekday it finds unpaid, overdue invoices and leaves a polite reminder draft in Gmail for you to send. It records the date so nobody gets two reminders in a week.", "OpenAI key, Google Sheets, Gmail", tabs)
        w.add("Every weekday 9:00", "scheduleTrigger", 1.2, {"rule": {"interval": [{"field": "weeks", "triggerAtDay": [1, 2, 3, 4, 5], "triggerAtHour": 9}]}}, [0, 0])
        _settings(w, [240, 0], "  paymentLink: 'https://your-payment-link',\n  tone: 'friendly',\n")
        N.sheet_read(w, "Read invoices", "Invoices", [480, 0])
        N.code(w, "Find overdue", """// Unpaid, past due, and not reminded in the last 7 days.
const day = 86400000, now = Date.now();
return $input.all().filter(i => {
  const r = i.json; if (!r['Invoice #'] || String(r.Status).toLowerCase() === 'paid') return false;
  const due = new Date(r['Due date']).getTime(); if (!due || due > now) return false;
  const last = r['Last reminder'] ? new Date(r['Last reminder']).getTime() : 0;
  return now - last > 7 * day;
}).map(i => ({ json: { ...i.json, daysOverdue: Math.floor((now - new Date(i.json['Due date']).getTime()) / day) } }));""", [720, 0])
        N.code(w, "Build AI request", _req("`You write payment reminders for ${cfg.businessName}. Tone: ${cfg.tone}; firmer after 30 days, never threatening. Include this payment link: ${cfg.paymentLink}. Return JSON {subject, body (3 short paragraphs, offer help if there is a problem)}.`",
                                       "JSON.stringify({ invoice: d['Invoice #'], client: d.Client, amount: d.Amount, currency: d.Currency, due: d['Due date'], daysOverdue: d.daysOverdue })"), [960, 0])
        N.openai(w, "AI writes reminder", [1200, 0])
        _parse(w, "Read AI answer", "Build AI request", [1440, 0])
        w.add("Create reminder draft", "gmail", 2.1, {"resource": "draft", "subject": "={{ $json.ai.subject }}", "message": "={{ $json.ai.body }}", "options": {"sendTo": "={{ $json.Email }}"}}, [1680, -120])
        N.code(w, "Mark reminded", "return $('Read AI answer').all().map((it, i) => ({ json: { 'Invoice #': it.json['Invoice #'], 'Last reminder': new Date().toISOString().slice(0, 10), 'Reminders sent': (Number(it.json['Reminders sent']) || 0) + 1 }, pairedItem: { item: i } }));", [1680, 120])
        N.sheet_update(w, "Update invoice row", "Invoices", "Invoice #", [1920, 120])
        w.chain("Every weekday 9:00", "Settings", "Read invoices", "Find overdue", "Build AI request", "AI writes reminder", "Read AI answer", "Create reminder draft")
        w.link("Read AI answer", "Mark reminded"); w.link("Mark reminded", "Update invoice row")
    elif kind == "meeting":
        _note(w, name, "Paste a meeting transcript into the form; decisions and tasks land in your Tasks sheet and a summary arrives by email.", "OpenAI key, Google Sheets, Gmail", tabs)
        N.form(w, "Transcript form", "Meeting → action items", "Paste the transcript. Nothing is stored except the summary and tasks.",
               [("Meeting title", None, {"requiredField": True}), ("Date", "date"), ("Transcript", "textarea", {"requiredField": True})], [0, 0], "meeting-notes")
        _settings(w, [240, 0], "  team: 'Alex (alex@…), Sam (sam@…)',\n")
        N.code(w, "Build AI request", _req("`Extract from a meeting transcript for ${cfg.businessName}. Team: ${cfg.team}. Return JSON {summary (5 lines), decisions[], tasks[{task, owner, due}]}. Owners must be people named in the transcript; if no due date was said use 'not set'. Invent nothing.`",
                                       "`Meeting: ${d['Meeting title']}\\n\\n${String(d.Transcript).slice(0, 60000)}`", 0.2), [480, 0])
        N.openai(w, "AI extracts actions", [720, 0])
        _parse(w, "Read AI answer", "Build AI request", [960, 0])
        N.code(w, "One row per task", "const d = $input.first().json; return (d.ai.tasks || []).map(t => ({ json: { Meeting: d['Meeting title'], Date: d.Date || new Date().toISOString().slice(0, 10), Task: t.task, Owner: t.owner, Due: t.due, Status: 'Open' } }));", [1200, -120])
        _sheet_tab(w, "Save tasks", "Tasks", [1440, -120])
        _gmail(w, "Email the summary", "={{ $('Settings').first().json.config.ownerEmail }}", "=Summary: {{ $json['Meeting title'] }}",
               "={{ $json.ai.summary }}\n\nDecisions:\n- {{ ($json.ai.decisions || []).join('\\n- ') }}\n\nTasks:\n{{ ($json.ai.tasks || []).map(t => '- ' + t.task + ' — ' + t.owner + ' (' + t.due + ')').join('\\n') }}", [1200, 120])
        w.chain("Transcript form", "Settings", "Build AI request", "AI extracts actions", "Read AI answer", "One row per task", "Save tasks")
        w.link("Read AI answer", "Email the summary")
    elif kind == "repurpose":
        _note(w, name, "One long piece in; LinkedIn post, X thread, newsletter blurb and 5 hooks saved as drafts in your Content sheet.", "OpenAI key, Google Sheets, Gmail", tabs)
        N.form(w, "Source form", "Repurpose a piece", "Paste an article, transcript or notes.",
               [("Title", None, {"requiredField": True}), ("Source text", "textarea", {"requiredField": True}), ("Audience", None)], [0, 0], "repurpose")
        _settings(w, [240, 0], "  voice: 'Plain, specific, a little dry. Short sentences.',\n  examples: 'Paste two of your best posts here',\n  banned: 'game-changer, unlock, delve',\n")
        N.code(w, "Build AI request", _req("`Repurpose content for ${cfg.businessName}. Voice: ${cfg.voice}. Example posts: ${cfg.examples}. Never use: ${cfg.banned}. Return JSON {linkedin_post (≤1300 chars), x_thread (array of 5-7 posts), newsletter_blurb (≤120 words), hooks (array of 5)}. Use facts from the source only.`",
                                       "`Audience: ${d.Audience || 'general'}\\nTitle: ${d.Title}\\n\\n${String(d['Source text']).slice(0, 50000)}`", 0.7), [480, 0])
        N.openai(w, "AI repurposes", [720, 0])
        N.code(w, "Read AI answer", """return $input.all().map((item, i) => {
  const d = $('Build AI request').all()[i].json; let ai = {};
  try { ai = JSON.parse(item.json.choices[0].message.content); } catch (e) { ai = {}; }
  return { json: { Date: new Date().toISOString().slice(0, 10), Title: d.Title, 'LinkedIn post': ai.linkedin_post || '', 'X thread': (ai.x_thread || []).join('\\n\\n'),
    'Newsletter blurb': ai.newsletter_blurb || '', Hooks: (ai.hooks || []).join('\\n'), Status: 'Draft' }, pairedItem: { item: i } };
});""", [960, 0])
        _sheet_tab(w, "Save drafts", "Content", [1200, -120])
        _gmail(w, "Email me the drafts", "={{ $('Settings').first().json.config.ownerEmail }}", "=Drafts ready: {{ $json.Title }}",
               "=LINKEDIN\n{{ $json['LinkedIn post'] }}\n\nX THREAD\n{{ $json['X thread'] }}\n\nNEWSLETTER\n{{ $json['Newsletter blurb'] }}\n\nHOOKS\n{{ $json.Hooks }}", [1200, 120])
        w.chain("Source form", "Settings", "Build AI request", "AI repurposes", "Read AI answer", "Save drafts")
        w.link("Read AI answer", "Email me the drafts")
    elif kind == "kpi":
        _note(w, name, "Every Monday it reads your Metrics sheet and emails a plain-English digest: headline, wins, risks and actions. Numbers come from the sheet only.", "OpenAI key, Google Sheets, Gmail", tabs)
        w.add("Every Monday 8:00", "scheduleTrigger", 1.2, {"rule": {"interval": [{"field": "weeks", "triggerAtDay": [1], "triggerAtHour": 8}]}}, [0, 0])
        _settings(w, [240, 0], "  recipients: 'you@example.com, team@example.com',\n  focus: 'Revenue, new customers, conversion',\n")
        N.sheet_read(w, "Read metrics", "Metrics", [480, 0])
        N.code(w, "Build AI request", """// Last 6 weeks of rows → one AI request.
const cfg = $('Settings').first().json.config;
const rows = $input.all().map(i => i.json).filter(r => r.Week).slice(-6);
const system = `You write a weekly KPI digest for ${cfg.businessName}. Focus: ${cfg.focus}. Quote numbers exactly as given; the only calculation allowed is week-over-week change. Return JSON {headline, wins[3], risks[3], actions[3]}.`;
return [{ json: { rows, body: { model: cfg.model, temperature: 0.3, response_format: { type: 'json_object' }, messages: [{ role: 'system', content: system }, { role: 'user', content: JSON.stringify(rows) }] } } }];""", [720, 0])
        N.openai(w, "AI writes digest", [960, 0])
        _parse(w, "Read AI answer", "Build AI request", [1200, 0])
        _gmail(w, "Email the digest", "={{ $('Settings').first().json.config.recipients }}", "=Weekly KPIs: {{ $json.ai.headline }}",
               "={{ $json.ai.headline }}\n\nWINS\n- {{ ($json.ai.wins || []).join('\\n- ') }}\n\nRISKS\n- {{ ($json.ai.risks || []).join('\\n- ') }}\n\nTHIS WEEK\n- {{ ($json.ai.actions || []).join('\\n- ') }}", [1440, 0])
        w.chain("Every Monday 8:00", "Settings", "Read metrics", "Build AI request", "AI writes digest", "Read AI answer", "Email the digest")
    elif kind == "feedback":
        _note(w, name, "Every Friday: tags new feedback rows with theme, sentiment and summary, writes the tags back, and emails a digest with real quotes.", "OpenAI key, Google Sheets, Gmail", tabs)
        w.add("Every Friday 16:00", "scheduleTrigger", 1.2, {"rule": {"interval": [{"field": "weeks", "triggerAtDay": [5], "triggerAtHour": 16}]}}, [0, 0])
        _settings(w, [240, 0], "  themes: 'Onboarding, Pricing, Performance, Support, Features, Other',\n")
        N.sheet_read(w, "Read feedback", "Feedback", [480, 0])
        N.code(w, "Build AI request", """// Untagged rows only (max 150 per run).
const cfg = $('Settings').first().json.config;
const rows = $input.all().map(i => i.json).filter(r => r.ID && !r.Tagged).slice(0, 150).map(r => ({ id: r.ID, text: String(r.Text).slice(0, 800) }));
const system = `Tag customer feedback for ${cfg.businessName}. Themes: ${cfg.themes}. Return JSON {items:[{id, theme, sentiment (positive|neutral|negative), summary}], digest: {top_themes:[{theme, count, quotes[2]}], note}}. Quotes must be exact, short and anonymous.`;
return [{ json: { count: rows.length, body: { model: cfg.model, temperature: 0.2, response_format: { type: 'json_object' }, messages: [{ role: 'system', content: system }, { role: 'user', content: JSON.stringify(rows) }] } } }];""", [720, 0])
        N.openai(w, "AI tags feedback", [960, 0])
        _parse(w, "Read AI answer", "Build AI request", [1200, 0])
        N.code(w, "One row per item", "const ai = $input.first().json.ai || {}; return (ai.items || []).map(t => ({ json: { ID: t.id, Theme: t.theme, Sentiment: t.sentiment, Summary: t.summary, Tagged: new Date().toISOString().slice(0, 10) } }));", [1440, -120])
        N.sheet_update(w, "Write tags", "Feedback", "ID", [1680, -120])
        _gmail(w, "Email the digest", "={{ $('Settings').first().json.config.ownerEmail }}", "=Feedback this week: {{ $json.count }} new items",
               "={{ ((($json.ai.digest || {}).top_themes) || []).map(t => t.theme + ' (' + t.count + ')\\n  “' + (t.quotes || []).join('”\\n  “') + '”').join('\\n\\n') }}\n\n{{ ($json.ai.digest || {}).note || '' }}", [1440, 120])
        w.chain("Every Friday 16:00", "Settings", "Read feedback", "Build AI request", "AI tags feedback", "Read AI answer", "One row per item", "Write tags")
        w.link("Read AI answer", "Email the digest")
    elif kind in ("support", "kb", "order", "booking"):
        cfgx = {"support": "  tone: 'warm and clear',\n  hours: 'Mon–Fri 9:00–17:00',\n",
                "kb": "  kbOwner: 'ops@yourcompany.com',\n",
                "order": "  policy: 'Ships in 1–2 business days. Returns within 30 days, unused. Refunds within 5 business days of receiving the return.',\n",
                "booking": "  services: 'Consultation (30 min), Follow-up (15 min)',\n  rules: 'Book at least 24h ahead. One slot per person per day.',\n"}[kind]
        tab = {"support": "FAQ", "kb": "Docs", "order": "Orders", "booking": "Slots"}[kind]
        what = {"support": "Your website chat agent: answers from the FAQ tab, logs every conversation and emails you when a person is needed.",
                "kb": "Internal Q&A: answers teammates from the Docs tab with sources, and logs unanswered questions so you know what to document.",
                "order": "Order support: looks up the order only when the email matches, answers by your policy and hands refunds/complaints to a person.",
                "booking": "Booking agent: offers only open slots from the Slots tab, collects name/email/service and saves confirmed bookings."}[kind]
        _note(w, name, what + " Add `chat-widget.html` to your site and paste the Production webhook URL into it.", "OpenAI key, Google Sheets" + (", Gmail" if kind != "kb" else ""), tabs)
        _webhook(w, slug, [0, 0])
        _settings(w, [240, 0], cfgx)
        N.sheet_read(w, f"Load {tab}", tab, [480, 0])
        sys_js = {
            "support": "`You are the website support assistant for ${cfg.businessName}. Tone: ${cfg.tone}. Hours: ${cfg.hours}. Answer ONLY from this FAQ:\\n${ctx}\\nIf the answer isn't there, say you'll connect them with the team and set handoff true. Say you are an AI assistant if asked. Under 80 words. Never invent prices, policies or dates. Return JSON {reply, handoff}.`",
            "kb": "`Answer a teammate at ${cfg.businessName} using ONLY these docs:\\n${ctx}\\nCite the doc titles you used. If the docs don't cover it, say so and suggest asking ${cfg.kbOwner}. Return JSON {reply, sources (array), answered (boolean)}.`",
            "order": "`You are the order assistant for ${cfg.businessName}. Policy: ${cfg.policy}. Order data (empty if the email did not match): ${ctx}. Never reveal order details unless the order data is present. For refunds, damage or complaints set handoff true and say a person will reply by email. Under 70 words. Return JSON {reply, handoff}.`",
            "booking": "`You book appointments for ${cfg.businessName}. Services: ${cfg.services}. Rules: ${cfg.rules}. Open slots (only offer these):\\n${ctx}\\nCollect name, email, service and one slot ID. When the visitor has confirmed all four, return booking; otherwise booking is null. Under 70 words. Return JSON {reply, booking: {name, email, service, slotId} | null, handoff: false}.`"}[kind]
        ctx_js = {
            "support": "$('Load FAQ').all().map(r => `Q: ${r.json.Question}\\nA: ${r.json.Answer} ${r.json.Link || ''}`).join('\\n\\n')",
            "kb": "$('Load Docs').all().map(r => `# ${r.json.Title}\\n${String(r.json.Content).slice(0, 6000)}`).join('\\n\\n')",
            "order": "JSON.stringify($('Load Orders').all().map(r => r.json).find(o => String(o['Order #']) === String(d.orderId || '') && String(o.Email).toLowerCase() === String(d.email || '').toLowerCase()) || {})",
            "booking": "$('Load Slots').all().map(r => r.json).filter(s => String(s.Status).toLowerCase() === 'open').map(s => `${s['Slot ID']}: ${s.Date} ${s.Time} — ${s.Service}`).join('\\n')"}[kind]
        N.code(w, "Build AI request", f"""// Visitor message + recent history → AI request. Body sent by the widget: {{ message, sessionId, history, email?, orderId? }}
const cfg = $('Settings').first().json.config;
const d = $('Chat message (webhook)').first().json.body || {{}};
const ctx = {ctx_js};
const system = {sys_js};
const history = (d.history || []).slice(-8).map(m => ({{ role: m.role === 'assistant' ? 'assistant' : 'user', content: String(m.content).slice(0, 2000) }}));
return [{{ json: {{ message: d.message, sessionId: d.sessionId || '', orderId: d.orderId || '', body: {{ model: cfg.model, temperature: 0.3, response_format: {{ type: 'json_object' }}, messages: [{{ role: 'system', content: system }}, ...history, {{ role: 'user', content: String(d.message || '').slice(0, 2000) }}] }} }} }}];""", [720, 0])
        N.openai(w, "AI answers", [960, 0])
        _parse(w, "Read AI answer", "Build AI request", [1200, 0])
        _respond(w, [1440, -160])
        log_tab = {"support": "Conversations", "kb": "Questions", "order": "Conversations", "booking": None}[kind]
        if log_tab:
            row = {"support": "{ Time: new Date().toISOString(), Session: d.sessionId, Message: d.message, Reply: d.ai.reply, Handoff: !!d.ai.handoff }",
                   "kb": "{ Time: new Date().toISOString(), Question: d.message, Answer: d.ai.reply, Sources: (d.ai.sources || []).join(', '), Answered: !!d.ai.answered }",
                   "order": "{ Time: new Date().toISOString(), 'Order #': d.orderId, Message: d.message, Reply: d.ai.reply, Handoff: !!d.ai.handoff }"}[kind]
            N.code(w, "Log row", f"return $input.all().map((it, i) => {{ const d = it.json; return {{ json: {row}, pairedItem: {{ item: i }} }}; }});", [1440, 0])
            _sheet_tab(w, "Save to log", log_tab, [1680, 0])
            w.link("Read AI answer", "Log row"); w.link("Log row", "Save to log")
        if kind in ("support", "order"):
            _if(w, "Needs a person?", "={{ !!$json.ai.handoff }}", [1440, 160])
            _gmail(w, "Alert the team", "={{ $('Settings').first().json.config.ownerEmail }}", "=Chat needs a person ({{ $json.sessionId || $json.orderId }})",
                   "=Customer said: {{ $json.message }}\n\nAgent replied: {{ $json.ai.reply }}", [1680, 160])
            w.link("Read AI answer", "Needs a person?"); w.link("Needs a person?", "Alert the team", 0)
        if kind == "booking":
            _if(w, "Booking confirmed?", "={{ !!$json.ai.booking }}", [1440, 160])
            N.code(w, "Booking row", "return $input.all().map((it, i) => { const b = it.json.ai.booking; return { json: { Time: new Date().toISOString(), Name: b.name, Email: b.email, Service: b.service, 'Slot ID': b.slotId }, pairedItem: { item: i } }; });", [1680, 160])
            _sheet_tab(w, "Save booking", "Bookings", [1920, 80])
            N.code(w, "Mark slot taken", "return $input.all().map((it, i) => ({ json: { 'Slot ID': it.json['Slot ID'], Status: 'taken' }, pairedItem: { item: i } }));", [1920, 240])
            N.sheet_update(w, "Update slot", "Slots", "Slot ID", [2160, 240])
            _gmail(w, "Email me the booking", "={{ $('Settings').first().json.config.ownerEmail }}", "=New booking: {{ $json.Name }} — {{ $json.Service }}",
                   "={{ $json.Name }} ({{ $json.Email }}) booked {{ $json.Service }}, slot {{ $json['Slot ID'] }}.", [2160, 80])
            w.link("Read AI answer", "Booking confirmed?"); w.link("Booking confirmed?", "Booking row", 0)
            w.link("Booking row", "Save booking"); w.link("Booking row", "Mark slot taken"); w.link("Mark slot taken", "Update slot"); w.link("Save booking", "Email me the booking")
        w.chain("Chat message (webhook)", "Settings", f"Load {tab}", "Build AI request", "AI answers", "Read AI answer", "Reply to chat")
    elif kind == "sdr":
        _note(w, name, "Submit a company and what you know; get an account brief, likely pains, why-now and 3 openers saved to your Accounts sheet. Guesses are marked 'to verify'.", "OpenAI key, Google Sheets, Gmail", tabs)
        N.form(w, "Account form", "Research an account", "Paste what you know: site copy, job posts, news, notes.",
               [("Company", None, {"requiredField": True}), ("Website", None), ("Contact role", None), ("Notes", "textarea", {"requiredField": True})], [0, 0], "sdr-research")
        _settings(w, [240, 0], "  offer: 'What you sell, in one line',\n  idealCustomer: 'Who you sell to',\n  proof: 'Real, shareable proof points',\n")
        N.code(w, "Build AI request", _req("`You are an SDR researcher for ${cfg.businessName}. Offer: ${cfg.offer}. ICP: ${cfg.idealCustomer}. Proof: ${cfg.proof}. Use only the notes. Return JSON {summary, likely_pains[3], why_now, openers[3] (≤40 words, specific, no flattery), questions[3], unknowns}. Mark guesses 'to verify'.`",
                                       "JSON.stringify({ company: d.Company, website: d.Website, role: d['Contact role'], notes: String(d.Notes).slice(0, 20000) })", 0.5), [480, 0])
        N.openai(w, "AI researches", [720, 0])
        N.code(w, "Read AI answer", """return $input.all().map((item, i) => {
  const d = $('Build AI request').all()[i].json; let ai = {};
  try { ai = JSON.parse(item.json.choices[0].message.content); } catch (e) { ai = {}; }
  const j = a => (a || []).map((x, n) => `${n + 1}. ${x}`).join('\\n');
  return { json: { Date: new Date().toISOString().slice(0, 10), Company: d.Company, Website: d.Website || '', 'Contact role': d['Contact role'] || '', Summary: ai.summary || '',
    Pains: j(ai.likely_pains), 'Why now': ai.why_now || '', Openers: j(ai.openers), Questions: j(ai.questions), Unknowns: ai.unknowns || '', Status: 'Researched' }, pairedItem: { item: i } };
});""", [960, 0])
        _sheet_tab(w, "Save account", "Accounts", [1200, 0])
        w.chain("Account form", "Settings", "Build AI request", "AI researches", "Read AI answer", "Save account")
    elif kind == "screen":
        _note(w, name, "Candidates apply through the form; the AI scores job-related evidence against your rubric and suggests interview questions. You make every decision.", "OpenAI key, Google Sheets, Gmail", tabs)
        N.form(w, "Application form", "Apply", "Applications are reviewed by our team with help from an AI summary. A person makes every decision.",
               [("Name", None, {"requiredField": True}), ("Email", "email", {"requiredField": True}), ("Role", None, {"requiredField": True}),
                ("CV / experience (paste)", "textarea", {"requiredField": True}), ("Portfolio or LinkedIn", None)], [0, 0], "apply")
        _settings(w, [240, 0], "  role: 'Product Designer',\n  mustHaves: '3+ years product design; shipped work; Figma',\n  rubric: '5 = all must-haves with strong evidence … 1 = none',\n  hiringManager: 'hiring@yourcompany.com',\n")
        N.code(w, "Build AI request", _req("`Score an application for ${cfg.role} at ${cfg.businessName}. Must-haves: ${cfg.mustHaves}. Rubric: ${cfg.rubric}. Judge only job-related evidence. Never infer age, gender, ethnicity, health or family status. Return JSON {score (1-5), strengths[3], gaps[3], recommendation ('interview'|'maybe'|'no'), interview_questions[3]}.`",
                                       "String(d['CV / experience (paste)']).slice(0, 30000)", 0.2), [480, 0])
        N.openai(w, "AI scores application", [720, 0])
        N.code(w, "Read AI answer", """return $input.all().map((item, i) => {
  const d = $('Build AI request').all()[i].json; let ai = {};
  try { ai = JSON.parse(item.json.choices[0].message.content); } catch (e) { ai = { recommendation: 'maybe' }; }
  const j = a => (a || []).join('\\n');
  return { json: { Date: new Date().toISOString().slice(0, 10), Name: d.Name, Email: d.Email, Role: d.Role, Score: ai.score, Strengths: j(ai.strengths), Gaps: j(ai.gaps),
    Recommendation: ai.recommendation, 'Interview questions': j(ai.interview_questions), Decision: 'Pending', strong: ai.recommendation === 'interview' }, pairedItem: { item: i } };
});""", [960, 0])
        N.code(w, "Sheet columns", "return $input.all().map((it, i) => { const { strong, ...row } = it.json; return { json: row, pairedItem: { item: i } }; });", [1200, -120])
        _sheet_tab(w, "Save candidate", "Candidates", [1440, -120])
        _if(w, "Strong match?", "={{ $json.strong }}", [1200, 120])
        _gmail(w, "Email hiring manager", "={{ $('Settings').first().json.config.hiringManager }}", "=Strong match for {{ $json.Role }}: {{ $json.Name }} ({{ $json.Score }}/5)",
               "=Strengths:\n{{ $json.Strengths }}\n\nGaps:\n{{ $json.Gaps }}\n\nQuestions to ask:\n{{ $json['Interview questions'] }}\n\nThe decision is yours — review the full application first.", [1440, 120])
        w.chain("Application form", "Settings", "Build AI request", "AI scores application", "Read AI answer", "Sheet columns", "Save candidate")
        w.link("Read AI answer", "Strong match?"); w.link("Strong match?", "Email hiring manager", 0)
    names = [n["name"] for n in w.nodes]
    assert len(names) == len(set(names)), (slug, names)
    for a, outs in w.conn.items():
        assert a in names, (slug, a)
        for lst in outs["main"]:
            for c in lst:
                assert c["node"] in names, (slug, c["node"])
    return {"name": w.name, "nodes": w.nodes, "connections": w.conn, "active": False, "settings": {"executionOrder": "v1"}, "pinData": {},
            "meta": {"templateCredsSetupCompleted": False}, "tags": []}


WIDGET = """<!-- Flow Mart chat widget. 1) Paste your n8n Production webhook URL below. 2) Paste this whole block before </body> on your site. -->
<script>window.FM_CHAT = { url: 'PASTE_YOUR_N8N_WEBHOOK_URL', title: '__TITLE__', greeting: '__GREETING__', accent: '#0F3D2E' __ORDER__};</script>
<style>
#fmc-btn{position:fixed;right:20px;bottom:20px;z-index:9999;width:56px;height:56px;border-radius:50%;border:0;background:var(--fmc,#0F3D2E);color:#fff;cursor:pointer;box-shadow:0 12px 30px -8px rgba(0,0,0,.35);font:600 22px system-ui}
#fmc{position:fixed;right:20px;bottom:88px;z-index:9999;width:min(380px,calc(100vw - 40px));height:min(540px,calc(100vh - 120px));display:none;flex-direction:column;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 30px 70px -20px rgba(0,0,0,.4);font:14px/1.45 system-ui,sans-serif;color:#0B1A14}
#fmc.on{display:flex}#fmc header{background:var(--fmc,#0F3D2E);color:#fff;padding:14px 16px;font-weight:600}#fmc header small{display:block;font-weight:400;opacity:.75}
#fmc-log{flex:1;overflow:auto;padding:14px;display:flex;flex-direction:column;gap:8px;background:#F7F7F3}
.fmc-m{max-width:82%;padding:9px 12px;border-radius:14px;white-space:pre-wrap}.fmc-b{align-self:flex-start;background:#fff;border:1px solid #E3E8E3}.fmc-u{align-self:flex-end;background:var(--fmc,#0F3D2E);color:#fff}
#fmc form{display:flex;gap:8px;padding:10px;border-top:1px solid #E3E8E3}#fmc input{flex:1;border:1px solid #D5DDD6;border-radius:10px;padding:10px;font:inherit}
#fmc button[type=submit]{border:0;border-radius:10px;background:var(--fmc,#0F3D2E);color:#fff;padding:0 14px;font:inherit;cursor:pointer}
</style>
<button id="fmc-btn" aria-label="Open chat">✦</button>
<div id="fmc" role="dialog" aria-label="Chat"><header><span id="fmc-t"></span><small>AI assistant · a person can take over</small></header><div id="fmc-log" aria-live="polite"></div>
<form><input id="fmc-in" placeholder="Type your message…" autocomplete="off" required><button type="submit">Send</button></form></div>
<script>
(function(){
  const C = window.FM_CHAT, box = document.getElementById('fmc'), log = document.getElementById('fmc-log'), input = document.getElementById('fmc-in');
  document.documentElement.style.setProperty('--fmc', C.accent); document.getElementById('fmc-t').textContent = C.title;
  const sessionId = (crypto.randomUUID && crypto.randomUUID()) || String(Date.now()); const history = [];
  const add = (t, who) => { const m = document.createElement('div'); m.className = 'fmc-m ' + (who === 'user' ? 'fmc-u' : 'fmc-b'); m.textContent = t; log.appendChild(m); log.scrollTop = log.scrollHeight; };
  document.getElementById('fmc-btn').onclick = () => { box.classList.toggle('on'); if (!log.children.length) add(C.greeting, 'bot'); input.focus(); };
  box.querySelector('form').onsubmit = async e => { e.preventDefault(); const text = input.value.trim(); if (!text) return; input.value = ''; add(text, 'user');
    const extra = C.askOrder ? { orderId: (text.match(/#?(\\d{3,})/) || [])[1] || '', email: (text.match(/[\\w.+-]+@[\\w-]+\\.[\\w.]+/) || [])[0] || '' } : {};
    try { const r = await fetch(C.url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ message: text, sessionId, history, ...extra }) });
      const j = await r.json(); add(j.reply || 'Sorry — please try again.', 'bot'); history.push({ role: 'user', content: text }, { role: 'assistant', content: j.reply || '' });
    } catch (err) { add('Connection problem — please try again in a moment.', 'bot'); } };
})();
</script>
"""


def sheet_template(path, tabs, slug):
    """Workbook the n8n Google Sheets nodes read: one tab per sheet, headers in row 1."""
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
    wb = Workbook(); wb.remove(wb.active)
    for t, h in tabs.items():
        ws = wb.create_sheet(t)
        ws.append(h)
        for r in SAMPLE_ROWS.get((slug, t), []):
            ws.append(r)
        for c in ws[1]:
            c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="0B1A14")
        for i, name in enumerate(h, 1):
            ws.column_dimensions[ws.cell(1, i).column_letter].width = max(12, min(40, len(name) + 10))
        ws.freeze_panes = "A2"
    wb.save(path)


def zip_builder(w_):
    slug, name = w_[0], w_[1]
    x = w_[11]

    def make(path, p, cfg):
        import pdfgen
        tmp = path + ".parts"
        os.makedirs(tmp, exist_ok=True)
        gpdf = os.path.join(tmp, f"{slug}-setup-guide.pdf")
        pdfgen.build_pdf(gpdf, dict(p, cat=cfg.CATEGORIES[p["cat"]], style=cfg.CAT_STYLE[p["cat"]]), guide_md(w_, x))
        sheet = os.path.join(tmp, f"{slug}-sheet-template.xlsx")
        sheet_template(sheet, x["tabs"], slug)
        wf = build_workflow(w_)
        WF_FILES[slug] = wf
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr(f"{slug}/{slug}.json", json.dumps(wf, indent=2, ensure_ascii=False))
            z.write(gpdf, f"{slug}/{os.path.basename(gpdf)}")
            z.write(sheet, f"{slug}/{os.path.basename(sheet)}")
            if x.get("widget"):
                z.writestr(f"{slug}/chat-widget.html", WIDGET.replace("__TITLE__", name.replace(" Agent", "")).replace("__GREETING__", "Hi! How can I help today?")
                           .replace("__ORDER__", ", askOrder: true " if x["wf"] == "order" else ""))
            z.writestr(f"{slug}/README.txt", f"{name} — Flow Mart\n\n1. Read {slug}-setup-guide.pdf\n2. Import {slug}.json into n8n (Workflows → ⋯ → Import from File)\n"
                       "3. Upload the sheet template to Google Drive and open it with Google Sheets — keep the headers in row 1\n"
                       "4. Fill Settings, connect credentials, test, activate\n\nLicence: own business or client work. Don't resell or share the files.\n")
        import shutil
        shutil.rmtree(tmp, ignore_errors=True)
    return make


SAMPLE_ROWS = {
    ("website-support-agent", "FAQ"): [["How long does delivery take?", "Orders ship in 1–2 business days; delivery takes 3–5 days.", "https://example.com/shipping"],
                                        ["Can I change my plan?", "Yes — upgrades apply immediately and are prorated.", "https://example.com/billing"]],
    ("knowledge-base-agent", "Docs"): [["People Handbook › Time off", "Full-time staff get 20 vacation days a year, prorated in the first year. Request in the HR tool two weeks ahead.", "https://example.com/handbook", "People team"]],
    ("order-support-agent", "Orders"): [["4821", "sam@example.com", "Shipped", "DHL", "JD0142", "2026-12-03"]],
    ("booking-agent", "Slots"): [["S-101", "2026-12-10", "10:00", "Consultation (30 min)", "open"], ["S-102", "2026-12-10", "15:30", "Consultation (30 min)", "open"]],
    ("invoice-chaser", "Invoices"): [["INV-1042", "Example Studio", "billing@example.com", 1200, "USD", "2026-11-20", "Sent", "", 0]],
    ("weekly-kpi-digest", "Metrics"): [["2026-W47", 18400, 22, 140, 15.7, 3, 41, "Example data — replace"], ["2026-W48", 19950, 25, 151, 16.6, 2, 38, "Example data — replace"]],
    ("feedback-analyzer", "Feedback"): [["F-1", "2026-12-01", "Survey", "Setup was easy but I couldn't find the export button.", "", "", "", ""]],
}


# ---------- spreadsheets
def x_ads(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Ad Creative Test Tracker", [
        dict(name="Creatives", intro="One row per creative. Metrics and Verdict calculate automatically. Example rows are fictional — delete them.",
             headers=["Creative", "Platform", "Angle", "Hook", "Format", "Spend ($)", "Impressions", "Clicks", "Purchases", "Revenue ($)", "CTR", "CPC ($)", "CPA ($)", "ROAS", "Verdict"],
             rows=[["UGC-01 problem/solution", "Meta", "Time saved", "You're still doing this by hand?", "UGC video", 220, 41000, 610, 9, 1170, None, None, None, None, None],
                   ["STAT-02 checklist", "Meta", "Checklist", "The 5-step setup", "Static", 160, 38000, 300, 2, 260, None, None, None, None, None],
                   ["DEMO-03 screen demo", "TikTok", "Demo", "Watch it run", "Screen rec", 40, 9000, 120, 1, 130, None, None, None, None, None]],
             fill_rows=97, widths=[26, 10, 14, 26, 12, 11, 12, 9, 10, 12, 8, 9, 9, 8, 10], dropdowns={"B": ["Meta", "TikTok", "YouTube", "LinkedIn", "Google", "Other"]},
             formulas={"K": '=IF(G{r}="","",IFERROR(H{r}/G{r},0))', "L": '=IF(H{r}="","",IFERROR(F{r}/H{r},0))', "M": '=IF(F{r}="","",IFERROR(F{r}/I{r},""))',
                       "N": '=IF(F{r}="","",IFERROR(J{r}/F{r},0))',
                       "O": '=IF(F{r}="","",IF(F{r}<Settings!$B$6,"WAIT",IF(AND(I{r}>0,F{r}/MAX(I{r},1)<=Settings!$B$5*0.8),"SCALE",IF(AND(I{r}>0,F{r}/MAX(I{r},1)<=Settings!$B$5),"KEEP","KILL"))))'},
             money_cols=["F", "J", "L", "M"], money_fmt='"$"#,##0.00', pct_cols=["K"], totals={"F": "sum", "J": "sum", "I": "sum"},
             highlight_rules={"O": ("equal", '"SCALE"', "E4F5C8")}),
        dict(name="Angles", intro="Average results per angle (all rows).", headers=["Angle", "Spend ($)", "Purchases", "CPA ($)", "ROAS"],
             rows=[[a, f'=SUMIF(Creatives!C:C,"{a}",Creatives!F:F)', f'=SUMIF(Creatives!C:C,"{a}",Creatives!I:I)', None, None] for a in ["Time saved", "Checklist", "Demo", "Social proof", "Price", "Objection"]],
             formulas={"D": '=IFERROR(B{r}/C{r},"")', "E": '=IFERROR(SUMIF(Creatives!C:C,A{r},Creatives!J:J)/B{r},"")'}, money_cols=["B", "D"], money_fmt='"$"#,##0.00', widths=[18, 12, 11, 11, 9]),
        dict(name="Settings", intro="Your targets. Verdict: SCALE if CPA ≤ 80% of target, KEEP if ≤ target, KILL if above; WAIT until minimum spend.", headers=["Setting", "Value"],
             rows=[["Target CPA ($)", 40], ["Minimum spend before judging ($)", 50]], widths=[34, 10]),
    ])


def x_roi(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Automation ROI Calculator", [
        dict(name="Tasks", intro="List repeated tasks. Hours, cost and payback calculate from Settings. Automate HIGH first. Example rows are fictional.",
             headers=["Task", "Minutes each", "Times per week", "Hours / month", "$ / month", "Setup hours", "Payback (months)", "Priority"],
             rows=[["Example: Copying leads into the CRM", 4, 60, None, None, 4, None, None], ["Example: Sorting the support inbox", 25, 10, None, None, 3, None, None],
                   ["Example: Monthly reporting", 180, 1, None, None, 6, None, None]],
             fill_rows=47, widths=[36, 11, 12, 12, 12, 11, 14, 10],
             formulas={"D": '=IF(A{r}="","",ROUND(B{r}*C{r}*4.33/60,1))', "E": '=IF(A{r}="","",D{r}*Settings!$B$5)',
                       "G": '=IF(A{r}="","",IFERROR(ROUND(F{r}*Settings!$B$5/E{r},1),""))', "H": '=IF(A{r}="","",IF(D{r}>=10,"HIGH",IF(D{r}>=4,"MEDIUM","LOW")))'},
             money_cols=["E"], money_fmt='"$"#,##0', totals={"D": "sum", "E": "sum"}, highlight_rules={"H": ("equal", '"HIGH"', "E4F5C8")}),
        dict(name="Settings", intro="Fully loaded hourly cost of the person doing these tasks.", headers=["Setting", "Value"], rows=[["Hourly cost ($)", 45]], widths=[20, 10]),
    ])


def x_stack(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "AI Tool Stack Audit", [
        dict(name="Tools", intro="One row per subscription. Annual cost and verdict calculate automatically. Example rows are fictional.",
             headers=["Tool", "Category", "Owner", "Monthly cost ($)", "Seats", "Seats used", "Uses / week", "Value (1-5)", "Renewal date", "Annual cost ($)", "Verdict"],
             rows=[["Example AI assistant", "AI chat", "Ops", 30, 5, 5, 40, 5, "2027-01-05", None, None], ["Example video tool", "Video", "Marketing", 49, 3, 1, 1, 2, "2026-12-28", None, None],
                   ["Example notetaker", "Meetings", "Sales", 18, 4, 4, 12, 4, "2027-02-14", None, None]],
             fill_rows=57, widths=[24, 12, 12, 14, 8, 10, 11, 11, 13, 14, 10], date_cols=["I"],
             formulas={"J": '=IF(A{r}="","",D{r}*12)', "K": '=IF(A{r}="","",IF(OR(G{r}=0,H{r}<=2),"CANCEL",IF(F{r}<E{r},"REVIEW",IF(AND(G{r}>=3,H{r}>=4),"KEEP","REVIEW"))))'},
             money_cols=["D", "J"], money_fmt='"$"#,##0', totals={"D": "sum", "J": "sum"}, highlight_rules={"K": ("equal", '"CANCEL"', "FBE3DE")}),
        dict(name="Renewals", intro="Subscriptions renewing in the next 30 days (from the Tools tab).", headers=["Tool", "Renewal date", "Days left", "Flag"],
             rows=[[f"=IF(Tools!A{r}=\"\",\"\",Tools!A{r})", f"=IF(Tools!I{r}=\"\",\"\",Tools!I{r})", None, None] for r in range(5, 65)],
             formulas={"C": '=IF(B{r}="","",B{r}-TODAY())', "D": '=IF(C{r}="","",IF(AND(C{r}>=0,C{r}<=30),"RENEWS SOON",""))'}, date_cols=["B"], widths=[24, 14, 10, 14],
             highlight_rules={"D": ("equal", '"RENEWS SOON"', "FFF1D6")}),
    ])


XL = {"ad-creative-test-tracker": (x_ads, ["Creative", "CPA", "ROAS", "Verdict"], [("UGC-01", "$24.44", "5.3", "SCALE"), ("STAT-02", "$80.00", "1.6", "KILL"), ("DEMO-03", "$40.00", "3.3", "WAIT"),
                                                                                   ("UGC-04", "$31.10", "3.9", "KEEP"), ("STAT-05", "$29.50", "4.1", "SCALE")], ["Creatives", "Angles", "Settings"]),
      "automation-roi-calculator": (x_roi, ["Task", "Hrs / mo", "$ / mo", "Priority"], [("CRM data entry", "17.3", "$779", "HIGH"), ("Inbox sorting", "18.0", "$812", "HIGH"), ("Monthly report", "13.0", "$585", "HIGH"),
                                                                                       ("Invoice follow-up", "5.4", "$244", "MEDIUM"), ("Meeting notes", "2.9", "$130", "LOW")], ["Tasks", "Settings"]),
      "ai-tool-stack-audit": (x_stack, ["Tool", "$ / yr", "Uses / wk", "Verdict"], [("AI assistant", "$360", "40", "KEEP"), ("Video tool", "$588", "1", "CANCEL"), ("Notetaker", "$216", "12", "KEEP"),
                                                                                  ("Design suite", "$660", "6", "REVIEW"), ("Transcriber", "$144", "0", "CANCEL")], ["Tools", "Renewals"])}

# ---------- Word documents
PROMPTS = """
# Team Prompt Library
100 prompts in 5 departments. Replace every [bracket]. Ask for 2–3 options, pick one, edit it. Don't paste confidential data into AI tools your company hasn't approved.

## Sales (20)
1. Summarise this discovery call into: goals, pains, budget signals, decision process, next step. [transcript]
2. Write a follow-up email after a discovery call with [name]: recap their goal, propose [next step], one question.
3. Create an objection-handling table for [product]: 10 objections with honest answers and a question back.
4. Draft 3 openers for [role] at [company] based on this detail: [detail]. Under 40 words each, no flattery.
5. Turn these product features into outcomes for [persona]: [features].
6. Write a mutual action plan for closing [deal] by [date]: steps, owners, dates.
7. Prepare me for a call with [company]: likely priorities for a [role], 5 smart questions, 2 risks.
8. Rewrite this proposal summary so a CFO reads it in 30 seconds: [text].
9. Create a 3-email re-engagement sequence for leads that went quiet after [stage].
10. Compare our offer to [alternative] fairly: where we win, where they win, who each is for.
11. Write a renewal email that recaps value delivered this year: [results].
12. Draft a polite price-increase notice for existing customers: new price [x], date [y], reason [z].
13. Suggest 5 upsell triggers based on this usage data: [data].
14. Turn this win story into a 150-word case summary (anonymised): [notes].
15. Create discovery questions for [industry] buyers about [problem].
16. Write a LinkedIn connection note to [role] that isn't a pitch.
17. Draft a reply to 'send me more info' that moves to a call.
18. Create a pricing FAQ for [product] with 8 honest answers.
19. Summarise this lost deal and list 3 lessons: [notes].
20. Build a weekly pipeline review agenda for a team of [n].

## Marketing (20)
21. Give me 30 content ideas for [audience] across education, proof and opinion.
22. Write 10 hooks under 8 words about [topic].
23. Create a messaging house for [product]: promise, 3 pillars, proof per pillar.
24. Write a landing page hero for [offer]: headline, subhead, CTA, 3 bullets.
25. Draft Meta ad copy: primary text (125 chars), headline (40), description — for [offer] to [audience].
26. Turn this webinar transcript into 5 LinkedIn posts: [transcript].
27. Write a brand voice guide: 5 traits, words we use, words we avoid, 3 examples.
28. Create a launch plan for [product] over 14 days across email, social and partners.
29. Write an SEO brief for '[keyword]' with intent, outline and questions to answer.
30. Draft a newsletter: 1 idea, 1 example, 1 resource, 1 question — topic [topic].
31. Suggest 10 lead magnet ideas for [audience] that a buyer would actually use.
32. Write 5 subject lines for [email] and explain which one you'd test first.
33. Create a customer interview guide to find buying triggers for [product].
34. Turn these reviews into 5 benefit statements (no exaggeration): [reviews].
35. Draft a partnership pitch to [type of partner]: what's in it for them.
36. Create a content calendar table for [month]: date, channel, topic, format, CTA.
37. Rewrite this copy at a grade-7 reading level: [copy].
38. Write alt text for these images: [descriptions].
39. Suggest 5 experiments to improve [metric] on [page].
40. Summarise this month's marketing results in 5 lines for leadership: [numbers].

## Operations (20)
41. Turn these notes into an SOP: purpose, owner, steps, checks, escalation. [notes]
42. Summarise this meeting into decisions, tasks (owner + date) and open questions. [transcript]
43. List the 10 most repeated tasks in a [team] and which could be automated.
44. Create a weekly operating review template: metrics, wins, issues, decisions.
45. Draft a vendor comparison table for [category] with criteria and weights.
46. Write a project brief: goal, scope, out of scope, milestones, risks.
47. Create a RACI for [project] with these people: [names].
48. Draft an incident update for customers about [issue]: what happened, impact, next update.
49. Write a post-mortem template and fill it from these notes: [notes].
50. Create a checklist for onboarding a new tool: access, data, training, owner.
51. Suggest KPIs for [team] with how to measure each in a spreadsheet.
52. Turn this process into a flowchart description (steps and decisions): [process].
53. Write a policy for using AI tools at work: allowed, not allowed, review rules.
54. Create a quarterly planning template with goals, bets and metrics.
55. Draft a status update for [project] in 5 bullets.
56. Plan a migration from [tool A] to [tool B]: steps, risks, rollback.
57. Write a data-retention checklist for [system].
58. Summarise this contract's obligations for our team (not legal advice): [text].
59. Create a daily standup format for a remote team of [n].
60. List questions to ask before automating [process].

## People & Hiring (20)
61. Write a job post for [role]: mission, 5 responsibilities, must-haves, nice-to-haves.
62. Create a job-related scoring rubric (1–5) for [role].
63. Write 8 structured interview questions for [role] with what good answers include.
64. Draft a take-home task for [role] that takes under 2 hours.
65. Write a kind rejection email after interview.
66. Create a 30-60-90 day plan for a new [role].
67. Draft an onboarding checklist for week one.
68. Turn this feedback into specific, kind coaching points: [feedback].
69. Write a performance review template with 5 criteria for [role].
70. Draft a team announcement about [change] — clear, honest, with next steps.
71. Create a 1:1 agenda template.
72. Suggest 10 low-cost recognition ideas for a remote team.
73. Write an internal FAQ about [policy].
74. Draft an exit interview question list.
75. Create a skills matrix template for [team].
76. Write a promotion case outline for [person] based on: [evidence].
77. Summarise this engagement survey into themes and 3 actions: [answers].
78. Draft a remote-work guideline: hours, response times, meetings.
79. Create a training plan for [skill] over 4 weeks.
80. Write a welcome message from the manager to a new hire.

## Finance (20)
81. Explain this P&L in plain English and list 3 risks: [numbers].
82. Build a monthly budget table for [business] with these costs: [list].
83. Calculate break-even units for price [x], variable cost [y], fixed costs [z]; show steps.
84. Draft a polite payment reminder for invoice [no.], [amount], due [date].
85. Compare these two quotes and list pros/cons: [quotes].
86. Create a cash-flow checklist for the first week of the month.
87. Price [service] with cost-plus and value-based methods; show both.
88. Categorise these expenses and total them: [list].
89. Write questions to ask an accountant about [topic].
90. Summarise this month vs last month in 5 lines: [numbers].
91. Draft a discount policy that protects a [x]% margin.
92. Create a SaaS subscription audit table: tool, cost, owner, usage, verdict.
93. Write an invoice terms paragraph for [business].
94. Explain unit economics (CAC, LTV, payback) using our numbers: [numbers].
95. Draft a budget request for [project] with cost, benefit and risk.
96. Create a simple forecast template for the next 6 months.
97. List the assumptions in this forecast and how to test them: [forecast].
98. Draft a message to a client about a late payment plan.
99. Create a procurement approval checklist.
100. Summarise these bank transactions into a weekly report: [data].

## Team favourites
Save your best edited prompts here, with the owner's name.

1. ____________________
2. ____________________
3. ____________________
"""

SOP_DOC = """
# SOP Builder Kit
Everything you need to turn know-how into SOPs people actually follow.

## 1. Pick the process
| Process | How often | Breaks how often | Who does it best | Priority |
|---|---|---|---|---|
| | | | | |
| | | | | |

## 2. The 15-minute interview script
1. What triggers this process? How do you know it's time?
2. Walk me through it from the first click — what tools do you open?
3. Where do people usually get it wrong?
4. What do you check before you say it's done?
5. When do you ask someone else for help? Who?
6. What would you tell a new person on their first try?

## 3. The AI prompt
> Turn this process transcript into an SOP using the template below. Keep the expert's exact wording where it's precise. One action per step. Add checks and common mistakes. Transcript: [paste]

## 4. SOP template
**Title:** [Process name]
**Owner:** [name] · **Review date:** [date]
**Purpose:** [why this exists, one sentence]
**When to use:** [trigger]
**Tools / access needed:** [list]

### Steps
1. [one action]
2. [one action]
3. [one action]

### Checks before done
- [check]
- [check]

### Common mistakes
- [mistake → how to avoid]

### Escalation
If [situation], contact [person] via [channel].

## 5. Test it
Someone who has never done the process follows the SOP while you watch silently. Every question they ask becomes an edit.
"""

ONBOARD_DOC = """
# Client Onboarding OS
A calm, professional first 30 days — for agencies, consultants and service businesses.

## 1. Welcome email (send within 1 hour of signing)
Subject: Welcome aboard, [client name] — here's what happens next

Hi [name],

Thanks for choosing [company]. Here's the plan for the next two weeks:
1. Today: fill in the intake questionnaire (15 minutes) — [link]
2. Within 2 days: we review it and send a kickoff agenda
3. [date]: kickoff call (45 minutes) — [calendar link]

Your main contact is [name] ([email]). We reply within [response time] on business days.

[signature]

## 2. Intake questionnaire
1. In one sentence, what does success look like in 90 days?
2. How will we measure it? Current numbers if you have them.
3. What have you tried before? What worked or didn't?
4. Who is involved in decisions and approvals?
5. What access will we need (tools, accounts, data)?
6. Brand guidelines, examples you like, examples you don't.
7. Hard deadlines or events we should know about.
8. How do you prefer to communicate? How often?

## 3. Kickoff agenda (45 minutes)
| Time | Topic |
|---|---|
| 5 min | Introductions and roles |
| 10 min | Goals and success measures (in their words) |
| 10 min | Scope: in and out |
| 10 min | Timeline, milestones, approvals |
| 5 min | Access and next steps |
| 5 min | Questions |

## 4. 30-day checklist
- [ ] Contract and invoice sent and countersigned
- [ ] Intake questionnaire received
- [ ] Shared folder and channel created
- [ ] Access granted (least privilege)
- [ ] Kickoff held; notes shared within 24h
- [ ] Project plan shared with dates
- [ ] First deliverable reviewed
- [ ] Day-30 check-in booked

## 5. Day-30 check-in questions
1. What's working well so far?
2. What's one thing we should change?
3. Are the success measures still the right ones?
4. Anything coming up that we should plan for?
"""

PROPOSAL_DOC = """
# AI Agency Proposal & Pricing Kit

## 1. Offer menu (productise before you price)
| Offer | What's included | Typical timeline | Price range (set your own) |
|---|---|---|---|
| Automation audit | Process interviews, ROI ranking, roadmap | 1–2 weeks | $ |
| Build sprint | 1–3 automations or 1 agent, testing, handover | 2–4 weeks | $$ |
| Care plan | Monitoring, fixes, monthly improvements | Monthly | $/mo |

## 2. Three-tier pricing builder
| | Starter | Growth | Scale |
|---|---|---|---|
| Automations / agents | 1 | 3 | 5+ |
| Discovery workshop | — | ✓ | ✓ |
| Training session | 1 | 2 | Team |
| Support after launch | 14 days | 30 days | Care plan |
| Price | $ | $ | $ |

Rule of thumb: price on the value of the problem and the risk you take on, not on hours. Never let AI set your price.

## 3. Proposal template
**Prepared for:** [client] · **By:** [you] · **Date:** [date] · **Valid until:** [date + 14 days]

### Your goal
[One paragraph in the client's own words from the discovery call.]

### What we recommend
[Package name] — because [reason tied to their goal].

### Scope
- In scope: [deliverable 1], [deliverable 2], [deliverable 3]
- Out of scope: [list]

### Timeline
| Week | Milestone |
|---|---|
| 1 | Kickoff + access |
| 2 | Build + test |
| 3 | Handover + training |

### Investment
[Price], [payment terms: e.g. 50% to start, 50% on handover].

### Assumptions
- Client provides access to [systems] by [date].
- Changes after approval are quoted separately.
- We don't guarantee specific results; we measure them together.

### Next step
Reply 'approved' with your package and we'll send the agreement and first invoice.

## 4. Follow-up messages
**Day 3:** Hi [name] — any questions on the proposal? Happy to walk through it in 15 minutes.
**Day 7:** Hi [name] — closing the loop. If the timing isn't right, no problem; should I check back in [month]?
"""

DOCS = {"team-prompt-library": ("Team Prompt Library", PROMPTS, ["100 prompts in 5 departments", "Editable Word / Google Docs", "Fill-the-bracket format", "Team favourites page"]),
        "sop-builder-kit": ("SOP Builder Kit", SOP_DOC, ["Interview script", "SOP template", "AI prompt", "Testing method"]),
        "client-onboarding-os": ("Client Onboarding OS", ONBOARD_DOC, ["Welcome email", "Intake questionnaire", "Kickoff agenda", "30-day checklist"]),
        "agency-proposal-kit": ("AI Agency Proposal & Pricing Kit", PROPOSAL_DOC, ["Offer menu", "3-tier pricing builder", "Proposal template", "Follow-up messages"])}

# ---------- assemble PRODUCTS
FILES = {}  # slug -> list of (ext, filename) shown on the product page
PRODUCTS = []
for i, w in enumerate(W, 1):
    slug, name, cat, price, tag, flow, tools, steps, prompt, checks, badge, x = w
    p = dict(id=i, slug=slug, name=name, cat=cat, fmt="pdf", price=price, mrp=price, tagline=tag, flow=flow, tools=tools, steps=steps, prompt=prompt, checks=checks,
             desc=f"{tag} Setup guide, copy-paste prompt, quality checks and troubleshooting.",
             outcomes=[f"{flow[0][1]} — handled the same way every time", f"{flow[1][1]} — with clear rules", f"{flow[-1][1]}"],
             includes=["Step-by-step setup guide", "Copy-paste AI prompt", "Quality checklist", "Troubleshooting + tracking"], content=guide_md(w, x))
    FILES[slug] = [("PDF", f"{slug}-playbook.pdf")]
    if badge:
        p["badge"] = badge
    if x.get("wf"):
        p.update(fmt="zip", fmt_label="n8n workflow + guide + sheet (.zip)", content=zip_builder(w), chips_cover=["n8n workflow"] + (["Chat widget"] if x.get("widget") else ["Sheet template"]) + ["Setup guide"],
                 includes=["Importable n8n workflow (.json)", "Google Sheets template", "Setup guide (PDF)"] + (["Website chat widget"] if x.get("widget") else []) + ["Prompt + test checklist"])
        FILES[slug] = [("JSON", f"{slug}.json"), ("PDF", f"{slug}-setup-guide.pdf"), ("XLSX", f"{slug}-sheet-template.xlsx"), ] + ([("HTML", "chat-widget.html")] if x.get("widget") else [])
    if x.get("wf") in ("sdr", "screen"):
        p["endpoint"] = f"FORM /{slug}"
    if x.get("chat"):
        p["chat"], p["chips"], p["chat_name"] = x["chat"], x["chips"], name.replace(" Agent", "")
    if slug in XL:
        fn, cols, rows, tabs = XL[slug]
        p.update(fmt="xlsx", content=fn, mock_cols=cols, mock_rows=rows, mock_tabs=tabs, chips_cover=["Excel / Sheets", "Live formulas", "PDF guide"],
                 includes=["Ready workbook with live formulas", "Example rows", "PDF guide + prompt"])
        FILES[slug] = [("XLSX", f"{i:02d}-{slug}.xlsx"), ("PDF", f"{i:02d}-{slug}-guide.pdf")]
    if slug in DOCS:
        title, body, inc = DOCS[slug]
        p.update(fmt="docx", includes=inc + ["Setup guide inside"], chips_cover=["Word / Docs", "Editable"],
                 content=(lambda w, x, title, body: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, title, (body + "\n" + guide_md(w, x)).replace("### ", "## ")))(w, x, title, body))
        FILES[slug] = [("DOCX", f"{i:02d}-{slug}.docx")]
    if p["fmt"] == "pdf":
        p["chips_cover"] = ["PDF playbook", "Prompts", "Templates"]
        FILES[slug] = [("PDF", f"{i:02d}-{slug}.pdf")]
    p["toc"] = ["How it runs", "Set it up step by step", "The prompt", "Quality checks"]
    PRODUCTS.append(p)

BUNDLE = dict(name="All-Access", tagline="All 25 AI systems — automations, agents, growth systems and operator kits — plus every future update.", price=249,
              mrp=sum(p["price"] for p in PRODUCTS))


def EXTRA_PRODUCT_FILES(out, cfg):
    """Guides for the spreadsheet products (PDF next to the .xlsx)."""
    import pdfgen
    for p in cfg.PRODUCTS:
        if p["fmt"] == "xlsx":
            w = next(x for x in W if x[0] == p["slug"])
            pdfgen.build_pdf(os.path.join(out, f"{p['id']:02d}-{p['slug']}-guide.pdf"), dict(p, cat=cfg.CATEGORIES[p["cat"]], style=cfg.CAT_STYLE[p["cat"]]), guide_md(w, w[11]))
    # one importable folder with every n8n workflow, for All-Access buyers
    with zipfile.ZipFile(os.path.join(out, "00-all-n8n-workflows.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for slug, wf in WF_FILES.items():
            z.writestr(f"flowmart-n8n/{slug}.json", json.dumps(wf, indent=2, ensure_ascii=False))




# ================================================================ website (hand-built: home + 25 product pages)
SITE = dict(lang="en", hero_covers=["inbound-lead-router", "website-support-agent", "ad-creative-test-tracker"], og_banner="og-image",
            # keys below feed the engine's default page, which SITE_EXTRA replaces
            bar="All-Access", kicker="", h1=("Ready-made AI systems,", "built to run."), lead="", trust=[], how_title="", products_title="", products_sub="", bundle_points=[],
            faq_title="", labels=dict(all="All", view="View", includes="Included", buy="Buy", bundle_link="All-Access", nav_products="Catalogue", nav_how="How it works",
                                      nav_bundle="All-Access", cta1="Browse", save="Save", one_time="One-time payment", buy_bundle="Get All-Access"),
            wa_text="", steps=[], faq=[])
CAT_COLOR = {"auto": "#C9F25C", "agents": "#8FD3FF", "growth": "#FFB86B", "ops": "#C9B8FF"}
CAT_TINT = {"auto": "#EEF8D6", "agents": "#E4F3FC", "growth": "#FFF0DF", "ops": "#EFEAFE"}
CAT_SHORT = {"auto": "Automations", "agents": "Agents", "growth": "Growth", "ops": "Operator kits"}
CAT_DESC = {"auto": "Importable n8n workflows that move leads, emails, invoices, notes and numbers — with a person in the loop.",
            "agents": "Chat and research agents with an n8n backend, a website widget and guardrails you can read.",
            "growth": "Outbound, LinkedIn, SEO, UGC ads and newsletters — playbooks and trackers that compound.",
            "ops": "Prompt library, SOPs, onboarding, ROI and pricing — the operating system behind the work."}
FMT_SHORT = {"zip": "n8n · PDF · Sheet", "pdf": "PDF playbook", "xlsx": "Excel · PDF", "docx": "Word / Docs"}
ARROW = '<svg class="ar" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h11M11 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Geist+Mono:wght@400;500&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">')
MARK = ('<svg class="mk" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="#0F3D2E"/><path d="M17 22h8c8 0 8 20 16 20h6" fill="none" stroke="#C9F25C" stroke-width="5.2" stroke-linecap="round"/>'
        '<circle cx="17" cy="22" r="6" fill="#C9F25C"/><circle cx="47" cy="42" r="6" fill="#C9F25C"/></svg>')
ICONS = {"trigger": '<path d="M13 3 5 14h6l-1 7 8-11h-6z" fill="currentColor"/>',
         "ai": '<path d="M12 3l1.8 4.6L18.5 9l-4.7 1.6L12 15l-1.8-4.4L5.5 9l4.7-1.4z M18 15l.9 2.1 2.1.9-2.1.9-.9 2.1-.9-2.1-2.1-.9 2.1-.9z" fill="currentColor"/>',
         "action": '<path d="M4 12h12M12 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
         "check": '<path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
         "data": '<ellipse cx="12" cy="6" rx="7" ry="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3" fill="none" stroke="currentColor" stroke-width="2"/>'}
NODE_L = {"trigger": "Trigger", "ai": "AI step", "action": "Action", "check": "Review", "data": "Data"}
DEMO = [("inbound-lead-router", [("trigger", "Lead form submitted"), ("ai", "Scores fit + intent"), ("action", "Sheet row + email")],
         ["Trigger · New lead — Dana Ruiz, Northwind (form)", "AI step · Score 5/5 · segment: B2B SaaS · next: book a call", "Action · Row added to Leads · hot-lead email sent to you"]),
        ("website-support-agent", [("trigger", "Visitor message"), ("ai", "Answers from your FAQ"), ("check", "Handoff if unsure")],
         ["Trigger · “Can I change my plan mid-month?”", "AI step · Answered from FAQ › Billing (cited)", "Review · No handoff needed · conversation logged"]),
        ("invoice-chaser", [("trigger", "Weekdays, 9:00"), ("ai", "Writes polite reminder"), ("check", "Draft waits in Gmail")],
         ["Trigger · 2 invoices overdue (INV-1042, INV-1047)", "AI step · Reminders written · tone: friendly", "Review · 2 drafts in Gmail · nothing sent without you"])]


def _hd_covers(out, cfg):
    from PIL import Image
    src = os.path.join(out, "..", "..", "visuals", "covers")
    os.makedirs(os.path.join(out, "assets", "covers-hd"), exist_ok=True)
    for p in cfg.PRODUCTS:
        f = f"{p['id']:02d}-{p['slug']}"
        Image.open(os.path.join(src, f + ".png")).convert("RGB").save(os.path.join(out, "assets", "covers-hd", f + ".webp"), "WEBP", quality=82)
    return lambda p: f"assets/covers-hd/{p['id']:02d}-{p['slug']}.webp"


def _icon(k):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS.get(k, ICONS["action"])}</svg>'


def _header(root=""):
    links = "".join(f'<a href="{root}index.html#catalogue" data-f="{k}">{CAT_SHORT[k]}</a>' for k in CATEGORIES)
    return (f'<header class="hd"><div class="wrap hd-in"><a class="logo" href="{root}index.html" aria-label="Flow Mart — home">{MARK}<span>flowmart</span></a>'
            f'<nav class="hd-nav" aria-label="Main">{links}<a href="{root}index.html#all-access">All-Access</a></nav>'
            f'<a class="btn btn-sm" href="{root}index.html#catalogue">Browse systems</a></div></header>')


def _footer(root=""):
    cats = "".join(f'<li><a href="{root}index.html#catalogue" data-f="{k}">{escape(v)}</a></li>' for k, v in CATEGORIES.items())
    return (f'<footer class="ft"><div class="wrap"><div class="ft-grid"><div><a class="logo logo-inv" href="{root}index.html">{MARK}<span>flowmart</span></a>'
            f'<p class="ft-tag">Ready-made AI systems,<br><em>built to run.</em></p></div>'
            f'<div><h4>Shop</h4><ul>{cats}<li><a href="{root}index.html#all-access">All-Access</a></li></ul></div>'
            f'<div><h4>Help</h4><ul><li><a href="{root}index.html#faq">FAQ</a></li><li><a href="mailto:support@flowmart.co">support@flowmart.co</a></li><li><a href="{root}index.html#licence">Licence</a></li></ul></div>'
            f'<div><h4>Inside every system</h4><ul><li>Workflow or template files</li><li>Setup guide</li><li>Prompts + guardrails</li><li>Test checklist</li></ul></div></div>'
            f'<div class="ft-word" aria-hidden="true">flowmart</div><div class="ft-base"><span>© 2026 Flow Mart</span><span>Instant download · Secure checkout · Free updates</span></div></div></footer>')


def _card(E, cfg, p, img, root=""):
    badge = f'<span class="cd-badge">{escape(p["badge"])}</span>' if p.get("badge") else ""
    return (f'<a class="cd rv" href="{root}products/{p["slug"]}.html" data-cat="{p["cat"]}" style="--c:{CAT_COLOR[p["cat"]]}">'
            f'<figure class="cd-img">{badge}<img src="{root}{img(p)}" alt="{escape(p["name"])}" loading="lazy" width="640" height="360"></figure>'
            f'<div class="cd-b"><p class="meta"><i></i>{escape(cfg.CATEGORIES[p["cat"]])}<span>FM-{p["id"]:02d}</span></p>'
            f'<h3>{escape(p["name"])}</h3><p class="cd-t">{escape(p["tagline"])}</p>'
            f'<p class="cd-f"><b>{E.money(cfg, p["price"])}</b><span class="fmt">{FMT_SHORT[p["fmt"]]}</span>{ARROW}</p></div></a>')


def _json_snippet(wf):
    nodes = [n for n in wf["nodes"] if not n["type"].endswith("stickyNote")][:6]
    lines = ['<span class="p">{</span>', f'  <span class="k">"name"</span>: <span class="s">"{escape(wf["name"])}"</span>,', '  <span class="k">"nodes"</span>: [']
    for n in nodes:
        lines.append(f'    {{ <span class="k">"name"</span>: <span class="s">"{escape(n["name"])}"</span>, <span class="k">"type"</span>: <span class="s">"{escape(n["type"].replace("n8n-nodes-base.", ""))}"</span> }},')
    lines += ['    <span class="c">// … every node named and annotated</span>', '  ],', '  <span class="k">"active"</span>: <span class="b">false</span>', '<span class="p">}</span>']
    return "\n".join(lines)


def _home(E, cfg, img, hd):
    b = cfg.BRAND
    P = cfg.PRODUCTS
    by = {p["slug"]: p for p in P}
    total = sum(p["price"] for p in P)
    n_wf = sum(1 for p in P if p["fmt"] == "zip")
    tabs = f'<button class="on" data-f="all">All <sup>{len(P)}</sup></button>' + "".join(f'<button data-f="{k}">{CAT_SHORT[k]} <sup>{sum(1 for p in P if p["cat"] == k)}</sup></button>' for k in CATEGORIES)
    cards = "".join(_card(E, cfg, p, img) for p in P)
    demo = [{"file": f"{s}.json", "name": by[s]["name"], "price": E.money(cfg, by[s]["price"]), "href": f"products/{s}.html", "img": hd(by[s]),
             "nodes": [{"k": k, "l": NODE_L[k], "t": t} for k, t in nodes], "log": log} for s, nodes, log in DEMO]
    d0 = demo[0]
    dnodes = "".join(f'<div class="dn dn{i} {"hot" if n["k"] == "ai" else ""}"><span class="dn-i">{_icon(n["k"])}</span><small>{n["l"]}</small><b>{escape(n["t"])}</b></div>' for i, n in enumerate(d0["nodes"]))
    dlog = "".join(f'<li style="--i:{i}"><span>{"✓" if i == 2 else "›"}</span>{escape(t)}</li>' for i, t in enumerate(d0["log"]))
    shelves = ""
    for i, (k, v) in enumerate(CATEGORIES.items(), 1):
        ps = [p for p in P if p["cat"] == k]
        shelves += (f'<a class="sh rv" href="#catalogue" data-f="{k}" style="--c:{CAT_COLOR[k]};--t:{CAT_TINT[k]}"><span class="sh-n">0{i}</span>'
                    f'<h3>{escape(v)}</h3><p>{escape(CAT_DESC[k])}</p><ul>{"".join(f"<li>{escape(p["name"])}</li>" for p in ps[:3])}<li class="more">+ {len(ps) - 3} more</li></ul>'
                    f'<span class="sh-go">{len(ps)} systems {ARROW}</span></a>')
    tree = "".join(f'<li class="{"hl" if e == "JSON" else ""}"><span class="ext">{e}</span>{escape(f)}</li>' for e, f in FILES["inbound-lead-router"])
    faq = [("Do I need to code?", "No. Automations and agents are importable n8n workflows: you connect your accounts and fill a Settings node. Playbooks, sheets and docs need nothing but the files. Every step is in the setup guide."),
           ("What is n8n — and what does it cost?", "n8n is a workflow automation tool you can use in the cloud or self-host. Our files import into either. You pay n8n (or your server) and your AI provider directly — we never sit between you and your data."),
           ("What else will I pay for?", "Usually an AI API key (OpenAI by default; usage-based, often a few dollars a month for small volumes) and the tools you already use, like Google Sheets and Gmail. Each product page lists exactly what's needed."),
           ("Do the workflows send emails on their own?", "Only where it's safe — like alerts to you. Anything going to a customer, client or candidate is a draft or a handoff that a person approves."),
           ("Can I use these for my clients?", "Yes — set them up in your own business or for clients you deliver work to. Reselling or sharing the files themselves isn't allowed."),
           ("How do I get the files?", "Checkout is handled by our payment provider. Your download link arrives by email right after payment and stays available."),
           ("What if something doesn't work?", "Email support@flowmart.co with what you tried. If a file doesn't work as described, we fix it or refund you within 14 days of purchase.")]
    faqh = "".join(f'<details class="rv"><summary>{escape(q)}<span aria-hidden="true"></span></summary><p>{escape(a)}</p></details>' for q, a in faq)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "name": "Flow Mart", "url": f"https://{b['domain']}/", "logo": f"https://{b['domain']}/assets/favicon.svg"},
        {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i, "url": f"https://{b['domain']}/products/{p['slug']}.html", "name": p["name"]} for i, p in enumerate(P, 1)]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Flow Mart — Ready-made AI systems: n8n automations, AI agents & playbooks</title>
<meta name="description" content="{escape(b["promise"])}"><link rel="canonical" href="https://{b["domain"]}/">
<meta property="og:title" content="Flow Mart — Ready-made AI systems, built to run"><meta property="og:description" content="{escape(b["promise"])}"><meta property="og:image" content="https://{b["domain"]}/assets/og.png">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#F7F7F3"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml">{FONTS}<link rel="stylesheet" href="assets/fm.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body class="home">
{_header()}
<main>
<section class="hero"><div class="wrap hero-in">
<div class="hero-copy">
<p class="eyebrow"><span>New</span>{len(P)} ready-made AI systems · instant download</p>
<h1><span class="ln"><span>Ready-made</span></span><span class="ln"><span>AI systems,</span></span><span class="ln"><span>built to <em>run.</em></span></span></h1>
<p class="lede">Importable n8n automations, AI agents, growth playbooks and operator kits — each with a setup guide, prompts and a test checklist. Download, connect your accounts, switch it on.</p>
<div class="cta"><a class="btn" href="#catalogue">Browse catalogue {ARROW}</a><a class="btn btn-line" href="#all-access">All-Access · {E.money(cfg, cfg.BUNDLE["price"])}</a></div>
<p class="works"><span class="w-l">Works with</span><span>n8n</span><span>OpenAI</span><span>Google Sheets</span><span>Gmail</span><span>any website</span></p>
</div>
<div class="hero-demo"><div class="demo" id="demo" data-demo='{escape(json.dumps(demo, ensure_ascii=False))}'>
<div class="demo-bar"><i></i><i></i><span class="demo-file">{d0["file"]}</span><span class="demo-live"><b></b>Running</span></div>
<div class="demo-canvas"><div class="wire w1"><i></i></div><div class="wire w2"><i></i></div>{dnodes}</div>
<ul class="demo-log">{dlog}</ul>
<a class="demo-card" href="{d0["href"]}"><img src="{d0["img"]}" alt="" width="1280" height="720"><span><small>Included system</small><b>{escape(d0["name"])}</b></span><em>{d0["price"]}</em></a>
</div></div>
</div></section>

<section class="strip"><div class="wrap strip-in">
<div class="rv"><b>{len(P)}</b><span>ready-made systems</span></div><div class="rv"><b>{n_wf}</b><span>importable n8n workflows</span></div>
<div class="rv"><b>4</b><span>shelves, automations to ops</span></div><div class="rv"><b>{E.money(cfg, cfg.BUNDLE["price"])}</b><span>for everything, once</span></div>
</div></section>

<section class="sec" id="catalogue"><div class="wrap">
<div class="sec-head"><div class="rv"><p class="label">The catalogue</p><h2>Pick a system. <em>Ship it this week.</em></h2></div><div class="tabs rv" role="tablist" aria-label="Filter systems">{tabs}</div></div>
<div class="grid" id="grid">{cards}</div></div></section>

<section class="dark" id="inside"><div class="wrap anat">
<div class="anat-copy"><p class="label rv">What's in a system</p><h2 class="rv">Everything you need to <em>ship it.</em><br>Nothing you don't.</h2>
<ol class="anat-list">
<li class="rv"><span>.json</span><div><h3>The workflow</h3><p>Import into n8n in one step. Every node is named, annotated and wired — with a sticky-note guide on the canvas.</p></div></li>
<li class="rv"><span>.pdf</span><div><h3>The setup guide</h3><p>What you need, every step in order, the prompt explained, tests to run and fixes for the usual errors.</p></div></li>
<li class="rv"><span>.xlsx</span><div><h3>The sheet template</h3><p>Exact tabs and headers the workflow reads and writes — upload to Google Sheets and pick it in n8n.</p></div></li>
<li class="rv"><span>✓</span><div><h3>Guardrails + tests</h3><p>Human checks where they matter, honest prompts, and a test checklist to run before you switch it on.</p></div></li></ol></div>
<div class="anat-art rv"><div class="zip"><div class="zip-h"><i></i><span>inbound-lead-router.zip</span></div><ul class="tree">{tree}</ul>
<pre class="code"><code>{_json_snippet(cfg.WF_FILES["inbound-lead-router"])}</code></pre></div></div>
</div></section>

<section class="sec" id="shelves"><div class="wrap">
<div class="sec-head"><div class="rv"><p class="label">Four shelves</p><h2>Built around <em>real work.</em></h2></div><p class="sec-sub rv">Not a pile of prompts. Each shelf covers one part of the business, end to end.</p></div>
<div class="shelves">{shelves}</div></div></section>

<section class="sec sec-tint" id="how"><div class="wrap">
<div class="sec-head"><div class="rv"><p class="label">How it works</p><h2>Download. Connect. <em>Run.</em></h2></div></div>
<ol class="how">
<li class="rv"><span>01</span><h3>Download</h3><p>Pay once with secure checkout. Your files arrive by email instantly and stay yours.</p></li>
<li class="rv"><span>02</span><h3>Connect</h3><p>Import the workflow, paste your keys, pick your sheet. The guide walks through every node.</p></li>
<li class="rv"><span>03</span><h3>Run</h3><p>Test with real examples, keep a person where it matters, and switch it on.</p></li></ol></div></section>

<section class="sec" id="all-access"><div class="wrap">
<div class="sec-head"><div class="rv"><p class="label">Pricing</p><h2>Buy one system. <em>Or all of them.</em></h2></div></div>
<div class="plans">
<div class="plan rv"><p class="plan-n">Single system</p><p class="plan-p"><small>from</small>{E.money(cfg, min(p["price"] for p in P))}</p><p class="plan-d">One system and every file in it. One-time payment.</p>
<ul class="ticks"><li>The workflow, playbook or template</li><li>Setup guide, prompts and tests</li><li>Free updates to that system</li></ul><a class="btn btn-line btn-block" href="#catalogue">Browse systems {ARROW}</a></div>
<div class="plan plan-x rv"><p class="plan-n">All-Access <span>Best value</span></p><p class="plan-p">{E.money(cfg, cfg.BUNDLE["price"])}<small>one-time</small></p><p class="plan-d">All {len(P)} systems — {E.money(cfg, total)} if bought separately.</p>
<ul class="ticks"><li>All {n_wf} n8n workflows + chat widgets</li><li>Every playbook, workbook and Word template</li><li>One folder with every workflow, ready to import</li><li>Free updates to every system</li></ul>
<a class="btn btn-lime btn-block" href="{CHECKOUT_ALL or '#buy-all-access'}">Get All-Access — {E.money(cfg, cfg.BUNDLE["price"])} {ARROW}</a><p class="plan-s">Secure checkout · instant download</p></div>
</div></div></section>

<section class="sec sec-tight" id="licence"><div class="wrap"><ul class="pm">
<li class="rv"><h3>Runs in your accounts</h3><p>Workflows run in your own n8n with your own keys. Your data never passes through us.</p></li>
<li class="rv"><h3>A person in the loop</h3><p>Drafts and handoffs — not auto-sends — wherever a customer, client or candidate is involved.</p></li>
<li class="rv"><h3>No hype</h3><p>No income claims, no 'replace your team'. Each guide shows you how to measure your own results.</p></li>
<li class="rv"><h3>Use it for clients</h3><p>Licensed for your business and client work. Just don't resell or share the files.</p></li></ul></div></section>

<section class="sec" id="faq"><div class="wrap faq-in">
<div class="faq-side rv"><p class="label">FAQ</p><h2>Good <em>questions.</em></h2><p class="sec-sub">Something else? <a class="tlink" href="mailto:support@flowmart.co">support@flowmart.co</a> — a person replies within one business day.</p></div>
<div class="faq">{faqh}</div></div></section>
</main>
{_footer()}
<script src="assets/fm.js" defer></script></body></html>'''


def _pdp(E, cfg, p, img, hd):
    b = cfg.BRAND
    price = E.money(cfg, p["price"])
    site = f"https://{b['domain']}"
    c = CAT_COLOR[p["cat"]]
    title = f"{p['name']} — {cfg.CATEGORIES[p['cat']]} | Flow Mart"
    fmt = {"zip": "n8n workflow + guide + sheet", "pdf": "PDF playbook", "xlsx": "Excel / Google Sheets + PDF guide", "docx": "Word / Google Docs"}[p["fmt"]]
    level = "No-code (n8n)" if p["fmt"] == "zip" else "No-code"
    meta = f"{p['tagline']} {fmt}, setup guide, prompts and test checklist. {price}, instant download."
    w_ = next(x for x in W if x[0] == p["slug"])
    faq = [("What exactly do I get?", "The files listed under 'In the download' — " + ", ".join(f for _, f in FILES[p["slug"]]) + "."),
           ("What do I need?", "; ".join(p["tools"]) + "."),
           ("Do I need to code?", "No. Every step is explained in the setup guide." + (" You import the workflow and fill in a Settings node." if p["fmt"] == "zip" else "")),
           ("What if it doesn't work for me?", "Email support@flowmart.co. If a file doesn't work as described, we fix it or refund you within 14 days.")]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Product", "name": p["name"], "description": meta, "image": f"{site}/{hd(p)}", "sku": f"FM-{p['id']:02d}", "brand": {"@type": "Brand", "name": "Flow Mart"},
         "offers": {"@type": "Offer", "price": p["price"], "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": f"{site}/products/{p['slug']}.html"}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": site + "/"},
                                                         {"@type": "ListItem", "position": 2, "name": cfg.CATEGORIES[p["cat"]], "item": site + "/#catalogue"},
                                                         {"@type": "ListItem", "position": 3, "name": p["name"]}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    flow = "".join(f'<li class="{"hot" if k == "ai" else ""}"><span class="fi">{_icon(k)}</span><small>{NODE_L.get(k, k)}</small><b>{escape(t)}</b></li>' for k, t in p["flow"])
    files = "".join(f'<li><span class="ext">{e}</span>{escape(f)}</li>' for e, f in FILES[p["slug"]])
    open_steps = "".join(f'<li class="rv"><span>{i:02d}</span><p>{escape(s)}</p></li>' for i, s in enumerate(p["steps"][:3], 1))
    locked = "".join(f'<li class="lk" aria-hidden="true"><span>{i:02d}</span><p>{escape(s)}</p></li>' for i, s in enumerate(p["steps"][3:], 4))
    rel = [x for x in cfg.PRODUCTS if x["cat"] == p["cat"] and x["slug"] != p["slug"]][:3]
    relh = "".join(_card(E, cfg, x, img, "../") for x in rel)
    faqh = "".join(f'<details class="rv"><summary>{escape(q)}<span aria-hidden="true"></span></summary><p>{escape(a)}</p></details>' for q, a in faq)
    buy = buy_link(p["slug"])
    wf_note = ""
    if p["fmt"] == "zip":
        wf = cfg.WF_FILES[p["slug"]]
        n = sum(1 for x in wf["nodes"] if not x["type"].endswith("stickyNote"))
        wf_note = f'<p class="pd-note">{n} nodes · imports into n8n cloud or self-hosted · sticky-note guide on the canvas</p>'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(meta)}"><link rel="canonical" href="{site}/products/{p['slug']}.html">
<meta property="og:type" content="product"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(meta)}"><meta property="og:image" content="{site}/{hd(p)}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#F7F7F3"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
{FONTS}<link rel="stylesheet" href="../assets/fm.css"><script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body class="pdp" style="--c:{c};--t:{CAT_TINT[p["cat"]]}">
{_header("../")}
<main><div class="wrap">
<nav class="crumb" aria-label="Breadcrumb"><a href="../index.html">Home</a><span>/</span><a href="../index.html#catalogue" data-f="{p["cat"]}">{escape(cfg.CATEGORIES[p["cat"]])}</a><span>/</span><b>{escape(p["name"])}</b></nav>
<section class="pd">
<div class="pd-media"><figure class="pd-cover"><img src="../{hd(p)}" alt="{escape(p["name"])} — cover" width="1280" height="720"></figure>
<div class="pd-files"><p class="label">In the download</p><ul class="tree">{files}</ul>{wf_note}</div></div>
<aside class="pd-buy" id="buy"><p class="meta"><i></i>{escape(cfg.CATEGORIES[p["cat"]])}<span>FM-{p["id"]:02d}</span>{f'<em>{escape(p["badge"])}</em>' if p.get("badge") else ""}</p>
<h1>{escape(p["name"])}</h1><p class="pd-tag">{escape(p["tagline"])}</p>
<p class="pd-price">{price}<span>one-time · instant download</span></p>
<a class="btn btn-lg btn-block" id="buy-btn" href="{buy}">Buy now — {price} {ARROW}</a>
<a class="pd-up" href="../index.html#all-access"><span>Or get all {len(cfg.PRODUCTS)} systems with All-Access</span><b>{E.money(cfg, cfg.BUNDLE["price"])} {ARROW}</b></a>
<dl class="pd-facts"><div><dt>Format</dt><dd>{escape(fmt)}</dd></div><div><dt>Level</dt><dd>{level}</dd></div><div><dt>Licence</dt><dd>Your business + client work</dd></div><div><dt>Updates</dt><dd>Free</dd></div></dl>
<ul class="pd-trust"><li>Secure checkout</li><li>Instant download</li><li>Human support</li></ul></aside>
</section>

<section class="pd-sec"><div class="rv"><p class="label">How it runs</p><h2>The flow, <em>at a glance.</em></h2></div><ol class="flow">{flow}</ol></section>

<section class="pd-sec pd-two"><div class="rv"><p class="label">What you get</p><h2>Outcomes</h2><ul class="ticks">{"".join(f"<li>{escape(o)}</li>" for o in p["outcomes"])}</ul></div>
<div class="rv"><p class="label">Included</p><h2>In the box</h2><ul class="ticks">{"".join(f"<li>{escape(o)}</li>" for o in p["includes"])}</ul></div></section>

<section class="pd-sec"><div class="rv"><p class="label">Setup preview</p><h2>The first steps, <em>in full.</em></h2></div>
<ol class="steps">{open_steps}{locked}</ol>
<div class="lockbar rv"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="2.2" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M8.2 10.5V8a3.8 3.8 0 0 1 7.6 0v2.5" fill="none" stroke="currentColor" stroke-width="1.7"/></svg>
<p><b>{len(p["steps"]) - 3} more steps, the full prompt and the test checklist</b> come with the download.</p><a class="tlink" href="#buy">Get it — {price}</a></div></section>

<section class="pd-sec pd-two"><div class="rv"><p class="label">Prompt preview</p><h2>The AI prompt</h2><div class="prompt"><code>{escape(p["prompt"][:170])}…</code></div><p class="small">Full prompt with every [bracket] explained — in the guide.</p></div>
<div class="rv"><p class="label">Requirements</p><h2>What you need</h2><ul class="ticks">{"".join(f"<li>{escape(t)}</li>" for t in p["tools"])}</ul></div></section>

<section class="pd-sec"><div class="rv"><p class="label">Guardrails</p><h2>Built-in checks</h2></div><ol class="checks">{"".join(f'<li class="rv"><span>0{i}</span>{escape(x)}</li>' for i, x in enumerate(p["checks"], 1))}</ol></section>

<section class="pd-sec faq-in"><div class="faq-side rv"><p class="label">FAQ</p><h2>Good to <em>know.</em></h2></div><div class="faq">{faqh}</div></section>

<section class="pd-sec"><div class="rv"><p class="label">Same shelf</p><h2>More {escape(cfg.CATEGORIES[p["cat"]])}</h2></div><div class="grid">{relh}</div></section>
</div>
<section class="dark endcta"><div class="wrap"><p class="label">FM-{p["id"]:02d}</p><h2>{escape(p["name"])}</h2><p>{escape(p["tagline"])}</p>
<div class="end-b"><a class="btn btn-lime btn-lg" href="{buy}">Buy now — {price} {ARROW}</a><a class="tlink tlink-inv" href="../index.html#all-access">or All-Access · {E.money(cfg, cfg.BUNDLE["price"])}</a></div></div></section>
</main>
{_footer("../")}
<div class="sticky"><span><b>{escape(p["name"])}</b>{price}</span><a class="btn btn-lime" href="{buy}">Buy now</a></div>
<script src="../assets/fm.js" defer></script></body></html>'''


def SITE_EXTRA(E, cfg, out, img):
    b = cfg.BRAND
    hd = _hd_covers(out, cfg)
    os.makedirs(os.path.join(out, "products"), exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(_home(E, cfg, img, hd))
    site = f"https://{b['domain']}"
    urls = [site + "/"]
    for p in cfg.PRODUCTS:
        open(os.path.join(out, "products", f"{p['slug']}.html"), "w", encoding="utf-8").write(_pdp(E, cfg, p, img, hd))
        urls.append(f"{site}/products/{p['slug']}.html")
    open(os.path.join(out, "assets", "fm.css"), "w").write(FM_CSS)
    open(os.path.join(out, "assets", "fm.js"), "w").write(FM_JS)
    for f in ("style.css", "app.js"):
        try:
            os.remove(os.path.join(out, "assets", f))
        except OSError:
            pass
    open(os.path.join(out, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                                     + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(out, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {site}/sitemap.xml\n")


FM_CSS = r"""
:root{--bg:#F7F7F3;--bg2:#EEF1EA;--card:#FFFFFF;--ink:#0B1A14;--ink2:#26352E;--mut:#5D6B63;--line:#DCE3DC;--emer:#0F3D2E;--lime:#C9F25C;
--dk:#0B1A14;--dk2:#0F231B;--dkl:#24402F;--dkt:#F2F5EF;--dkm:#9DB0A5;
--f:'Geist','Inter',system-ui,sans-serif;--s:'Instrument Serif',Georgia,serif;--m:'Geist Mono',ui-monospace,monospace;--e:cubic-bezier(.2,.7,.15,1)}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}html,body{overflow-x:clip}
body{background:var(--bg);color:var(--ink);font-family:var(--f);font-size:16.5px;line-height:1.55;-webkit-font-smoothing:antialiased;font-feature-settings:"ss01"}
a{color:inherit;text-decoration:none}img{display:block;max-width:100%;height:auto}button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}
h1,h2,h3{font-weight:600;letter-spacing:-.04em;line-height:1.04}h2{font-size:clamp(34px,4.4vw,58px)}
em{font-family:var(--s);font-style:italic;font-weight:400;letter-spacing:-.01em}
h2 em,h1 em{color:var(--emer)}.dark h2 em{color:var(--lime)}
.wrap{max-width:1240px;margin:0 auto;padding:0 24px}
.label{font-family:var(--m);font-size:12.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--mut);margin-bottom:14px}
.small{font-size:14px;color:var(--mut)}
.ar{width:17px;height:17px;flex:none;transition:transform .35s var(--e)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:9px;background:var(--ink);color:#fff;border-radius:12px;padding:14px 22px;font-weight:500;font-size:15.5px;letter-spacing:-.01em;transition:background .25s,transform .25s var(--e),box-shadow .25s}
.btn:hover{background:var(--emer);transform:translateY(-1px)}.btn:hover .ar{transform:translateX(3px)}
.btn-sm{padding:9px 15px;font-size:14.5px;border-radius:10px}.btn-lg{padding:17px 26px;font-size:16.5px}.btn-block{width:100%}
.btn-line{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--line)}.btn-line:hover{background:var(--card);box-shadow:inset 0 0 0 1.5px var(--ink)}
.btn-lime{background:var(--lime);color:var(--ink)}.btn-lime:hover{background:#B8E842;box-shadow:0 10px 30px -10px rgba(201,242,92,.7)}
.tlink{font-weight:500;border-bottom:1.5px solid currentColor;padding-bottom:1px;transition:color .2s}.tlink:hover{color:var(--emer)}.tlink-inv{color:var(--dkt)}.tlink-inv:hover{color:var(--lime)}
.logo{display:inline-flex;align-items:center;gap:9px;font-weight:600;font-size:22px;letter-spacing:-.05em}.logo .mk{width:28px;height:28px}
/* header */
.hd{position:sticky;top:0;z-index:40;background:rgba(247,247,243,.82);backdrop-filter:saturate(1.6) blur(14px);-webkit-backdrop-filter:saturate(1.6) blur(14px);border-bottom:1px solid transparent;transition:border-color .3s}
.hd.on{border-color:var(--line)}.hd-in{height:68px;display:flex;align-items:center;gap:30px}
.hd-nav{display:flex;gap:24px;margin-left:auto;font-size:14.5px;color:var(--ink2)}.hd-nav a{transition:color .2s}.hd-nav a:hover{color:var(--emer)}
/* hero */
.hero{padding:70px 0 90px}.hero-in{display:grid;grid-template-columns:1fr 1.02fr;gap:56px;align-items:center}
.eyebrow{display:inline-flex;align-items:center;gap:10px;font-size:14px;color:var(--ink2);border:1px solid var(--line);background:var(--card);border-radius:999px;padding:5px 14px 5px 5px}
.eyebrow span{background:var(--lime);color:var(--ink);border-radius:999px;padding:3px 10px;font-size:12.5px;font-weight:600}
.hero h1{font-size:clamp(46px,5.6vw,82px);line-height:1;letter-spacing:-.055em;margin:26px 0 24px}
.hero h1 em{color:var(--emer);font-size:1.08em}
.ln{display:block;overflow:hidden;padding-bottom:.08em}.ln>span{display:inline-block;transform:translateY(105%);animation:rise 1s var(--e) forwards}.ln:nth-child(2)>span{animation-delay:.1s}.ln:nth-child(3)>span{animation-delay:.2s}
@keyframes rise{to{transform:none}}
.lede{font-size:19px;line-height:1.55;color:var(--ink2);max-width:540px}
.cta{display:flex;gap:12px;flex-wrap:wrap;margin:32px 0 30px}
.works{display:flex;flex-wrap:wrap;align-items:center;gap:8px 18px;font-family:var(--m);font-size:13px;color:var(--mut)}.works .w-l{color:var(--ink2)}
.works span:not(.w-l)::before{content:"";display:inline-block;width:5px;height:5px;border-radius:50%;background:var(--line);margin-right:8px;vertical-align:middle}
.hero-copy>*:not(h1){opacity:0;animation:fade .9s var(--e) forwards}.hero-copy .eyebrow{animation-delay:.05s}.hero-copy .lede{animation-delay:.3s}.hero-copy .cta{animation-delay:.45s}.hero-copy .works{animation-delay:.6s}
@keyframes fade{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
/* hero demo */
.hero-demo{position:relative;opacity:0;animation:fade 1.1s .35s var(--e) forwards;padding-bottom:70px}
.demo{position:relative;background:var(--dk);border-radius:22px;color:var(--dkt);box-shadow:0 1px 0 rgba(255,255,255,.04) inset,0 50px 90px -40px rgba(11,26,20,.65);overflow:visible}
.demo-bar{display:flex;align-items:center;gap:8px;padding:14px 18px;border-bottom:1px solid var(--dkl);font-family:var(--m);font-size:12.5px;color:var(--dkm)}
.demo-bar i{width:9px;height:9px;border-radius:50%;background:#2D4A3B}.demo-file{margin-left:8px;color:var(--dkt);transition:opacity .4s}
.demo-live{margin-left:auto;display:inline-flex;align-items:center;gap:8px}.demo-live b{width:8px;height:8px;border-radius:50%;background:var(--lime);box-shadow:0 0 0 0 rgba(201,242,92,.6);animation:ping 2s infinite}
@keyframes ping{70%{box-shadow:0 0 0 9px rgba(201,242,92,0)}100%{box-shadow:0 0 0 0 rgba(201,242,92,0)}}
.demo-canvas{position:relative;height:250px;background-image:radial-gradient(rgba(255,255,255,.07) 1.2px,transparent 1.4px);background-size:24px 24px;border-bottom:1px solid var(--dkl)}
.dn{position:absolute;top:44px;width:30%;display:flex;flex-direction:column;align-items:center;text-align:center;gap:4px;transition:opacity .4s}
.dn0{left:2%}.dn1{left:35%}.dn2{left:68%}
.dn-i{width:78px;height:78px;border-radius:20px;background:#F3F6F0;color:var(--ink);display:grid;place-items:center;margin-bottom:12px;box-shadow:0 16px 30px -16px rgba(0,0,0,.8);transition:transform .5s var(--e)}
.dn-i svg{width:30px;height:30px}.dn.hot .dn-i{background:#17352A;color:var(--lime);box-shadow:0 0 0 6px rgba(201,242,92,.12),0 0 0 1.5px var(--lime) inset,0 16px 30px -16px rgba(0,0,0,.8)}
.dn small{font-family:var(--m);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--dkm)}.dn.hot small{color:var(--lime)}
.dn b{font-weight:500;font-size:14px;line-height:1.3;max-width:150px}
.dn.pulse .dn-i{transform:scale(1.07)}
.wire{position:absolute;top:83px;height:2px;background:#33503F}.w1{left:calc(17% + 42px);width:calc(33% - 84px)}.w2{left:calc(50% + 42px);width:calc(33% - 84px)}
.wire i{position:absolute;top:-3px;left:0;width:8px;height:8px;border-radius:50%;background:var(--lime);box-shadow:0 0 12px var(--lime);animation:travel 2.4s var(--e) infinite}
.w2 i{animation-delay:1.2s}@keyframes travel{0%{left:0;opacity:0}15%{opacity:1}85%{opacity:1}100%{left:calc(100% - 8px);opacity:0}}
.demo-log{list-style:none;padding:16px 20px 58px;font-family:var(--m);font-size:12.5px;line-height:1.5;color:var(--dkm);display:grid;gap:7px;min-height:112px}
.demo-log li{display:flex;gap:10px;opacity:0;transform:translateY(6px);animation:logIn .6s var(--e) forwards;animation-delay:calc(.9s + var(--i) * .7s)}
.demo-log li span{color:var(--lime);width:10px}.demo-log li:last-child{color:var(--dkt)}
@keyframes logIn{to{opacity:1;transform:none}}
.demo-card{position:absolute;left:-34px;bottom:-62px;display:flex;align-items:center;gap:14px;background:var(--card);color:var(--ink);border-radius:16px;padding:10px 18px 10px 10px;box-shadow:0 30px 50px -26px rgba(11,26,20,.45);border:1px solid var(--line);transition:transform .4s var(--e),opacity .4s}
.demo-card:hover{transform:translateY(-3px)}.demo-card img{width:120px;border-radius:9px}
.demo-card span{display:flex;flex-direction:column;line-height:1.25}.demo-card small{font-family:var(--m);font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}.demo-card b{font-weight:600;font-size:15px;letter-spacing:-.02em}
.demo-card em{font-family:var(--f);font-style:normal;font-weight:600;background:var(--lime);border-radius:8px;padding:4px 9px;font-size:14px;margin-left:6px}
.demo.swap .demo-file,.demo.swap .dn,.demo.swap .demo-card{opacity:0}
/* strip */
.strip{border-block:1px solid var(--line);background:var(--card)}.strip-in{display:grid;grid-template-columns:repeat(4,1fr)}
.strip-in div{padding:26px 22px;display:flex;flex-direction:column;gap:2px}.strip-in div+div{border-left:1px solid var(--line)}
.strip b{font-size:34px;font-weight:600;letter-spacing:-.05em;line-height:1.1}.strip span{font-size:14px;color:var(--mut)}
/* sections */
.sec{padding:110px 0}.sec-tight{padding:30px 0 90px}.sec-tint{background:var(--bg2)}
.sec-head{display:flex;justify-content:space-between;align-items:flex-end;gap:28px;flex-wrap:wrap;margin-bottom:44px}.sec-sub{color:var(--mut);max-width:420px;font-size:16.5px}
.rv{opacity:0;transform:translateY(20px);transition:opacity .8s var(--e),transform .8s var(--e)}.rv.in{opacity:1;transform:none}
/* tabs + grid */
.tabs{display:flex;gap:4px;flex-wrap:wrap;background:var(--bg2);border:1px solid var(--line);border-radius:14px;padding:4px}
.tabs button{border-radius:10px;padding:9px 15px;font-size:14.5px;font-weight:500;color:var(--ink2);transition:background .25s,color .25s}.tabs sup{font-family:var(--m);font-size:10.5px;color:var(--mut);margin-left:3px}
.tabs button:hover{background:rgba(255,255,255,.7)}.tabs button.on{background:var(--ink);color:#fff}.tabs button.on sup{color:var(--lime)}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.cd{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;transition:transform .45s var(--e),box-shadow .45s var(--e),border-color .3s}
.cd.hide{display:none}.cd:hover{transform:translateY(-5px);box-shadow:0 30px 50px -32px rgba(11,26,20,.45);border-color:#C9D3CA}
.cd-img{position:relative;overflow:hidden;background:var(--dk);aspect-ratio:16/9}.cd-img img{width:100%;height:100%;object-fit:cover;transition:transform .8s var(--e)}.cd:hover .cd-img img{transform:scale(1.03)}
.cd-badge{position:absolute;left:12px;top:12px;z-index:1;background:var(--lime);color:var(--ink);font-size:12px;font-weight:600;border-radius:8px;padding:4px 9px}
.cd-b{padding:18px 20px 18px;display:flex;flex-direction:column;flex:1}
.meta{display:flex;align-items:center;gap:8px;font-family:var(--m);font-size:11.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}.meta i{width:8px;height:8px;border-radius:50%;background:var(--c);box-shadow:0 0 0 1px rgba(11,26,20,.15)}
.meta span{margin-left:auto}.meta em{font-family:var(--f);font-style:normal;background:var(--lime);color:var(--ink);border-radius:7px;padding:3px 8px;letter-spacing:0;text-transform:none;font-size:12px;font-weight:600}
.cd h3{font-size:21px;margin:10px 0 6px;letter-spacing:-.035em}.cd-t{color:var(--mut);font-size:14.5px;line-height:1.5;flex:1}
.cd-f{display:flex;align-items:center;gap:10px;margin-top:16px;padding-top:14px;border-top:1px solid var(--line)}.cd-f b{font-size:19px;font-weight:600;letter-spacing:-.03em}
.cd-f .fmt{font-family:var(--m);font-size:11.5px;color:var(--mut);background:var(--bg2);border-radius:7px;padding:4px 8px}.cd-f .ar{margin-left:auto;color:var(--mut)}.cd:hover .cd-f .ar{transform:translateX(4px);color:var(--ink)}
/* dark + anatomy */
.dark{background:var(--dk);color:var(--dkt);padding:110px 0;position:relative;overflow:hidden}.dark .label{color:var(--dkm)}
.anat{display:grid;grid-template-columns:1fr 1fr;gap:64px;align-items:center}
.anat-list{list-style:none;margin-top:40px;border-top:1px solid var(--dkl)}.anat-list li{display:grid;grid-template-columns:64px 1fr;gap:16px;padding:20px 0;border-bottom:1px solid var(--dkl)}
.anat-list span{font-family:var(--m);font-size:13px;color:var(--lime);padding-top:4px}.anat-list h3{font-size:20px;letter-spacing:-.03em}.anat-list p{color:var(--dkm);font-size:15px;margin-top:4px}
.zip{background:var(--dk2);border:1px solid var(--dkl);border-radius:20px;overflow:hidden;box-shadow:0 50px 80px -40px rgba(0,0,0,.8)}
.zip-h{display:flex;align-items:center;gap:10px;padding:14px 18px;border-bottom:1px solid var(--dkl);font-family:var(--m);font-size:13px}.zip-h i{width:12px;height:12px;border-radius:3px;background:var(--lime)}
.tree{list-style:none;font-family:var(--m);font-size:13.5px;padding:10px 0}.tree li{display:flex;align-items:center;gap:12px;padding:8px 18px}
.tree .ext{font-size:10.5px;letter-spacing:.06em;border:1px solid var(--dkl);border-radius:6px;padding:3px 7px;color:var(--dkm);min-width:48px;text-align:center}
.tree li.hl .ext{background:var(--lime);border-color:var(--lime);color:var(--ink)}
.code{margin:0;padding:18px 20px 22px;border-top:1px solid var(--dkl);font-family:var(--m);font-size:12.5px;line-height:1.75;color:var(--dkm);overflow:auto;white-space:pre}
.code .k{color:#8FD3FF}.code .s{color:var(--lime)}.code .b{color:#FFB86B}.code .c{color:#5F7A6C}.code .p{color:var(--dkt)}
/* shelves */
.shelves{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.sh{position:relative;display:flex;flex-direction:column;background:var(--t);border-radius:22px;padding:30px 30px 26px;min-height:300px;overflow:hidden;transition:transform .45s var(--e)}
.sh::after{content:"";position:absolute;right:-60px;top:-60px;width:200px;height:200px;border-radius:50%;background:var(--c);opacity:.55;transition:transform .7s var(--e)}
.sh:hover{transform:translateY(-4px)}.sh:hover::after{transform:scale(1.25)}
.sh-n{font-family:var(--m);font-size:13px;color:var(--mut);position:relative;z-index:1}.sh h3{font-size:34px;margin:16px 0 10px;position:relative;z-index:1}.sh p{color:var(--ink2);max-width:430px}
.sh ul{list-style:none;margin:20px 0 22px;display:flex;flex-wrap:wrap;gap:8px}.sh li{background:rgba(255,255,255,.7);border-radius:8px;padding:5px 10px;font-size:13.5px}.sh li.more{background:transparent;color:var(--mut)}
.sh-go{margin-top:auto;display:inline-flex;align-items:center;gap:8px;font-weight:500}.sh:hover .sh-go .ar{transform:translateX(4px)}
/* how */
.how{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.how li{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:28px}
.how span{font-family:var(--m);font-size:13px;color:var(--emer);background:#E2EFD0;border-radius:8px;padding:4px 9px}.how h3{font-size:26px;margin:20px 0 8px}.how p{color:var(--mut)}
/* plans */
.plans{display:grid;grid-template-columns:1fr 1.15fr;gap:18px;align-items:stretch;max-width:980px}
.plan{background:var(--card);border:1px solid var(--line);border-radius:24px;padding:34px;display:flex;flex-direction:column}
.plan-n{font-weight:600;font-size:18px;display:flex;align-items:center;gap:10px}.plan-n span{font-size:12px;font-weight:600;background:var(--lime);color:var(--ink);border-radius:7px;padding:3px 8px}
.plan-p{font-size:64px;font-weight:600;letter-spacing:-.06em;line-height:1;margin:22px 0 10px;display:flex;align-items:baseline;gap:10px}.plan-p small{font-size:15px;letter-spacing:0;font-weight:400;color:var(--mut)}
.plan-d{color:var(--mut);margin-bottom:24px}.plan .ticks{margin-bottom:28px;flex:1}
.plan-x{background:var(--dk);color:var(--dkt);border-color:var(--dk);box-shadow:0 50px 80px -40px rgba(11,26,20,.6)}.plan-x .plan-d,.plan-x .plan-p small{color:var(--dkm)}.plan-x .ticks li::before{border-color:var(--lime)}
.plan-s{text-align:center;font-size:13.5px;color:var(--dkm);margin-top:12px}
.ticks{list-style:none;display:grid;gap:11px}.ticks li{position:relative;padding-left:28px}.ticks li::before{content:"";position:absolute;left:2px;top:.45em;width:12px;height:7px;border-left:2px solid var(--emer);border-bottom:2px solid var(--emer);transform:rotate(-45deg)}
/* principles */
.pm{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}.pm li{border-top:1.5px solid var(--ink);padding-top:22px}.pm h3{font-size:20px;margin-bottom:8px}.pm p{color:var(--mut);font-size:15px}
/* faq */
.faq-in{display:grid;grid-template-columns:.8fr 1.2fr;gap:64px;align-items:start}.faq-side{position:sticky;top:100px}.faq-side .sec-sub{margin-top:18px}
.faq{border-top:1px solid var(--line)}.faq details{border-bottom:1px solid var(--line)}
.faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:20px;padding:22px 0;font-size:18px;font-weight:500;letter-spacing:-.02em}.faq summary::-webkit-details-marker{display:none}
.faq summary span{position:relative;width:14px;height:14px;flex:none}.faq summary span::before,.faq summary span::after{content:"";position:absolute;left:0;top:6px;width:14px;height:1.8px;background:var(--ink);transition:transform .35s var(--e)}
.faq summary span::after{transform:rotate(90deg)}.faq details[open] summary span::after{transform:rotate(0)}.faq details p{color:var(--ink2);padding:0 40px 22px 0;max-width:640px}
/* footer */
.ft{background:var(--dk);color:var(--dkt);padding:80px 0 28px}.ft-grid{display:grid;grid-template-columns:1.5fr 1fr 1fr 1fr;gap:30px}
.logo-inv .mk rect{fill:var(--lime)}.logo-inv .mk path{stroke:var(--dk)}.logo-inv .mk circle{fill:var(--dk)}
.ft-tag{font-size:22px;line-height:1.3;margin-top:20px;letter-spacing:-.03em}.ft-tag em{color:var(--lime)}
.ft h4{font-family:var(--m);font-size:12px;font-weight:400;letter-spacing:.12em;text-transform:uppercase;color:var(--dkm);margin-bottom:14px}
.ft ul{list-style:none;display:grid;gap:8px;color:#CBD7CF;font-size:15px}.ft ul a:hover{color:var(--lime)}
.ft-word{font-weight:600;font-size:clamp(70px,17vw,250px);line-height:.85;letter-spacing:-.07em;margin:70px 0 24px;color:#132A21;white-space:nowrap}
.ft-base{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;font-size:13.5px;color:var(--dkm);border-top:1px solid var(--dkl);padding-top:18px}
/* product page */
.crumb{display:flex;gap:10px;flex-wrap:wrap;font-size:14px;color:var(--mut);padding:24px 0 22px}.crumb a:hover{color:var(--ink)}.crumb b{color:var(--ink);font-weight:500}
.pd{display:grid;grid-template-columns:1.12fr .88fr;gap:48px;align-items:start;padding-bottom:50px}
.pd-media{display:grid;gap:18px}.pd-cover{border-radius:20px;overflow:hidden;background:var(--dk);box-shadow:0 50px 80px -46px rgba(11,26,20,.6);opacity:0;animation:fade 1s .1s var(--e) forwards}
.pd-files{background:var(--dk);color:var(--dkt);border-radius:20px;padding:22px 6px 14px}.pd-files .label{color:var(--dkm);padding:0 18px;margin-bottom:6px}.pd-files .tree{padding:0}
.pd-note{font-family:var(--m);font-size:12px;color:var(--dkm);padding:8px 18px 4px;border-top:1px solid var(--dkl);margin-top:6px}
.pd-buy{position:sticky;top:92px;opacity:0;animation:fade 1s .25s var(--e) forwards}
.pd-buy h1{font-size:clamp(38px,4vw,56px);letter-spacing:-.05em;margin:16px 0 14px}.pd-tag{font-size:18.5px;color:var(--ink2);line-height:1.5}
.pd-price{display:flex;align-items:baseline;gap:14px;font-size:52px;font-weight:600;letter-spacing:-.055em;line-height:1;margin:28px 0 22px}.pd-price span{font-size:14.5px;letter-spacing:0;font-weight:400;color:var(--mut)}
.pd-up{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-top:10px;padding:14px 18px;border-radius:12px;background:var(--bg2);border:1px solid var(--line);font-size:14.5px;transition:border-color .25s}
.pd-up b{display:flex;align-items:center;gap:6px;white-space:nowrap;font-weight:600}.pd-up:hover{border-color:var(--ink)}.pd-up:hover .ar{transform:translateX(3px)}
.pd-facts{margin:24px 0 18px;border-top:1px solid var(--line)}.pd-facts div{display:flex;justify-content:space-between;gap:16px;padding:11px 0;border-bottom:1px solid var(--line);font-size:15px}
.pd-facts dt{color:var(--mut)}.pd-facts dd{font-weight:500;text-align:right}
.pd-trust{list-style:none;display:flex;flex-wrap:wrap;gap:6px 18px;font-size:13.5px;color:var(--mut)}.pd-trust li::before{content:"✓";color:var(--emer);margin-right:6px;font-weight:600}
.pd-sec{padding:70px 0;border-top:1px solid var(--line)}.pd-sec h2{font-size:clamp(32px,3.6vw,48px);margin-bottom:28px}
.pd-two{display:grid;grid-template-columns:1fr 1fr;gap:56px}
.flow{list-style:none;display:flex;gap:0;align-items:stretch;flex-wrap:wrap}
.flow li{flex:1;min-width:180px;position:relative;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px;margin-right:34px}
.flow li:last-child{margin-right:0}.flow li:not(:last-child)::after{content:"";position:absolute;right:-30px;top:50%;width:26px;height:2px;background:var(--line)}
.flow li:not(:last-child)::before{content:"";position:absolute;right:-31px;top:calc(50% - 4px);width:8px;height:8px;border-top:2px solid var(--line);border-right:2px solid var(--line);transform:rotate(45deg)}
.flow .fi{display:grid;place-items:center;width:46px;height:46px;border-radius:13px;background:var(--bg2);margin-bottom:16px}.flow .fi svg{width:22px;height:22px}
.flow li.hot{background:var(--dk);border-color:var(--dk);color:var(--dkt)}.flow li.hot .fi{background:#17352A;color:var(--lime)}.flow li.hot small{color:var(--lime)}
.flow small{display:block;font-family:var(--m);font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--mut)}.flow b{display:block;font-weight:500;font-size:16.5px;line-height:1.35;margin-top:4px}
.steps{list-style:none;border-top:1px solid var(--ink)}.steps li{display:grid;grid-template-columns:72px 1fr;gap:18px;padding:20px 0;border-bottom:1px solid var(--line);font-size:17px}
.steps li span{font-family:var(--m);font-size:14px;color:var(--emer);padding-top:3px}.steps li.lk p{filter:blur(5px);user-select:none;color:var(--mut)}.steps li.lk span{color:var(--line)}
.lockbar{display:flex;align-items:center;gap:16px;flex-wrap:wrap;margin-top:24px;padding:18px 22px;border-radius:16px;background:var(--dk);color:var(--dkt)}
.lockbar svg{width:26px;height:26px;color:var(--lime)}.lockbar p{flex:1;min-width:220px}.lockbar .tlink{color:var(--lime)}
.prompt{background:var(--dk);color:var(--dkt);border-radius:16px;padding:22px 24px;position:relative;overflow:hidden;margin-bottom:12px}
.prompt code{font-family:var(--m);font-size:13.5px;line-height:1.75}.prompt::after{content:"";position:absolute;left:0;right:0;bottom:0;height:50%;background:linear-gradient(transparent,var(--dk))}
.checks{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.checks li{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px;font-weight:500;line-height:1.45}
.checks li span{display:block;font-family:var(--m);font-size:13px;color:var(--emer);margin-bottom:14px}
.endcta{text-align:center}.endcta h2{font-size:clamp(36px,5vw,64px)}.endcta p:not(.label){color:var(--dkm);margin:14px auto 30px;max-width:560px;font-size:18px}
.end-b{display:flex;gap:22px;justify-content:center;align-items:center;flex-wrap:wrap}
.sticky{position:fixed;left:12px;right:12px;bottom:12px;z-index:45;display:none;align-items:center;justify-content:space-between;gap:12px;background:var(--dk);color:#fff;border-radius:16px;padding:10px 10px 10px 16px;
transform:translateY(140%);transition:transform .45s var(--e);box-shadow:0 20px 40px -16px rgba(0,0,0,.5)}.sticky.on{transform:none}
.sticky span{display:flex;flex-direction:column;min-width:0;font-weight:600;font-size:19px;letter-spacing:-.03em;line-height:1.2}.sticky b{font-size:13px;font-weight:500;letter-spacing:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:var(--dkm)}
/* responsive */
@media(max-width:1060px){.hd-nav{display:none}.hd-in .btn{margin-left:auto}.hero-in,.anat,.faq-in,.pd{grid-template-columns:1fr}.hero-demo{max-width:620px;width:100%;margin:0 auto}
.grid{grid-template-columns:repeat(2,1fr)}.pm{grid-template-columns:1fr 1fr;row-gap:28px}.faq-side,.pd-buy{position:static}.pd{display:flex;flex-direction:column;gap:22px}.pd-media{display:contents}.pd-cover{order:1}.pd-buy{order:2;margin-top:8px}.pd-files{order:3}.ft-grid{grid-template-columns:1fr 1fr}.demo-card{left:12px}}
@media(max-width:720px){body{font-size:16px}.wrap{padding:0 18px}.hero{padding:34px 0 64px}.hero h1{margin:20px 0 18px}.lede{font-size:17.5px}.cta .btn{flex:1}
.demo-canvas{height:228px}.dn-i{width:60px;height:60px;border-radius:16px}.dn-i svg{width:24px;height:24px}.dn b{font-size:12.5px}.dn small{font-size:9.5px}.wire{top:74px}.w1{left:calc(17% + 33px);width:calc(33% - 66px)}.w2{left:calc(50% + 33px);width:calc(33% - 66px)}
.demo-log{font-size:11.5px}.demo-card{left:10px;right:10px}.demo-card img{width:90px}
.strip-in{grid-template-columns:1fr 1fr}.strip-in div:nth-child(3){border-left:0}.strip-in div:nth-child(n+3){border-top:1px solid var(--line)}.strip b{font-size:28px}
.sec{padding:80px 0}.grid{grid-template-columns:1fr}.tabs{width:100%}.shelves{grid-template-columns:1fr}.sh{min-height:0}.how{grid-template-columns:1fr}.plans{grid-template-columns:1fr}.plan{padding:26px}.plan-p{font-size:54px}
.pm{grid-template-columns:1fr}.ft-grid{grid-template-columns:1fr}.dark{padding:80px 0}.anat-list li{grid-template-columns:52px 1fr}
.pd-two{grid-template-columns:1fr;gap:48px}.flow{flex-direction:column}.flow li{margin:0 0 30px}.flow li:last-child{margin:0}.flow li:not(:last-child)::after{right:auto;left:40px;top:auto;bottom:-24px;width:2px;height:18px}
.flow li:not(:last-child)::before{right:auto;left:36px;top:auto;bottom:-25px;transform:rotate(135deg)}.checks{grid-template-columns:1fr}.steps li{grid-template-columns:44px 1fr;font-size:16px}
.pd-price{font-size:44px}.sticky{display:flex}.pdp .ft{padding-bottom:96px}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.ln>span,.rv,.hero-copy>*,.hero-demo,.pd-cover,.pd-buy,.demo-log li{opacity:1!important;transform:none!important}.wire i{display:none}}
"""

FM_JS = r"""
(function(){
  const hd = document.querySelector('.hd'), sticky = document.querySelector('.sticky'), buy = document.getElementById('buy-btn');
  const onScroll = () => { hd && hd.classList.toggle('on', scrollY > 8); if (sticky && buy) sticky.classList.toggle('on', buy.getBoundingClientRect().bottom < 0); };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; e.target.classList.add('in'); io.unobserve(e.target); }), { threshold: .1, rootMargin: '0px 0px -30px 0px' }) : null;
  document.querySelectorAll('.rv').forEach(el => { const sib = [...el.parentElement.children].filter(x => x.classList.contains('rv')); el.style.transitionDelay = Math.min(sib.indexOf(el) % 6, 5) * 70 + 'ms'; io ? io.observe(el) : el.classList.add('in'); });
  // catalogue filter (also from header / shelf links, across pages)
  const grid = document.getElementById('grid'), tabs = [...document.querySelectorAll('.tabs button')];
  const filter = f => { if (!grid) return; tabs.forEach(t => t.classList.toggle('on', t.dataset.f === f));
    grid.querySelectorAll('.cd').forEach(c => { const show = f === 'all' || c.dataset.cat === f; c.classList.toggle('hide', !show); if (show) { c.classList.remove('in'); requestAnimationFrame(() => requestAnimationFrame(() => c.classList.add('in'))); } }); };
  tabs.forEach(t => t.addEventListener('click', () => filter(t.dataset.f)));
  document.querySelectorAll('a[data-f]').forEach(a => a.addEventListener('click', e => { if (!grid) { try { sessionStorage.setItem('fmf', a.dataset.f); } catch (_) {} return; }
    e.preventDefault(); filter(a.dataset.f); document.getElementById('catalogue').scrollIntoView({ behavior: 'smooth' }); }));
  try { const f = sessionStorage.getItem('fmf'); if (f && grid) { sessionStorage.removeItem('fmf'); filter(f); setTimeout(() => document.getElementById('catalogue').scrollIntoView(), 60); } } catch (_) {}
  // hero demo: calm cycle through three real systems
  const demo = document.getElementById('demo');
  if (demo && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const data = JSON.parse(demo.dataset.demo); let k = 0;
    const icons = [...demo.querySelectorAll('.dn')].map(n => n.querySelector('.dn-i').innerHTML);
    const ICON = {}; data[0].nodes.forEach((n, i) => ICON[n.k] = icons[i]);
    const pulse = () => demo.querySelectorAll('.dn').forEach((n, i) => setTimeout(() => { n.classList.add('pulse'); setTimeout(() => n.classList.remove('pulse'), 500); }, i * 1200));
    const show = d => { demo.classList.add('swap'); setTimeout(() => {
      demo.querySelector('.demo-file').textContent = d.file;
      demo.querySelectorAll('.dn').forEach((n, i) => { const x = d.nodes[i]; n.classList.toggle('hot', x.k === 'ai'); n.querySelector('small').textContent = x.l; n.querySelector('b').textContent = x.t;
        n.querySelector('.dn-i').innerHTML = ICON[x.k] || ICON.trigger || icons[i]; });
      const log = demo.querySelector('.demo-log'); log.innerHTML = d.log.map((t, i) => `<li style="--i:${i}"><span>${i === 2 ? '✓' : '›'}</span>${t.replace(/</g, '&lt;')}</li>`).join('');
      const card = demo.querySelector('.demo-card'); card.href = d.href; card.querySelector('img').src = d.img; card.querySelector('b').textContent = d.name; card.querySelector('em').textContent = d.price;
      demo.classList.remove('swap'); pulse(); }, 420); };
    data.forEach(d => { const im = new Image(); im.src = d.img; });
    if (!ICON.check) ICON.check = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    setTimeout(pulse, 900);
    setInterval(() => { if (document.hidden) return; k = (k + 1) % data.length; show(data[k]); }, 7000);
  }
})();
"""

# ---------------------------------------------------------------- social posts, ads, notes
POSTS = [
    dict(slug="launch", kind="shelves", tag="now open", head="Ready-made AI systems, [[built to run.]]", size=92),
    dict(slug="lead-router", kind="canvas", product="inbound-lead-router", cat="auto", tag="automation", head="Every lead, [[routed in minutes.]]", size=96,
         sub="Form → AI scores fit + intent → sheet row + hot-lead email. Importable n8n workflow."),
    dict(slug="whats-inside", kind="files", product="website-support-agent", cat="agents", tag="what you get", head="Not a prompt pack. [[A system.]]", size=96),
    dict(slug="first-five", kind="list", tag="start here", head="Automate [[these]] first.", size=104,
         items=["Copying leads into a sheet", "Sorting the inbox", "Chasing overdue invoices", "Turning meetings into tasks", "Writing the weekly report"]),
    dict(slug="rule", kind="list", light=True, tag="our rule", head="AI drafts. [[You decide.]]", size=104,
         items=["Drafts, not auto-sends, to customers", "Agents hand off to a person", "Your data stays in your accounts", "No income or 'time saved' claims", "Every prompt is yours to edit"]),
    dict(slug="all-access", kind="offer", tag="all-access", head="All 25 systems. [[One price.]]", size=96, cta="Get access"),
]
CAPTIONS = [
    "Flow Mart is open. 25 ready-made AI systems — importable n8n automations, AI agents, growth playbooks and operator kits. Each with a setup guide, prompts and a test checklist. Download, connect, run.\n#n8n #AIautomation #nocode #AIagents",
    "Every lead, routed in minutes: form → AI scores fit + intent → row in your sheet + an email for the hot ones. One importable n8n workflow, a sheet template and a guide.\n#leadgen #n8n #salesops",
    "Not a prompt pack — a system. The Website Support Agent ships as an n8n workflow, a chat widget for your site, a sheet template and a setup guide with 20 test conversations.\n#AIagents #customersupport #n8n",
    "Not sure what to automate first? Start with the boring, repeated, rules-based work. These five are where most teams begin.\n#automation #operations #productivity",
    "Our rule: AI drafts, you decide. Anything that reaches a customer, client or candidate is a draft or a handoff — never a surprise.\n#responsibleAI #automation",
    "All-Access: all 25 systems, every workflow, workbook and template, free updates — one payment. Link in bio.\n#flowmart #n8n #AItools",
]
POSTING_NOTE = "Posting plan: LinkedIn + Instagram (+ X). One post a day for 6 days, then 3 per week. Reply to every comment; pin the launch post."
ADS = [
    dict(slug="all-access", kind="offer", tag="all-access", head="25 AI systems. [[One price.]]", size=96, cta="Get access"),
    dict(slug="lead-router", kind="product", product="inbound-lead-router", cat="auto", tag="best seller", head="Never miss a [[hot lead.]]", size=96, cta="Get it"),
    dict(slug="support-agent", kind="product", product="website-support-agent", cat="agents", light=True, tag="ai agent", head="Answers from [[your FAQ.]] Hands off to you.", size=84, cta="Get it"),
]
AD_COPY = [
    ("25 ready-made AI systems: n8n automations, AI agents, playbooks and operator kits — setup guides, prompts and test checklists included. One payment, instant download.", "All-Access — Flow Mart", "Shop now"),
    ("Form lead → AI scores fit and intent → row in your sheet + email for the hot ones. Importable n8n workflow + sheet template + guide.", "Inbound Lead Router — $59", "Shop now"),
    ("A website chat agent that answers only from your FAQ and hands off to a person when unsure. n8n workflow + chat widget + guide.", "Website Support Agent — $79", "Shop now"),
]
AD_NOTE = ("Campaign: Sales (Advantage+ or manual). Countries: US, UK, CA, AU, IE, NZ + EU English speakers. 25–55; interests: n8n, Zapier, Make, automation, small business owners, agency owners, RevOps. "
           "Start at $30–50/day across ads 01–02; retarget site visitors with ad 03. No income claims, no 'replace your team' claims; disclose AI where required.")
RESEARCH_SUMMARY = ("**Why this niche:** small teams and agencies want AI that does real work, not more prompts. Ready-made systems — an importable n8n workflow, a sheet template, a guide and guardrails — "
                    "sell as premium digital products on Gumroad, Lemon Squeezy and creator stores, and they demo well in short-form ads. Flow Mart is broader than a workflow pack: 25 systems across "
                    "automations, agents, growth and operations, with an All-Access upgrade.")
LAUNCH_LOCAL = ""
LAUNCH_INTL = """1. **Checkout** — create the 25 products + All-Access in Lemon Squeezy, Gumroad or Payhip and upload the files from `01-Products` (All-Access buyers get the whole folder, incl. `00-all-n8n-workflows.zip`). Paste each checkout link into `CHECKOUT` / `CHECKOUT_ALL` in `config.py` and rebuild — or find-and-replace `#buy-<slug>` in the website files.
2. **Website** — drag `02-Website` onto app.netlify.com/drop (or Vercel / Cloudflare Pages) and connect your domain. The files assume flowmart.co for canonical links and the sitemap — change `domain` in config if different.
3. **Support email** — the site and guides use support@flowmart.co; create it or change it.
4. **Socials** — logo files and LinkedIn/X/OG/story banners are in `03-Logo-and-Banners`. Post the 6 posts with the captions.
5. **Ads** — start with ads 01 and 02 (`Ad-Copy.pdf`), then retarget with 03."""
OPEN_ITEMS = ("- Checkout links are placeholders (`#buy-<slug>`, `#buy-all-access`) — add real links.\n"
              "- Domain flowmart.co, handle @flowmart and support@flowmart.co are placeholders — check availability and a trademark search for 'Flow Mart' before launch.\n"
              "- The site promises a 14-day fix-or-refund policy and free updates — keep or change them to match your checkout settings.\n"
              "- n8n workflows were built with node versions current in late 2026 and checked for structure; import and test each one in your n8n before selling.\n"
              "- OpenAI model name in each Settings node is 'gpt-4.1-mini' — change it to any current model.")

VIDEO_JS = r"""
const { chromium, devices } = require('playwright');
const OUT = process.argv[2], BASE = process.argv[3];
const CUR = `(()=>{const a=()=>{if(document.getElementById('__c'))return;const c=document.createElement('div');c.id='__c';c.style.cssText='position:fixed;z-index:99999;width:20px;height:20px;border-radius:50%;background:rgba(11,26,20,.14);border:2.5px solid #0B1A14;box-shadow:0 0 0 1.5px rgba(255,255,255,.75);pointer-events:none;transform:translate(-50%,-50%)';document.body.appendChild(c);document.addEventListener('mousemove',e=>{c.style.left=e.clientX+'px';c.style.top=e.clientY+'px'})};document.body?a():document.addEventListener('DOMContentLoaded',a)})();`;
const MARK = '<svg viewBox="0 0 64 64" width="120" height="120"><rect width="64" height="64" rx="16" fill="#C9F25C"/><path d="M17 22h8c8 0 8 20 16 20h6" fill="none" stroke="#0B1A14" stroke-width="5.2" stroke-linecap="round"/><circle cx="17" cy="22" r="6" fill="#0B1A14"/><circle cx="47" cy="42" r="6" fill="#0B1A14"/></svg>';
const intro = s => `<head><link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;600&family=Instrument+Serif:ital@1&display=swap" rel="stylesheet"></head><body style="margin:0;height:100vh;display:grid;place-items:center;background:#0B1A14;color:#F2F5EF;font-family:Geist"><div style="text-align:center;animation:i 1.1s ease both"><div style="display:flex;align-items:center;gap:26px;justify-content:center">${MARK}<span style="font-size:120px;font-weight:600;letter-spacing:-.06em">flowmart</span></div><div style="font-size:44px;margin-top:26px;letter-spacing:-.03em">Ready-made AI systems, <span style="font-family:'Instrument Serif';font-style:italic;color:#C9F25C">built to run.</span></div><div style="font-size:20px;opacity:.6;margin-top:24px">${s}</div></div><style>@keyframes i{from{opacity:0;transform:translateY(20px)}}</style></body>`;
const w = (p, ms) => p.waitForTimeout(ms);
async function sc(p, t, d = 2000) { await p.evaluate(async ({ t, d }) => { const s = scrollY, e = typeof t === 'number' ? t : document.querySelector(t).getBoundingClientRect().top + scrollY - 70; const t0 = performance.now();
  await new Promise(r => { const f = n => { const k = Math.min(1, (n - t0) / d), q = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; scrollTo(0, s + (e - s) * q); k < 1 ? requestAnimationFrame(f) : r(); }; requestAnimationFrame(f); }); }, { t, d }); }
async function mv(p, s) { const b = await p.locator(s).first().boundingBox(); await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2, { steps: 22 }); }
async function ck(p, s) { await mv(p, s); await w(p, 300); await p.locator(s).first().click(); }
(async () => { const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 1440, height: 900 }, recordVideo: { dir: OUT, size: { width: 1440, height: 900 } } }); await c.addInitScript(CUR); const p = await c.newPage();
  await p.setContent(intro('25 n8n automations, AI agents, playbooks & operator kits'), { waitUntil: 'networkidle' }); await w(p, 3000);
  await p.goto(BASE, { waitUntil: 'networkidle' }); await p.mouse.move(1000, 400, { steps: 20 }); await w(p, 9000);
  await sc(p, '#catalogue'); await w(p, 1200);
  await ck(p, '.tabs button >> nth=1'); await w(p, 1400); await ck(p, '.tabs button >> nth=2'); await w(p, 1400); await ck(p, '.tabs button >> nth=0'); await w(p, 700);
  await sc(p, '#catalogue', 500); await mv(p, '.cd >> nth=1'); await w(p, 900); await mv(p, '.cd >> nth=7'); await w(p, 900);
  await ck(p, '.cd >> nth=7'); await p.waitForLoadState('networkidle'); await w(p, 3600);
  for (const y of [760, 1450, 2200, 3000]) { await sc(p, y, 1500); await w(p, 1300); }
  await p.goBack({ waitUntil: 'networkidle' }); await w(p, 800);
  await sc(p, '#inside', 2000); await w(p, 3000); await sc(p, '#shelves', 1600); await mv(p, '.sh >> nth=1'); await w(p, 1600);
  await sc(p, '#all-access', 1800); await w(p, 2600); await sc(p, '#faq', 1600); await ck(p, '.faq details >> nth=1'); await w(p, 2200);
  const dv = p.video(); await c.close();
  const m = await b.newContext({ ...devices['iPhone 13'], viewport: { width: 390, height: 844 }, recordVideo: { dir: OUT, size: { width: 390, height: 844 } } }); const mp = await m.newPage();
  await mp.goto(BASE, { waitUntil: 'networkidle' }); await w(mp, 3200); for (const y of [760, 1700, 2700]) { await sc(mp, y, 1400); await w(mp, 900); }
  await mp.tap('.cd >> nth=0'); await mp.waitForLoadState('networkidle'); await w(mp, 2400); for (const y of [900, 1900]) { await sc(mp, y, 1400); await w(mp, 900); }
  const mvid = mp.video(); await m.close(); await b.close();
  console.log(JSON.stringify({ d: await dv.path(), m: await mvid.path() })); })();
"""
