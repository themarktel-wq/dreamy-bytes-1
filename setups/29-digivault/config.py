"""Setup 29 — Digi Vault (international). 20 ready-to-deploy AI agents for n8n, presented as hireable team members:
each agent does a real job on its own and asks before it acts (drafts, approvals, handoffs). USD pricing, checkout links
in CHECKOUT. Concept: roster. Website hand-built below: home + one SEO-optimised profile page per agent (clean URLs)."""
import json
import os
import re
import shutil
import sys
import zipfile
from html import escape

import agentkit as K
from agentkit import N, sheet_template, WIDGET

HERE = os.path.dirname(os.path.abspath(__file__))
EMAIL = "hello@digivault.io"        # placeholder
DOMAIN = "digivault.io"             # placeholder — used for canonical links, sitemap and OG
CHECKOUT = {}                      # slug -> checkout URL (Lemon Squeezy / Gumroad / Stripe). Empty → mailto with the agent name
CHECKOUT_ALL = ""

BRAND = dict(
    name="Digi Vault", wordmark="digivault", domain=DOMAIN, market="intl", concept="vaultroster",
    extra_fonts=["Schibsted Grotesk:wght@500;600;700;800", "Instrument Sans:wght@400;500;600", "DM Mono:wght@400;500"],
    tagline="AI agents that do the work — and ask before they act",
    promise="20 ready-to-deploy AI agents for n8n — sales, customer, marketing, operations and finance. Each one does a real job on its own and asks you before anything leaves the building.",
    name_story="Digi Vault — a vault of ready-to-deploy AI agents. Each one works on its own inside clear limits you set, presented as a team member you hire: a role, skills, tools and a manager — you.",
    primary="#111113", accent="#FFD43B", highlight="#FFD43B", ink="#111113", paper="#FAF9F6", soft="#F1EFE9", muted="#6E6D74", line="#E4E1D9",
    display_font="Schibsted Grotesk", jpeg=True, handle="@digivault",
    support="Questions? Email hello@digivault.io — a person replies within one business day.",
    license_note="Licence: use in your own business or to deliver work for your clients. Reselling or sharing the files is not allowed.",
    contact_line="Instant download · runs in your own n8n",
    banner_line="AI agents that do the work. [[You approve.]]",
    banner_sub="20 ready-to-deploy agents for n8n · sales, customer, marketing, ops, finance",
    banners={"linkedin-banner": (1584, 396), "x-header": (1500, 500), "og-image": (1200, 630), "instagram-story": (1080, 1920)},
)
CATEGORIES = {"growth": "Growth", "customer": "Customer", "mkt": "Marketing", "ops": "Operations", "fin": "Finance & People"}
TEAM_BG = {"growth": "#FFE3CC", "customer": "#D9ECFF", "mkt": "#F7DDF1", "ops": "#DCF2E2", "fin": "#E9E3FF"}
TEAM_INK = {"growth": "#9A4A12", "customer": "#1D5C99", "mkt": "#8E2D7C", "ops": "#226B3C", "fin": "#4B3BA8"}
CAT_STYLE = {k: ("#111113", "#FFFFFF", "#FFD43B") for k in CATEGORIES}

# ---------------------------------------------------------------- brand mark in engine outputs (logo files, favicon, PDFs)
E = sys.modules.get("__main__")
if E is not None and hasattr(E, "mark_svg"):
    import pdfgen
    from reportlab.lib import colors as _rc

    def _m(bg, fg):
        return (f'<rect width="64" height="64" rx="18" fill="{bg}"/><path d="M45.5 22.5A16 16 0 1 0 48 32" fill="none" stroke="{fg}" stroke-width="5.5" stroke-linecap="round"/>'
                f'<circle cx="46.2" cy="22.9" r="5.4" fill="#FFD43B"/>')

    def _mark(b, size=None, fill=None):
        s = f' width="{size}" height="{size}"' if size else ""
        return f'<svg viewBox="0 0 64 64"{s} xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{_m("#111113", "#FFFFFF")}</svg>'

    def _brand_html(cfg, size, fs, color, bg=None):
        inv = color.lower() in ("#fff", "#ffffff")
        m = f'<svg viewBox="0 0 64 64" width="{size}" height="{size}">{_m("#FFFFFF", "#111113") if inv else _m("#111113", "#FFFFFF")}</svg>'
        return (f'<div class="brand" style="display:flex;align-items:center;gap:{fs*0.3:.0f}px;font-family:\'Schibsted Grotesk\',sans-serif;font-weight:700;letter-spacing:-.04em;font-size:{fs}px;color:{color}">'
                f'{m}<span>digivault</span></div>')

    def _pdf_logo(c, x, y, s, ink=None):
        k = s / 64.0
        c.saveState()
        c.setFillColor(_rc.HexColor("#111113")); c.roundRect(x, y, s, s, s * 0.28, stroke=0, fill=1)
        c.setStrokeColor(_rc.white); c.setLineWidth(5.5 * k); c.setLineCap(1)
        c.arc(x + 16 * k, y + 16 * k, x + 48 * k, y + 48 * k, startAng=-20, extent=-300)
        c.setFillColor(_rc.HexColor("#FFD43B")); c.circle(x + 46.2 * k, y + (64 - 22.9) * k, 5.4 * k, stroke=0, fill=1)
        c.restoreState()

    _orig_cover = pdfgen._cover

    def _pdf_cover(c, doc):
        _orig_cover(c, doc)
        W_, H_ = pdfgen.W, pdfgen.H
        mm = 72 / 25.4
        cx, cy = W_ - 16 * mm - 40 * mm, H_ - 34 * mm - 52 * mm
        c.saveState(); c.setFillColor(_rc.HexColor(doc.meta["style"][0])); c.circle(cx, cy, 28 * mm, stroke=0, fill=1); c.restoreState()
        _pdf_logo(c, cx - 22 * mm, cy - 22 * mm, 44 * mm)

    E.mark_svg, E.brand_html = _mark, _brand_html
    pdfgen._logo, pdfgen._cover = _pdf_logo, _pdf_cover

# ---------------------------------------------------------------- the roster: 20 agents
FORM_LEAD = [("Name", None, {"requiredField": True}), ("Email", "email", {"requiredField": True}), ("Company", None), ("What do you need?", "textarea", {"requiredField": True}),
             ("Budget", "dropdown", {"fieldOptions": {"values": [{"option": "Under $1k"}, {"option": "$1k–$5k"}, {"option": "$5k–$20k"}, {"option": "$20k+"}]}}),
             ("Timeline", "dropdown", {"fieldOptions": {"values": [{"option": "This month"}, {"option": "This quarter"}, {"option": "Exploring"}]}})]
WEEKDAYS9 = {"interval": [{"field": "weeks", "triggerAtDay": [1, 2, 3, 4, 5], "triggerAtHour": 9}]}

A = [
    # =========================================================== GROWTH
    dict(slug="lead-qualifier-agent", name="Lead Qualifier Agent", cat="growth", price=59, badge="Most hired", glyph="target",
         role="Reads every inbound lead, scores it against your ideal customer and tells you which ones to call first.",
         summary="Every form submission is scored for fit and intent, logged to your lead sheet and — when it's a strong match — sent to you with a ready-to-edit reply. Weak and spam leads are logged quietly so nothing gets lost.",
         skills=["Lead scoring", "Segmentation", "Reply drafting"], tools=["n8n", "OpenAI", "Google Sheets", "Gmail"],
         jobs=[("Scores fit and intent", "Uses your own rubric — budget, timeline and need — and explains every score in one line."),
               ("Keeps one clean lead list", "Every lead lands in the same sheet with segment, summary and next step."),
               ("Flags the hot ones", "Strong matches reach your inbox in minutes, with a reply you can edit and send.")],
         run=[("09:14:02", "New form submission — Dana Ruiz, Northwind", True), ("09:14:03", "Read need, budget ($5k–$20k) and timeline (this quarter)", True),
              ("09:14:05", "Scored 5/5 — clear need, budget fits, buying this quarter", True), ("09:14:06", "Added to Leads sheet · segment: B2B SaaS", True),
              ("09:14:07", "Drafted a reply proposing a 20-minute call", True), ("09:14:07", "Waiting for your approval to send", False)],
         sample=("Hot lead email to you", "Subject: Hot lead: Dana Ruiz (Northwind) — 5/5\n\nNeeds a customer portal rebuilt before their Q1 launch. Budget $5k–$20k, timeline this quarter. Next step: book a 20-minute scoping call.\n\nSuggested reply:\nHi Dana — thanks for the detail on the portal. A Q1 launch is very doable. Could we take 20 minutes this week to walk through the current setup? Here's my calendar: [link]"),
         approvals=["Never emails a lead on its own — you send the reply", "Scores follow your written rubric, not guesses", "Spam is logged, not deleted"],
         faq=[("Can I change how leads are scored?", "Yes. The rubric is plain text in the Settings node — write it the way you'd brief a new sales hire."),
              ("Does it work with Meta lead ads or Typeform?", "The kit uses an n8n form so it works out of the box. Swapping the trigger for Meta Lead Ads, Typeform or your website webhook is one node; the guide shows how.")],
         tabs={"Leads": ["Date", "Name", "Email", "Company", "Need", "Budget", "Timeline", "Score", "Segment", "Summary", "Next step", "Reply draft", "Status"]},
         spec=dict(pattern="form", title="Tell us about your project", desc="We reply within one business day. Your details are only used to answer you.", fields=FORM_LEAD,
                   settings="  offer: 'What you sell, in one line',\n  idealCustomer: 'Who is a great fit',\n  rubric: '5 = clear need + budget + timeline this quarter; 1 = no fit or spam',\n",
                   system="`You qualify inbound leads for ${cfg.businessName}, which sells: ${cfg.offer}. Ideal customer: ${cfg.idealCustomer}. Rubric: ${cfg.rubric}. Return JSON {score (1-5), segment, summary (1 line), next_step, reply_draft (under 90 words, friendly, no promises)}. Use only the answers given.`",
                   user="JSON.stringify({ name: d.Name, company: d.Company, need: d['What do you need?'], budget: d.Budget, timeline: d.Timeline })",
                   out="{ Date: today, Name: d.Name, Email: d.Email, Company: d.Company || '', Need: d['What do you need?'], Budget: d.Budget || '', Timeline: d.Timeline || '', Score: ai.score, Segment: ai.segment || '', Summary: ai.summary || '', 'Next step': ai.next_step || '', 'Reply draft': ai.reply_draft || '', Status: 'New' }",
                   tab="Leads", alert=("Number(ai.score) >= 4", "=Hot lead: {{ $json.Name }} ({{ $json.Company }}) — {{ $json.Score }}/5",
                                       "={{ $json.Summary }}\n\nNeed: {{ $json.Need }}\nBudget: {{ $json.Budget }} · Timeline: {{ $json.Timeline }}\nEmail: {{ $json.Email }}\n\nSuggested reply:\n{{ $json['Reply draft'] }}")),
         settings_desc="what you sell, your ideal customer and the scoring rubric", test="submit three test leads — a great fit, a poor fit and spam — and compare the scores with your own",
         ongoing="Share the form link on your site and ads; work the Leads sheet hot-first every morning."),
    dict(slug="account-research-agent", name="Account Research Agent", cat="growth", price=59, badge=None, glyph="search",
         role="Turns a company name and your notes into a one-page account brief with three specific openers.",
         summary="Paste what you know about a target account — site copy, job posts, news, call notes — and get a brief with likely priorities, a reason to reach out now and three openers that don't sound like a template. Anything it can't back up is marked to verify.",
         skills=["Account research", "Personalisation", "Brief writing"], tools=["n8n", "OpenAI", "Google Sheets", "Gmail"],
         jobs=[("Builds the brief", "Summary, likely priorities and a why-now — in one page you can read before a call."),
               ("Writes three openers", "Specific to the account, under 40 words each, no flattery."),
               ("Marks its guesses", "Anything not supported by your notes is labelled 'to verify'.")],
         run=[("14:02:11", "New account: Halden Logistics (notes from website + job posts)", True), ("14:02:13", "Found 3 likely priorities: route costs, driver retention, ERP migration", True),
              ("14:02:14", "Why now: hiring a Head of Operations (posted last week)", True), ("14:02:15", "Wrote 3 openers · 1 claim marked 'to verify'", True),
              ("14:02:16", "Brief saved to Accounts sheet", True), ("14:02:16", "Emailed the brief to you", False)],
         sample=("Opener from a brief", "Saw Halden is hiring a Head of Operations while moving to a new ERP — that's usually when route data gets messy for a few months. We help ops teams keep dispatch reporting clean through migrations. Worth a quick look?"),
         approvals=["Never contacts the account — it only writes for you", "Uses only the notes you provide", "Guesses are always labelled 'to verify'"],
         faq=[("Does it browse the web?", "No — it works from the notes you paste, which keeps it accurate and avoids scraping. Paste the company's About page, job posts or news."),
              ("Can I use it for partners or investors?", "Yes. Change the offer and goal in Settings and it writes briefs for any outreach.")],
         tabs={"Accounts": ["Date", "Company", "Website", "Contact role", "Summary", "Priorities", "Why now", "Openers", "To verify", "Status"]},
         spec=dict(pattern="form", title="Research an account", desc="Paste what you know: site copy, job posts, news, call notes.",
                   fields=[("Company", None, {"requiredField": True}), ("Website", None), ("Contact role", None), ("Notes", "textarea", {"requiredField": True})],
                   settings="  offer: 'What you sell, in one line',\n  idealCustomer: 'Who you sell to',\n  proof: 'Real, shareable proof points',\n",
                   system="`You research accounts for ${cfg.businessName}. Offer: ${cfg.offer}. ICP: ${cfg.idealCustomer}. Proof: ${cfg.proof}. Use only the notes. Return JSON {summary, priorities (3), why_now, openers (3, each ≤40 words, specific, no flattery), to_verify (array)}. Mark anything not supported by the notes as to verify.`",
                   user="JSON.stringify({ company: d.Company, website: d.Website, role: d['Contact role'], notes: String(d.Notes).slice(0, 20000) })", temp=0.5,
                   out="{ Date: today, Company: d.Company, Website: d.Website || '', 'Contact role': d['Contact role'] || '', Summary: ai.summary || '', Priorities: (ai.priorities || []).join('\\n'), 'Why now': ai.why_now || '', Openers: (ai.openers || []).map((o, n) => (n + 1) + '. ' + o).join('\\n'), 'To verify': (ai.to_verify || []).join('\\n'), Status: 'Researched' }",
                   tab="Accounts", email=("=Brief: {{ $json.Company }}", "={{ $json.Summary }}\n\nPRIORITIES\n{{ $json.Priorities }}\n\nWHY NOW\n{{ $json['Why now'] }}\n\nOPENERS\n{{ $json.Openers }}\n\nTO VERIFY\n{{ $json['To verify'] }}")),
         settings_desc="your offer, ideal customer and proof points", test="brief an account you already know well and check every claim",
         ongoing="Brief every target account before the first touch; personalise the opener yourself."),
    dict(slug="follow-up-agent", name="Follow-up Agent", cat="growth", price=49, badge=None, glyph="reply",
         role="Notices leads that went quiet and writes a polite, specific follow-up for you every morning.",
         summary="Each weekday it checks your lead sheet for people you contacted but haven't heard from, and leaves a short follow-up draft in Gmail that references what they actually asked for. It stops after your follow-up limit, so nobody gets chased forever.",
         skills=["Follow-ups", "Pipeline hygiene", "Tone matching"], tools=["n8n", "OpenAI", "Google Sheets", "Gmail"],
         jobs=[("Finds quiet leads", "Status 'Contacted' or 'Proposal sent' and no reply after your wait time."),
               ("Writes like you", "Short, specific to their need, one useful next step — no fake urgency."),
               ("Knows when to stop", "Respects your follow-up limit and updates the sheet after every draft.")],
         run=[("09:00:00", "Daily check — 42 leads in sheet", True), ("09:00:02", "3 leads quiet for 4+ days", True), ("09:00:04", "Drafted follow-up for Sara Khan (website redesign)", True),
              ("09:00:05", "Drafted follow-ups for Leo Park and Ana Ortiz", True), ("09:00:06", "Updated 'Last contact' and follow-up count", True), ("09:00:06", "3 drafts waiting in Gmail for you", False)],
         sample=("Follow-up draft", "Subject: The redesign timeline\n\nHi Sara — following up on the website redesign. If launching before the spring campaign still matters, we'd need to start scoping in the next two weeks. Would a 15-minute call on Thursday work? If now isn't the right time, just say so and I'll check back next quarter."),
         approvals=["Drafts only — you press send", "Stops after your follow-up limit", "Leads marked 'Paused' are never contacted"],
         faq=[("Can I change the wait time?", "Yes — waitDays and maxFollowUps live in Settings."), ("Does it work with HubSpot or Pipedrive?", "The kit reads a Google Sheet. Replacing the sheet node with your CRM's n8n node is a small change described in the guide.")],
         tabs={"Leads": ["Date", "Name", "Email", "Company", "Need", "Status", "Last contact", "Follow-ups", "Notes"]},
         spec=dict(pattern="each", rule=WEEKDAYS9, rule_name="Weekdays 9:00", tab="Leads",
                   settings="  offer: 'What you sell, in one line',\n  waitDays: 4,\n  maxFollowUps: 3,\n  tone: 'warm, short, helpful',\n",
                   pick="const cfg = $('Settings').first().json.config, day = 86400000, now = Date.now();\nreturn $input.all().filter(i => { const r = i.json; if (!r.Email) return false;\n  if (!['contacted', 'proposal sent'].includes(String(r.Status).toLowerCase())) return false;\n  const last = r['Last contact'] ? new Date(r['Last contact']).getTime() : 0;\n  return now - last > cfg.waitDays * day && (Number(r['Follow-ups']) || 0) < cfg.maxFollowUps; });",
                   system="`You write follow-up emails for ${cfg.businessName} (${cfg.offer}). Tone: ${cfg.tone}. Reference the lead's need and one useful next step. No pressure, no fake urgency; offer an easy way to say not now. Return JSON {subject, body (under 110 words)}.`",
                   user="JSON.stringify({ name: d.Name, company: d.Company, need: d.Need, notes: d.Notes, followUpNumber: (Number(d['Follow-ups']) || 0) + 1 })",
                   draft=("={{ $json.Email }}", "={{ $json.ai.subject }}", "={{ $json.ai.body }}"),
                   update=("Email", "{ Email: d.Email, 'Last contact': today, 'Follow-ups': (Number(d['Follow-ups']) || 0) + 1 }")),
         settings_desc="your offer, wait time, follow-up limit and tone", test="add two leads marked 'Contacted' with an old 'Last contact' date, run once and read the drafts",
         ongoing="Send or edit the drafts each morning; set Status to Won, Lost or Paused to stop follow-ups."),
    dict(slug="proposal-agent", name="Proposal Agent", cat="growth", price=69, badge=None, glyph="doc",
         role="Turns your discovery-call notes into a structured first-draft proposal in about a minute.",
         summary="Paste your notes after a discovery call and get a proposal draft with the client's goal in their own words, scope in and out, a week-by-week timeline, assumptions and a clear next step. It never sets a price — that stays with you.",
         skills=["Proposal writing", "Scoping", "Timelines"], tools=["n8n", "OpenAI", "Google Sheets", "Gmail"],
         jobs=[("Captures the goal", "Restates what the client wants in their words, so the proposal starts where they are."),
               ("Defines the scope", "In-scope, out-of-scope and assumptions — the three lists that prevent scope creep."),
               ("Plans the timeline", "Week-by-week milestones you can adjust before sending.")],
         run=[("16:40:03", "Discovery notes received — Brightline Dental (Growth package)", True), ("16:40:05", "Goal: fill weekday appointment gaps without more ad spend", True),
              ("16:40:07", "Scope: booking flow, reminders, recall campaign · 2 items out of scope", True), ("16:40:08", "Timeline drafted: 3 weeks, 3 milestones", True),
              ("16:40:09", "Logged to Proposals sheet", True), ("16:40:09", "Draft emailed to you — add price before sending", False)],
         sample=("Proposal excerpt", "GOAL\nFill weekday appointment gaps without increasing ad spend.\n\nIN SCOPE\n• Online booking flow on the existing site\n• SMS and email reminders 48h and 2h before visits\n• Six-month recall campaign for lapsed patients\n\nOUT OF SCOPE\n• Website redesign · Paid ads management\n\nTIMELINE\nWeek 1: access + booking flow · Week 2: reminders + test · Week 3: recall campaign + handover"),
         approvals=["Never sets prices — you add them", "Never promises results or time saved", "Drafts go to you, not the client"],
         faq=[("Can it use my proposal template?", "Yes — paste your section headings into Settings and it follows them."), ("What if my notes are messy?", "That's what it's for. It ignores small talk and flags anything unclear in the assumptions list.")],
         tabs={"Proposals": ["Date", "Client", "Package", "Title", "Summary", "Scope", "Timeline", "Status"]},
         spec=dict(pattern="form", title="New proposal", desc="Paste your discovery notes. The draft is emailed to you — you set scope and price.",
                   fields=[("Client", None, {"requiredField": True}), ("Package", "dropdown", {"fieldOptions": {"values": [{"option": "Starter"}, {"option": "Growth"}, {"option": "Scale"}]}}), ("Discovery notes", "textarea", {"requiredField": True})],
                   settings="  services: 'Your services and packages in two lines',\n  paymentTerms: '50% to start, 50% on handover',\n",
                   system="`You draft proposals for ${cfg.businessName}. Services: ${cfg.services}. Payment terms: ${cfg.paymentTerms}. Use only the discovery notes. Never set a price and never promise results. Return JSON {title, summary (client goal in their words), scope_in (array), scope_out (array), timeline (array of 'Week n: milestone'), assumptions (array), next_step}.`",
                   user="`Client: ${d.Client}\\nPackage: ${d.Package}\\n\\n${String(d['Discovery notes']).slice(0, 20000)}`",
                   out="{ Date: today, Client: d.Client, Package: d.Package || '', Title: ai.title || '', Summary: ai.summary || '', Scope: (ai.scope_in || []).join('; '), Timeline: (ai.timeline || []).join('; '), Status: 'Draft' }",
                   tab="Proposals", email=("=Proposal draft: {{ $json.Title }}", "={{ $json.Title }}\n\nGOAL\n{{ $json.Summary }}\n\nSCOPE\n{{ $json.Scope }}\n\nOUT OF SCOPE\n{{ ($json.__ai.scope_out || []).join('\\n') }}\n\nTIMELINE\n{{ $json.Timeline }}\n\nASSUMPTIONS\n{{ ($json.__ai.assumptions || []).join('\\n') }}\n\nNEXT STEP\n{{ $json.__ai.next_step }}\n\n(Add your price and terms before sending.)")),
         settings_desc="your services, packages and payment terms", test="paste notes from a real discovery call and check the scope against what the client asked for",
         ongoing="Run it after every discovery call; add the price and send within 24 hours."),
    dict(slug="partnership-outreach-agent", name="Partnership Outreach Agent", cat="growth", price=49, badge=None, glyph="handshake",
         role="Works through your partner list and drafts a personal first email for each new prospect.",
         summary="Add potential partners — agencies, creators, complementary products — to a sheet with one line on why they fit. Each weekday the agent drafts a short, personal first email for the new ones and marks them as drafted, so outreach keeps moving without becoming spam.",
         skills=["Partner outreach", "Personalisation", "List hygiene"], tools=["n8n", "OpenAI", "Google Sheets", "Gmail"],
         jobs=[("Reads why they fit", "Uses your one-line reason for each partner — that's what makes the email personal."),
               ("Drafts the first email", "Clear mutual benefit, one small ask, under 120 words."),
               ("Keeps the list tidy", "Marks each partner as drafted with the date, so nobody gets two first emails.")],
         run=[("10:00:00", "Daily check — 12 partners marked 'New'", True), ("10:00:02", "Drafted email to Juniper Studio (shared clients in e-commerce)", True),
              ("10:00:04", "Drafted emails to 4 more partners", True), ("10:00:05", "Marked 5 partners 'Drafted' · 7 left for tomorrow", True),
              ("10:00:05", "Daily limit reached (5)", True), ("10:00:05", "5 drafts waiting in Gmail for you", False)],
         sample=("First-email draft", "Subject: Shared clients, different jobs\n\nHi Maya — Juniper builds Shopify stores for exactly the brands we help with retention emails. A few of our clients have asked for store builders we trust. Would you be open to a 20-minute call to see if a referral swap makes sense? No pressure either way."),
         approvals=["Drafts only — you send", "Max drafts per day set by you", "Only partners you added — no scraping"],
         faq=[("How many emails a day?", "You set dailyLimit in Settings (default 5) to keep outreach personal."), ("Where do partners come from?", "From you — add them to the sheet with one line on why they fit. The agent never finds or scrapes contacts.")],
         tabs={"Partners": ["Name", "Company", "Email", "Website", "Why fit", "Status", "Last contact"]},
         spec=dict(pattern="each", rule={"interval": [{"field": "weeks", "triggerAtDay": [1, 2, 3, 4, 5], "triggerAtHour": 10}]}, rule_name="Weekdays 10:00", tab="Partners",
                   settings="  offer: 'What you do, in one line',\n  partnerValue: 'What a partner gets from working with you',\n  dailyLimit: 5,\n",
                   pick="const cfg = $('Settings').first().json.config;\nreturn $input.all().filter(i => i.json.Email && String(i.json.Status).toLowerCase() === 'new').slice(0, cfg.dailyLimit);",
                   system="`You write first partnership emails for ${cfg.businessName} (${cfg.offer}). What partners get: ${cfg.partnerValue}. Use the 'why fit' line to make it personal. One small ask, no hype, easy to decline. Return JSON {subject, body (under 120 words)}.`",
                   user="JSON.stringify({ name: d.Name, company: d.Company, website: d.Website, whyFit: d['Why fit'] })", temp=0.6,
                   draft=("={{ $json.Email }}", "={{ $json.ai.subject }}", "={{ $json.ai.body }}"),
                   update=("Email", "{ Email: d.Email, Status: 'Drafted', 'Last contact': today }")),
         settings_desc="what you do, what partners get and the daily limit", test="add three partners marked 'New' with a real 'Why fit' line and run once",
         ongoing="Add 5–10 partners a week; send drafts after a quick personal edit."),
    # =========================================================== CUSTOMER
    dict(slug="support-agent", name="Support Agent", cat="customer", price=89, badge="Popular", glyph="chat",
         role="Answers customers on your website from your own FAQ — and hands real problems to a person.",
         summary="A chat agent you add to your website with one snippet. It answers only from the FAQ sheet you control, says it's an AI assistant when asked, logs every conversation and emails your team the moment someone needs a human.",
         skills=["Customer support", "Handoff", "FAQ answers"], tools=["n8n", "OpenAI", "Google Sheets", "Gmail", "Any website"],
         jobs=[("Answers from your FAQ", "Only from the answers you wrote — never invented prices, policies or dates."),
               ("Hands off cleanly", "Complaints, refunds and anything unclear go to your team with the full conversation."),
               ("Shows you the gaps", "Every unanswered question is logged, so your FAQ gets better every week.")],
         run=[("11:21:40", "Visitor: “Can I change my plan mid-month?”", True), ("11:21:41", "Found answer in FAQ › Billing", True), ("11:21:42", "Replied: upgrades apply right away and are prorated", True),
              ("11:23:05", "Visitor: “I was charged twice.”", True), ("11:23:06", "Not in FAQ — billing issue → handoff", True), ("11:23:06", "Your team was emailed with the conversation", False)],
         sample=("Handoff email to your team", "Subject: Chat needs a person (session 8f2c)\n\nVisitor said: I was charged twice for December.\n\nAgent replied: I'm sorry about that — I've passed this to our billing team, who'll reply by email today. Could you share the email address on your account?"),
         approvals=["Says it's an AI assistant when asked", "Never offers refunds or discounts", "Hands off anything outside the FAQ"],
         faq=[("Will it make things up?", "It's instructed to answer only from your FAQ sheet and to hand off when the answer isn't there. You test it with 20 questions before going live."),
              ("Which websites does it work on?", "Any site where you can paste a script — WordPress, Webflow, Shopify, Wix or plain HTML.")],
         tabs={"FAQ": ["Question", "Answer", "Link"], "Conversations": ["Time", "Session", "Message", "Reply", "Handoff"]},
         spec=dict(pattern="chat", widget=True),
         settings_desc="company name, tone, opening hours and the handoff email", test="activate, paste the webhook URL into chat-widget.html and run the 20 test questions in this guide",
         ongoing="Read the Conversations tab weekly and add missing answers to the FAQ."),
    dict(slug="onboarding-agent", name="Onboarding Agent", cat="customer", price=59, badge=None, glyph="door",
         role="Welcomes every new customer with a personal email draft and builds their kickoff plan.",
         summary="When a new customer is added through the onboarding form, the agent writes a welcome email draft that reflects their goals, builds a kickoff agenda and a first-30-days checklist, and logs the customer in your sheet — so every client starts the same professional way.",
         skills=["Client onboarding", "Kickoff planning", "Welcome emails"], tools=["n8n", "OpenAI", "Google Sheets", "Gmail"],
         jobs=[("Writes the welcome", "A warm, specific welcome draft that mentions their goals — waiting in Gmail."),
               ("Plans the kickoff", "An agenda for the first call and a 30-day checklist you can paste into your PM tool."),
               ("Logs the customer", "Every new customer in one sheet with plan, goals and status.")],
         run=[("08:31:10", "New customer: Lumen Coffee (Growth plan)", True), ("08:31:12", "Goals: launch online store, wholesale orders", True), ("08:31:14", "Welcome email drafted for Priya", True),
              ("08:31:15", "Kickoff agenda: 6 items · 30-day checklist: 9 items", True), ("08:31:16", "Logged to Customers sheet", True), ("08:31:16", "Welcome draft waiting in Gmail", False)],
         sample=("Welcome email draft", "Subject: Welcome to the team, Priya\n\nHi Priya — we're glad Lumen Coffee is on board. You mentioned two goals: getting the online store live and making wholesale orders easier. Our kickoff call will start there. Before then, could you share access to your current store admin? Here's a link to book the kickoff: [link]"),
         approvals=["Welcome emails are drafts — you send", "Access requests follow least-privilege", "No promises about results in the welcome"],
         faq=[("Can it create tasks in Asana or ClickUp?", "The kit emails you the checklist and logs it to Sheets. Adding an Asana, ClickUp or Notion node is a small change shown in the guide."),
              ("Who fills the form?", "You or your team, right after a contract is signed — or connect your CRM's 'deal won' trigger instead.")],
         tabs={"Customers": ["Date", "Name", "Email", "Company", "Plan", "Goals", "Status"]},
         spec=dict(pattern="form", title="New customer", desc="Fill this right after the contract is signed.",
                   fields=[("Name", None, {"requiredField": True}), ("Email", "email", {"requiredField": True}), ("Company", None, {"requiredField": True}),
                           ("Plan", "dropdown", {"fieldOptions": {"values": [{"option": "Starter"}, {"option": "Growth"}, {"option": "Scale"}]}}), ("Goals", "textarea", {"requiredField": True})],
                   settings="  responseTime: 'within one business day',\n  kickoffLink: 'https://your-booking-link',\n",
                   system="`You onboard new customers for ${cfg.businessName}. Response time: ${cfg.responseTime}. Kickoff booking link: ${cfg.kickoffLink}. Return JSON {welcome_subject, welcome_body (under 140 words, warm, mention their goals, include the kickoff link, no promises about results), kickoff_agenda (array), checklist_30_days (array)}.`",
                   user="JSON.stringify({ name: d.Name, company: d.Company, plan: d.Plan, goals: d.Goals })",
                   out="{ Date: today, Name: d.Name, Email: d.Email, Company: d.Company, Plan: d.Plan || '', Goals: d.Goals, Status: 'Onboarding' }",
                   tab="Customers", draft=("={{ $json.Email }}", "={{ $json.__ai.welcome_subject }}", "={{ $json.__ai.welcome_body }}"),
                   email=("=Kickoff plan: {{ $json.Company }}", "=KICKOFF AGENDA\n- {{ ($json.__ai.kickoff_agenda || []).join('\\n- ') }}\n\nFIRST 30 DAYS\n- {{ ($json.__ai.checklist_30_days || []).join('\\n- ') }}\n\nThe welcome email is waiting in your Gmail drafts.")),
         settings_desc="your response time and kickoff booking link", test="add yourself as a test customer and read the welcome draft and kickoff plan",
         ongoing="Fill the form for every new customer the day they sign."),
    dict(slug="churn-watch-agent", name="Churn Watch Agent", cat="customer", price=69, badge=None, glyph="pulse",
         role="Spots customers who are drifting away and drafts a genuine check-in before they cancel.",
         summary="Every Monday it reviews your customer sheet for warning signs — no activity for a while, a spike in support tickets — rates the risk and writes a short, human check-in for each customer at risk. You decide who gets one.",
         skills=["Retention", "Risk scoring", "Check-in emails"], tools=["n8n", "OpenAI", "Google Sheets", "Gmail"],
         jobs=[("Watches the signals", "Days since last activity and recent tickets — from the sheet you already keep."),
               ("Rates the risk", "Low, medium or high, with a one-line reason you can check."),
               ("Drafts the check-in", "A short note that offers help, not a discount — waiting in Gmail.")],
         run=[("08:00:00", "Weekly check — 186 active customers", True), ("08:00:03", "9 customers inactive 14+ days · 2 with 3+ tickets", True), ("08:00:05", "Rated risk: 3 high, 5 medium, 3 low", True),
              ("08:00:07", "Drafted check-ins for the 8 high/medium accounts", True), ("08:00:08", "Updated Risk and Checked columns", True), ("08:00:08", "8 check-in drafts waiting for you", False)],
         sample=("Check-in draft", "Subject: Quick check-in\n\nHi Tom — I noticed the team hasn't logged in for a couple of weeks, and the last ticket was about exports. If exports are still getting in the way, I'd be happy to walk through a faster setup in 15 minutes. And if your needs have changed, tell me — that's useful too."),
         approvals=["Check-ins are drafts — you choose who gets one", "Never offers discounts on its own", "Risk reasons always shown"],
         faq=[("Where does the data come from?", "A customer sheet with last-active date and ticket count — export it from your app, Stripe or helpdesk, or connect those nodes directly."),
              ("Is the risk score a prediction?", "It's a simple, explainable rating from your signals — a prompt to look, not a forecast.")],
         tabs={"Customers": ["Customer", "Email", "Plan", "Last active", "Tickets (30d)", "Notes", "Risk", "Checked"]},
         spec=dict(pattern="each", rule={"interval": [{"field": "weeks", "triggerAtDay": [1], "triggerAtHour": 8}]}, rule_name="Mondays 8:00", tab="Customers",
                   settings="  inactiveDays: 14,\n  ticketThreshold: 3,\n  tone: 'warm, helpful, no pressure',\n",
                   pick="const cfg = $('Settings').first().json.config, day = 86400000, now = Date.now(), today = new Date().toISOString().slice(0, 10);\nreturn $input.all().filter(i => { const r = i.json; if (!r.Email || String(r.Checked).slice(0, 10) === today) return false;\n  const last = r['Last active'] ? new Date(r['Last active']).getTime() : 0;\n  return now - last > cfg.inactiveDays * day || (Number(r['Tickets (30d)']) || 0) >= cfg.ticketThreshold; });",
                   system="`You help ${cfg.businessName} keep customers. Rate churn risk from the signals given and write a short check-in. Tone: ${cfg.tone}. Offer help, never a discount. Return JSON {risk ('low'|'medium'|'high'), reason (1 line), subject, body (under 90 words)}.`",
                   user="JSON.stringify({ customer: d.Customer, plan: d.Plan, lastActive: d['Last active'], tickets30d: d['Tickets (30d)'], notes: d.Notes })",
                   draft=("={{ $json.Email }}", "={{ $json.ai.subject }}", "={{ $json.ai.body }}"),
                   update=("Email", "{ Email: d.Email, Risk: (d.ai.risk || '') + ' — ' + (d.ai.reason || ''), Checked: today }")),
         settings_desc="inactive days, ticket threshold and tone", test="add three test customers with old 'Last active' dates and run once",
         ongoing="Review drafts Monday morning; send to the accounts that matter."),
    dict(slug="review-response-agent", name="Review Response Agent", cat="customer", price=39, badge=None, glyph="star",
         role="Writes thoughtful replies to customer reviews and flags the ones that need you.",
         summary="Paste a review and get a reply that mentions something specific the customer said — warm for praise, calm and accountable for complaints. Low ratings and anything sensitive are sent to you straight away.",
         skills=["Review replies", "Reputation", "Escalation"], tools=["n8n", "OpenAI", "Google Sheets", "Gmail"],
         jobs=[("Replies specifically", "Mentions one real detail from the review — never a generic 'thanks for your feedback'."),
               ("Handles complaints calmly", "Apologises, no excuses, invites a private conversation."),
               ("Escalates what matters", "1–2 star reviews and sensitive issues reach you immediately.")],
         run=[("13:05:20", "New review: 2★ on Google — “late delivery, cold food”", True), ("13:05:21", "Issue: delivery time · sentiment negative", True), ("13:05:22", "Drafted a calm reply inviting a private message", True),
              ("13:05:23", "Logged to Reviews sheet", True), ("13:05:23", "2★ → flagged for your attention", True), ("13:05:23", "Reply waiting for your approval", False)],
         sample=("Reply to a 2★ review", "Hi Marco — you're right, an hour's wait and cold food isn't the experience we want for anyone. We're looking at what happened with Friday's delivery. Could you message us your order number? We'd like to make this right. — The team at Basil & Co."),
         approvals=["Replies are posted by you", "Never offers refunds or freebies in public", "Low ratings always reach a person"],
         faq=[("Can it post replies automatically?", "We deliberately keep posting manual — reviews are public and personal. The kit drafts; you post."), ("Which platforms?", "Any — Google, Facebook, Trustpilot, app stores. Paste the review into the form.")],
         tabs={"Reviews": ["Date", "Platform", "Rating", "Customer", "Review", "Reply", "Issue", "Status"]},
         spec=dict(pattern="form", title="Reply to a review", desc="Paste the review exactly as written.",
                   fields=[("Platform", "dropdown", {"fieldOptions": {"values": [{"option": "Google"}, {"option": "Facebook"}, {"option": "Trustpilot"}, {"option": "App store"}, {"option": "Other"}]}}),
                           ("Rating", "dropdown", {"fieldOptions": {"values": [{"option": "5"}, {"option": "4"}, {"option": "3"}, {"option": "2"}, {"option": "1"}]}}), ("Customer name", None), ("Review text", "textarea", {"requiredField": True})],
                   settings="  tone: 'Warm, specific, professional',\n  signOff: '— The team',\n",
                   system="`You reply to customer reviews for ${cfg.businessName}. Tone: ${cfg.tone}. Mention one specific thing the customer said. For complaints: apologise, no excuses, invite them to message privately. Never offer refunds or discounts. Sign off: ${cfg.signOff}. Return JSON {reply (under 80 words), issue (short or empty), needs_owner (boolean)}.`",
                   user="JSON.stringify({ rating: d.Rating, name: d['Customer name'], review: d['Review text'] })",
                   out="{ Date: today, Platform: d.Platform || '', Rating: d.Rating || '', Customer: d['Customer name'] || '', Review: d['Review text'], Reply: ai.reply || '', Issue: ai.issue || '', Status: 'Draft' }",
                   tab="Reviews", alert=("!!ai.needs_owner || Number(d.Rating) <= 2", "=Review needs you: {{ $json.Rating }}★ on {{ $json.Platform }}", "={{ $json.Review }}\n\nIssue: {{ $json.Issue }}\n\nSuggested reply:\n{{ $json.Reply }}")),
         settings_desc="your tone and sign-off", test="paste a 5★, a 3★ and a 1★ review and check each reply",
         ongoing="Reply within a day; fix the issue behind every flagged review."),
    dict(slug="feedback-insights-agent", name="Feedback Insights Agent", cat="customer", price=49, badge=None, glyph="bars",
         role="Tags every piece of customer feedback by theme and sentiment, and sends you the weekly picture.",
         summary="Drop survey answers, reviews and support notes into one sheet. Every Friday the agent tags each new item with a theme, sentiment and one-line summary, writes the tags back, and emails you the top themes with real, anonymous quotes.",
         skills=["Feedback tagging", "Theme analysis", "Weekly digest"], tools=["n8n", "OpenAI", "Google Sheets", "Gmail"],
         jobs=[("Tags every item", "Theme, sentiment and a one-line summary written back to your sheet."),
               ("Finds the patterns", "Top themes with counts, so you fix what most people mention."),
               ("Quotes real customers", "Two short, exact, anonymous quotes per theme — no paraphrased invented feedback.")],
         run=[("16:00:00", "Weekly run — 64 new feedback items", True), ("16:00:04", "Tagged 64 items across 6 themes", True), ("16:00:05", "Top theme: Onboarding (19) · mostly negative", True),
              ("16:00:06", "Wrote tags back to Feedback sheet", True), ("16:00:07", "Picked 2 exact quotes per theme", True), ("16:00:07", "Weekly digest sent to you", False)],
         sample=("Weekly digest excerpt", "Onboarding (19)\n  “Setup was fine until I had to connect my calendar.”\n  “Took me three tries to invite my team.”\n\nPricing (11)\n  “Annual plan should show the monthly price.”"),
         approvals=["Quotes are exact and anonymous", "Counts come from your sheet", "Nothing is sent to customers"],
         faq=[("Can I set my own themes?", "Yes — list them in Settings. The agent uses only those plus 'Other'."), ("How many items per run?", "Up to 150 new rows per run by default; raise it if you need to.")],
         tabs={"Feedback": ["ID", "Date", "Source", "Text", "Theme", "Sentiment", "Summary", "Tagged"]},
         spec=dict(pattern="feedback"),
         settings_desc="your product themes", test="paste 20 real feedback items, run once and check the tags",
         ongoing="Turn the top theme into one fix or one FAQ entry each week."),
    # =========================================================== MARKETING
    dict(slug="content-agent", name="Content Agent", cat="mkt", price=59, badge=None, glyph="pen",
         role="Turns one long piece into a LinkedIn post, an X thread, a newsletter blurb and five hooks — in your voice.",
         summary="Give it an article, podcast transcript or webinar notes and it returns channel-ready drafts that sound like you — trained on two of your real posts and a list of words you never use. Drafts land in a content sheet and your inbox.",
         skills=["Repurposing", "Voice matching", "Hooks"], tools=["n8n", "OpenAI", "Google Sheets", "Gmail"],
         jobs=[("Learns your voice", "Uses two of your best posts and your banned-words list."),
               ("Writes per channel", "LinkedIn post, 5–7 post thread, newsletter blurb and five hooks."),
               ("Sticks to the facts", "Uses only what's in the source — no invented stats or quotes.")],
         run=[("15:12:01", "Source: “Why we killed our free plan” (2,340 words)", True), ("15:12:06", "LinkedIn post drafted (1,180 chars)", True), ("15:12:08", "X thread drafted (6 posts)", True),
              ("15:12:09", "Newsletter blurb + 5 hooks drafted", True), ("15:12:10", "Saved to Content sheet as 'Draft'", True), ("15:12:10", "Drafts emailed to you for editing", False)],
         sample=("LinkedIn draft (opening)", "We killed our free plan last spring. Signups dropped 40% in the first month.\n\nRevenue went up.\n\nHere's what we didn't expect: the people who stayed asked better questions, churned less and told their friends. Three things we'd do the same again…"),
         approvals=["Every draft is edited before posting", "Facts come only from your source", "Guests and sources get credited"],
         faq=[("Will it sound like AI?", "Less than most, because it learns from your own posts and avoids your banned words — but always give it a final edit."), ("Can it post for me?", "It drafts. Connect Buffer or LinkedIn later if you want scheduling — the guide shows where.")],
         tabs={"Content": ["Date", "Title", "LinkedIn post", "X thread", "Newsletter blurb", "Hooks", "Status"]},
         spec=dict(pattern="form", title="Repurpose a piece", desc="Paste an article, transcript or notes.",
                   fields=[("Title", None, {"requiredField": True}), ("Source text", "textarea", {"requiredField": True}), ("Audience", None)],
                   settings="  voice: 'Plain, specific, short sentences.',\n  examples: 'Paste two of your best posts here',\n  banned: 'game-changer, unlock, delve, revolutionize',\n",
                   system="`Repurpose content for ${cfg.businessName}. Voice: ${cfg.voice}. Example posts: ${cfg.examples}. Never use: ${cfg.banned}. Return JSON {linkedin_post (≤1300 chars), x_thread (array of 5-7 posts), newsletter_blurb (≤120 words), hooks (array of 5)}. Facts from the source only.`",
                   user="`Audience: ${d.Audience || 'general'}\\nTitle: ${d.Title}\\n\\n${String(d['Source text']).slice(0, 50000)}`", temp=0.7,
                   out="{ Date: today, Title: d.Title, 'LinkedIn post': ai.linkedin_post || '', 'X thread': (ai.x_thread || []).join('\\n\\n'), 'Newsletter blurb': ai.newsletter_blurb || '', Hooks: (ai.hooks || []).join('\\n'), Status: 'Draft' }",
                   tab="Content", email=("=Drafts ready: {{ $json.Title }}", "=LINKEDIN\n{{ $json['LinkedIn post'] }}\n\nX THREAD\n{{ $json['X thread'] }}\n\nNEWSLETTER\n{{ $json['Newsletter blurb'] }}\n\nHOOKS\n{{ $json.Hooks }}")),
         settings_desc="your voice, two example posts and banned words", test="submit one of your best past articles and compare the drafts with your real voice",
         ongoing="Run every long piece through it; mark drafts 'Posted' in the sheet."),
    dict(slug="seo-brief-agent", name="SEO Brief Agent", cat="mkt", price=49, badge=None, glyph="compass",
         role="Turns a keyword into a content brief your writers can actually use — angle, outline, questions and sources.",
         summary="Enter a keyword, the search intent and what current results miss. The agent returns title options, an angle, an H2/H3 outline, the questions a reader needs answered and the facts that need a source — saved to your briefs sheet.",
         skills=["SEO briefs", "Outlining", "Search intent"], tools=["n8n", "OpenAI", "Google Sheets", "Gmail"],
         jobs=[("Finds the angle", "Builds on what current results miss, so the piece is worth ranking."),
               ("Outlines the piece", "H2/H3 structure plus eight questions the article must answer."),
               ("Lists sources needed", "Every statistic flagged for a real source — no invented numbers.")],
         run=[("10:40:12", "Keyword: “employee onboarding checklist” (informational)", True), ("10:40:15", "Angle: a checklist by week, not by department", True), ("10:40:16", "Outline: 7 H2s, 12 H3s", True),
              ("10:40:17", "8 reader questions · 4 facts need sources", True), ("10:40:18", "Saved to Briefs sheet", True), ("10:40:18", "Brief emailed to you", False)],
         sample=("Brief excerpt", "ANGLE\nMost checklists are organised by department. Organise by week instead — it's how a manager actually runs onboarding.\n\nOUTLINE\nH2 Before day one · H2 Week 1 · H2 Weeks 2–4 · H2 Day 30–90 · H2 Remote differences · H2 Printable checklist\n\nSOURCES NEEDED\n• Retention impact of structured onboarding"),
         approvals=["No invented statistics", "Written for readers first", "You choose the final angle"],
         faq=[("Does it check rankings?", "No — it works from your notes on current results. Pair it with your keyword tool or Search Console."), ("Can it write the article too?", "It's built for briefs. Use the brief with a writer — human or AI — and keep an expert edit.")],
         tabs={"Briefs": ["Date", "Keyword", "Intent", "Angle", "Outline", "Questions", "Sources needed", "Status"]},
         spec=dict(pattern="form", title="New SEO brief", desc="One keyword per brief. Add what the top results miss.",
                   fields=[("Keyword", None, {"requiredField": True}), ("Search intent", "dropdown", {"fieldOptions": {"values": [{"option": "Informational"}, {"option": "Commercial"}, {"option": "Transactional"}]}}),
                           ("Audience", None), ("What current results miss", "textarea")],
                   settings="  site: 'yourdomain.com — what you sell',\n  pages: 'Key pages to link to',\n",
                   system="`You write SEO content briefs for ${cfg.site}. Link to: ${cfg.pages}. No invented statistics — list facts that need a source. Return JSON {title_options (3), angle, outline (array of H2/H3 lines), questions (8), sources_needed (array), internal_links (array)}.`",
                   user="JSON.stringify({ keyword: d.Keyword, intent: d['Search intent'], audience: d.Audience, gaps: d['What current results miss'] })",
                   out="{ Date: today, Keyword: d.Keyword, Intent: d['Search intent'] || '', Angle: ai.angle || '', Outline: (ai.outline || []).join('\\n'), Questions: (ai.questions || []).join('\\n'), 'Sources needed': (ai.sources_needed || []).join('\\n'), Status: 'Brief' }",
                   tab="Briefs", email=("=SEO brief: {{ $json.Keyword }}", "=TITLES\n- {{ ($json.__ai.title_options || []).join('\\n- ') }}\n\nANGLE\n{{ $json.Angle }}\n\nOUTLINE\n{{ $json.Outline }}\n\nANSWER THESE\n{{ $json.Questions }}\n\nSOURCES NEEDED\n{{ $json['Sources needed'] }}")),
         settings_desc="your site, what you sell and pages to link to", test="brief a keyword you already rank for and compare with your existing page",
         ongoing="Brief one keyword a week; publish with real examples and sources."),
    dict(slug="competitor-watch-agent", name="Competitor Watch Agent", cat="mkt", price=49, badge=None, glyph="binoculars",
         role="Reads your competitors' news and blog feeds and tells you every Friday what changed and why it matters.",
         summary="Point it at the RSS feeds of competitors or industry sources. Every Friday it reads the latest items and sends a short digest: what each one says, why it matters to you, and two or three moves worth considering — with every link kept intact.",
         skills=["Market watch", "Summaries", "Strategy prompts"], tools=["n8n", "OpenAI", "RSS", "Gmail"],
         jobs=[("Reads the feeds", "The latest items from the sources you choose — blogs, changelogs, newsrooms."),
               ("Explains what matters", "One line on what changed and one on why it matters to your business."),
               ("Suggests moves", "Two or three things worth considering — you decide what to do.")],
         run=[("09:00:00", "Weekly run — reading competitor feed", True), ("09:00:02", "10 new items since last Friday", True), ("09:00:05", "Summarised: 1 pricing change, 2 feature launches", True),
              ("09:00:06", "Kept all source links", True), ("09:00:07", "3 moves to consider", True), ("09:00:07", "Digest emailed to you", False)],
         sample=("Digest excerpt", "• New “Team” plan at $49/month\n  Why it matters: it undercuts our Growth plan for teams of 3–5.\n  [link]\n\nMoves to consider\n1. Show per-seat cost on the pricing page\n2. Publish a short comparison for teams of 3–5"),
         approvals=["Only feeds you choose", "Links kept exactly as published", "Suggestions, not decisions"],
         faq=[("What if a competitor has no RSS feed?", "Most blogs and changelogs do (/feed or /rss). For others, use a free RSS generator or swap in n8n's HTTP node."), ("Can it watch several competitors?", "Yes — duplicate the feed node or merge feeds; the guide shows both.")],
         tabs={},
         spec=dict(pattern="rss", rule={"interval": [{"field": "weeks", "triggerAtDay": [5], "triggerAtHour": 9}]}, rule_name="Fridays 9:00",
                   settings="  feedUrl: 'https://competitor.com/blog/feed',\n  us: 'What we sell and to whom, in one line',\n",
                   system="`You write a weekly competitor digest for ${cfg.businessName} (${cfg.us}). Use only these items; keep each link exactly. Return JSON {subject, intro (2 lines), items (array of {title, what_changed, why_it_matters, link}), moves (2-3 suggestions)}.`",
                   subject="=Competitor watch: {{ $json.ai.subject }}",
                   body="={{ $json.ai.intro }}\n\n{{ ($json.ai.items || []).map(x => '• ' + x.title + '\\n  ' + x.what_changed + '\\n  Why it matters: ' + x.why_it_matters + '\\n  ' + x.link).join('\\n\\n') }}\n\nMOVES TO CONSIDER\n- {{ ($json.ai.moves || []).join('\\n- ') }}"),
         settings_desc="the competitor or industry RSS feed and a line on what you sell", test="point it at a competitor feed you already read and check every link",
         ongoing="Read it Friday; turn one insight into an action for next week."),
    dict(slug="social-calendar-agent", name="Social Calendar Agent", cat="mkt", price=49, badge=None, glyph="calendar",
         role="Writes captions for every post you mark Ready in your content calendar — per platform, in your voice.",
         summary="Plan topics in a content calendar sheet. Each morning the agent writes captions and hashtags for rows marked Ready, tuned to the platform, and moves them to Review — so you approve a week of posts in ten minutes.",
         skills=["Captions", "Platform tone", "Hashtags"], tools=["n8n", "OpenAI", "Google Sheets"],
         jobs=[("Reads your calendar", "Picks up rows marked Ready with platform, topic and notes."),
               ("Writes per platform", "LinkedIn, Instagram or X — different lengths and tone for each."),
               ("Queues for review", "Moves each row to Review so nothing posts without your OK.")],
         run=[("10:00:00", "Daily run — 5 calendar rows marked 'Ready'", True), ("10:00:03", "LinkedIn caption: customer story (Thu)", True), ("10:00:05", "Instagram captions for 3 product posts", True),
              ("10:00:06", "X post: launch teaser (Fri)", True), ("10:00:07", "Moved 5 rows to 'Review'", True), ("10:00:07", "Ready for your approval in the sheet", False)],
         sample=("LinkedIn caption", "Six months ago, Halden's ops team spent Monday mornings rebuilding the same dispatch report.\n\nNow it's in their inbox at 8:00 — and Monday is for fixing routes, not spreadsheets.\n\nWhat's the one report your team rebuilds every week?"),
         approvals=["Nothing posts without your OK", "Images are yours to choose", "No fake claims or urgency"],
         faq=[("Does it schedule posts?", "It writes and queues captions in the sheet. Connect Buffer or Meta Business Suite to schedule — the guide shows how."), ("Can it write in other languages?", "Yes — set the language in Settings.")],
         tabs={"Calendar": ["ID", "Date", "Platform", "Topic", "Notes", "Status", "Caption", "Hashtags"]},
         spec=dict(pattern="each", rule={"interval": [{"triggerAtHour": 10}]}, rule_name="Daily 10:00", tab="Calendar",
                   settings="  voice: 'Clear, specific, a little dry',\n  cta: 'Link in bio',\n  language: 'English',\n",
                   pick="return $input.all().filter(i => i.json.ID && String(i.json.Status).toLowerCase() === 'ready');",
                   system="`Write a social caption for ${cfg.businessName} in ${cfg.language}. Voice: ${cfg.voice}. Call to action: ${cfg.cta}. Fit the platform: LinkedIn up to 900 characters, Instagram up to 120 words, X under 270 characters. No fake claims or urgency. Return JSON {caption, hashtags (3-5, relevant; none for LinkedIn if not useful)}.`",
                   user="JSON.stringify({ platform: d.Platform, topic: d.Topic, notes: d.Notes })", temp=0.7,
                   update=("ID", "{ ID: d.ID, Caption: d.ai.caption || '', Hashtags: (d.ai.hashtags || []).join(' '), Status: 'Review' }")),
         settings_desc="your voice, call to action and language", test="mark two calendar rows 'Ready', run once and read the captions",
         ongoing="Plan topics weekly; approve captions and schedule them in your tool."),
    # =========================================================== OPERATIONS
    dict(slug="inbox-agent", name="Inbox Agent", cat="ops", price=59, badge=None, glyph="inbox",
         role="Sorts every new email, summarises it and leaves a reply draft in the thread — nothing is sent.",
         summary="Watches your Gmail inbox, labels each new email (client, lead, invoice, urgent…), sets a priority, writes a one-line summary to a log and leaves a reply draft in the thread when one is needed. You open Gmail to a sorted inbox with replies half-written.",
         skills=["Email triage", "Summaries", "Reply drafts"], tools=["n8n", "OpenAI", "Gmail", "Google Sheets"],
         jobs=[("Labels and prioritises", "Your labels and VIP senders — priority 1 to 3 for every email."),
               ("Summarises", "One line per email in a log, so you can scan the day in a minute."),
               ("Drafts replies", "In your tone, inside the thread — never promising dates, prices or refunds.")],
         run=[("07:58:12", "New email from billing@acme.co — “Invoice #2291 question”", True), ("07:58:13", "Label: Invoice · Priority 2", True), ("07:58:14", "Summary: asks to split payment into two", True),
              ("07:58:15", "Reply drafted in the thread", True), ("07:58:15", "Logged to Inbox sheet", True), ("07:58:15", "Draft waiting in Gmail — you send", False)],
         sample=("Reply draft in the thread", "Hi Jordan — thanks for checking. Let me confirm internally whether we can split invoice #2291 into two payments and I'll come back to you by end of day tomorrow with the details."),
         approvals=["Drafts only — you press send", "Never promises dates, prices or refunds", "Sensitive senders can be excluded"],
         faq=[("Does it read my whole inbox?", "Only new emails as they arrive, from the moment you activate it."), ("Will it label in Gmail?", "The kit logs labels to a sheet and drafts replies. Adding Gmail label actions is one node — shown in the guide.")],
         tabs={"Inbox": ["Date", "From", "Subject", "Label", "Priority", "Summary", "Needs reply"]},
         spec=dict(pattern="gmail"),
         settings_desc="your labels, VIP senders and tone", test="send yourself five different test emails and check labels, summaries and drafts",
         ongoing="Start each day with the drafts; scan the Inbox sheet weekly for wrong labels."),
    dict(slug="meeting-notes-agent", name="Meeting Notes Agent", cat="ops", price=49, badge=None, glyph="notes",
         role="Turns a meeting transcript into decisions, owners and deadlines — in your task sheet within a minute.",
         summary="Paste a transcript from Zoom, Meet or any recorder. The agent writes a five-line summary, lists the decisions and creates one task per action item with an owner and due date — using 'not set' instead of inventing anything.",
         skills=["Meeting summaries", "Action items", "Task capture"], tools=["n8n", "OpenAI", "Google Sheets", "Gmail"],
         jobs=[("Summarises", "Five lines on what happened, emailed to you."),
               ("Captures decisions", "What was agreed, in plain words."),
               ("Creates tasks", "One row per action item with owner and due date — never invented.")],
         run=[("17:02:40", "Transcript received — “Q1 launch sync” (41 min)", True), ("17:02:46", "Summary written (5 lines)", True), ("17:02:47", "3 decisions captured", True),
              ("17:02:48", "7 tasks · 2 without a due date ('not set')", True), ("17:02:49", "Tasks added to sheet", True), ("17:02:49", "Summary emailed to you", False)],
         sample=("Tasks from the transcript", "• Finalise pricing page copy — Ayesha — Fri 10 Jan\n• Send beta invite list — Omar — not set\n• Book launch webinar slot — Priya — Wed 15 Jan"),
         approvals=["Owners must be named in the transcript", "'Not set' instead of guessed dates", "Keep confidential meetings out"],
         faq=[("Which recorders work?", "Any that gives you text — Zoom, Google Meet, Otter, Fireflies, or a phone recording transcribed."), ("Can tasks go to Asana or Notion?", "Yes — replace the Sheets node with Asana, ClickUp or Notion; the guide shows where.")],
         tabs={"Tasks": ["Meeting", "Date", "Task", "Owner", "Due", "Status"]},
         spec=dict(pattern="meeting"),
         settings_desc="your team list (names and emails)", test="paste a real transcript and check owners and dates against your memory",
         ongoing="Run it after every meeting; owners confirm their tasks."),
    dict(slug="weekly-report-agent", name="Weekly Report Agent", cat="ops", price=49, badge=None, glyph="report",
         role="Every Monday, explains last week's numbers in plain English — straight from your metrics sheet.",
         summary="Keep one row per week of the numbers that matter. Every Monday at 8:00 the agent reads the last six weeks and emails your team a headline, three wins, three risks and three actions — quoting numbers exactly, never inventing them.",
         skills=["Reporting", "Trend notes", "Team updates"], tools=["n8n", "OpenAI", "Google Sheets", "Gmail"],
         jobs=[("Reads your numbers", "The last six weeks from your metrics sheet — nothing else."),
               ("Explains the change", "Week-over-week movement in plain English."),
               ("Suggests focus", "Three wins, three risks and three actions for the week.")],
         run=[("08:00:00", "Monday run — reading Metrics sheet", True), ("08:00:01", "6 weeks loaded · 7 metrics", True), ("08:00:04", "Headline: revenue up, conversion down", True),
              ("08:00:05", "3 wins · 3 risks · 3 actions", True), ("08:00:06", "Numbers checked against the sheet", True), ("08:00:06", "Report emailed to the team", False)],
         sample=("Report excerpt", "Revenue up 8% week over week ($19,950 vs $18,400), but conversion slipped from 16.6% to 15.1%.\n\nRISKS\n- Leads up 9% while conversion fell — check lead quality from the new campaign\n- Support tickets back above 40"),
         approvals=["Numbers quoted exactly from your sheet", "No forecasts or invented figures", "Team-only recipients"],
         faq=[("Where do the numbers come from?", "Your Metrics sheet — fill it by hand, or point other n8n workflows at it."), ("Can it read Stripe or Shopify directly?", "Yes — add their n8n nodes before the AI step; the guide shows the pattern.")],
         tabs={"Metrics": ["Week", "Revenue", "Orders", "New customers", "Leads", "Conversion %", "Support tickets", "Notes"]},
         spec=dict(pattern="digest", rule={"interval": [{"field": "weeks", "triggerAtDay": [1], "triggerAtHour": 8}]}, rule_name="Mondays 8:00", tab="Metrics",
                   settings="  recipients: 'you@example.com, team@example.com',\n  focus: 'Revenue, conversion, new customers',\n",
                   rows="$input.all().map(i => i.json).filter(r => r.Week).slice(-6)",
                   system="`You write a weekly report for ${cfg.businessName}. Focus: ${cfg.focus}. Quote numbers exactly as given; the only calculation allowed is week-over-week change. Return JSON {headline, wins (3), risks (3), actions (3)}.`",
                   subject="=Weekly report: {{ $json.ai.headline }}",
                   body="={{ $json.ai.headline }}\n\nWINS\n- {{ ($json.ai.wins || []).join('\\n- ') }}\n\nRISKS\n- {{ ($json.ai.risks || []).join('\\n- ') }}\n\nTHIS WEEK\n- {{ ($json.ai.actions || []).join('\\n- ') }}"),
         settings_desc="recipients and the metrics that matter most", test="run it on last month's rows and check every number against the sheet",
         ongoing="Add a row per week and read the report Monday."),
    # =========================================================== FINANCE & PEOPLE
    dict(slug="invoice-agent", name="Invoice Agent", cat="fin", price=59, badge=None, glyph="receipt",
         role="Finds overdue invoices every weekday and writes polite reminders that get firmer over time.",
         summary="Each weekday it checks your invoice list for anything unpaid and past due, writes a reminder that fits how late it is — friendly at a week, firmer at a month, never rude — and leaves it in Gmail with your payment link. Nobody gets two reminders in a week.",
         skills=["Collections", "Reminders", "Tone escalation"], tools=["n8n", "OpenAI", "Google Sheets", "Gmail"],
         jobs=[("Finds what's overdue", "Unpaid, past due and not reminded in the last seven days."),
               ("Writes the right reminder", "Tone changes with days overdue; always offers help."),
               ("Keeps the record", "Updates the reminder date and count on every invoice.")],
         run=[("09:00:00", "Weekday check — 31 open invoices", True), ("09:00:02", "2 overdue: INV-1042 (12 days), INV-1047 (34 days)", True), ("09:00:04", "Friendly reminder for INV-1042", True),
              ("09:00:05", "Firmer reminder for INV-1047, with payment link", True), ("09:00:06", "Updated reminder dates", True), ("09:00:06", "2 drafts waiting in Gmail", False)],
         sample=("Reminder draft (34 days overdue)", "Subject: Invoice INV-1047 — now 34 days overdue\n\nHi Sam — invoice INV-1047 for $1,200 was due on 20 November and is now 34 days overdue. You can pay here: [payment link].\n\nIf something is holding this up — a missing PO, a question about the work — reply and we'll sort it out quickly."),
         approvals=["Reminders are drafts — you send", "Max one reminder per invoice per week", "Never threatening, always offers help"],
         faq=[("Does it work with QuickBooks, Xero or Stripe?", "The kit reads a Google Sheet. Swap in the QuickBooks, Xero or Stripe node to read invoices directly — shown in the guide."), ("Can it send automatically?", "We keep reminders as drafts so a person checks every one.")],
         tabs={"Invoices": ["Invoice #", "Client", "Email", "Amount", "Currency", "Due date", "Status", "Last reminder", "Reminders sent"]},
         spec=dict(pattern="each", rule=WEEKDAYS9, rule_name="Weekdays 9:00", tab="Invoices",
                   settings="  paymentLink: 'https://your-payment-link',\n  tone: 'friendly',\n",
                   pick="const day = 86400000, now = Date.now();\nreturn $input.all().filter(i => { const r = i.json; if (!r['Invoice #'] || String(r.Status).toLowerCase() === 'paid') return false;\n  const due = new Date(r['Due date']).getTime(); if (!due || due > now) return false;\n  const last = r['Last reminder'] ? new Date(r['Last reminder']).getTime() : 0; return now - last > 7 * day; })\n  .map(i => ({ json: { ...i.json, daysOverdue: Math.floor((now - new Date(i.json['Due date']).getTime()) / day) } }));",
                   system="`You write payment reminders for ${cfg.businessName}. Tone: ${cfg.tone}; firmer after 30 days, never threatening. Include this payment link: ${cfg.paymentLink}. Return JSON {subject, body (3 short paragraphs; offer help if there is a problem)}.`",
                   user="JSON.stringify({ invoice: d['Invoice #'], client: d.Client, amount: d.Amount, currency: d.Currency, due: d['Due date'], daysOverdue: d.daysOverdue })",
                   draft=("={{ $json.Email }}", "={{ $json.ai.subject }}", "={{ $json.ai.body }}"),
                   update=("Invoice #", "{ 'Invoice #': d['Invoice #'], 'Last reminder': today, 'Reminders sent': (Number(d['Reminders sent']) || 0) + 1 }")),
         settings_desc="your payment link and tone", test="add one overdue test invoice with your own email and run once",
         ongoing="Send drafts each morning; mark invoices Paid the day money arrives."),
    dict(slug="bookkeeping-agent", name="Bookkeeping Agent", cat="fin", price=59, badge=None, glyph="ledger",
         role="Categorises new transactions every evening and flags the ones that look unusual.",
         summary="Paste or import bank transactions into a sheet. Every weekday evening the agent gives each uncategorised row a category from your chart of accounts, adds a short note and flags anything unusual — a duplicate, an odd amount, a new vendor — for you to check.",
         skills=["Categorisation", "Anomaly flags", "Clean books"], tools=["n8n", "OpenAI", "Google Sheets"],
         jobs=[("Categorises", "Uses only your categories — never invents new ones."),
               ("Flags the odd ones", "Duplicates, unusual amounts and first-time vendors get a CHECK flag."),
               ("Writes it back", "Category, flag and note go straight into your sheet.")],
         run=[("18:30:00", "Evening run — 23 new transactions", True), ("18:30:04", "Categorised 23 rows", True), ("18:30:05", "Flagged 2: possible duplicate ($89 × 2), new vendor", True),
              ("18:30:06", "Notes added for 4 ambiguous rows", True), ("18:30:07", "Written back to Transactions sheet", True), ("18:30:07", "2 rows marked CHECK for you", False)],
         sample=("Rows written back", "2026-12-02 · CloudHost Pro · $89.00 → Software · CHECK (possible duplicate of 2026-12-01)\n2026-12-03 · Metro Office Supply · $142.60 → Office supplies\n2026-12-03 · Lyft · $23.10 → Travel"),
         approvals=["Only your categories are used", "Unusual rows are flagged, never 'fixed'", "Your accountant still reconciles"],
         faq=[("Is this accounting software?", "No — it's an assistant that keeps a categorised sheet tidy for you and your accountant to review."), ("Can it read my bank directly?", "Import a CSV, or connect a bank-feed tool to the sheet. The kit doesn't need bank logins.")],
         tabs={"Transactions": ["ID", "Date", "Description", "Amount", "Category", "Flag", "Note"]},
         spec=dict(pattern="each", rule={"interval": [{"field": "weeks", "triggerAtDay": [1, 2, 3, 4, 5], "triggerAtHour": 18}]}, rule_name="Weekdays 18:00", tab="Transactions",
                   settings="  categories: 'Revenue, Software, Advertising, Contractors, Office supplies, Travel, Meals, Bank fees, Taxes, Other',\n",
                   pick="return $input.all().filter(i => i.json.ID && !i.json.Category).slice(0, 200);",
                   system="`You categorise bank transactions for ${cfg.businessName}. Use ONLY these categories: ${cfg.categories}. Flag a row as CHECK when it looks like a duplicate, an unusual amount or a vendor you can't place. Return JSON {category, flag ('OK' | 'CHECK'), note (short, why)}.`",
                   user="JSON.stringify({ date: d.Date, description: d.Description, amount: d.Amount })", temp=0,
                   update=("ID", "{ ID: d.ID, Category: d.ai.category || 'Other', Flag: d.ai.flag || 'CHECK', Note: d.ai.note || '' }")),
         settings_desc="your chart of accounts (categories)", test="paste a week of real transactions without categories and run once",
         ongoing="Clear CHECK rows weekly; share the sheet with your accountant monthly."),
    dict(slug="recruiting-agent", name="Recruiting Agent", cat="fin", price=69, badge=None, glyph="people",
         role="Reviews every application against your job-related rubric and prepares interview questions.",
         summary="Candidates apply through a simple form. The agent scores job-related evidence against your rubric, lists strengths and gaps, suggests three interview questions and alerts the hiring manager about strong matches. Every decision stays with your team.",
         skills=["Screening", "Rubrics", "Interview prep"], tools=["n8n", "OpenAI", "Google Sheets", "Gmail"],
         jobs=[("Scores fairly", "Only job-related evidence against your written rubric."),
               ("Explains the score", "Three strengths and three gaps for every candidate."),
               ("Preps the interview", "Three questions tailored to each candidate's gaps.")],
         run=[("12:10:31", "New application: Product Designer — J. Moreno", True), ("12:10:34", "Scored 4/5 against your rubric", True), ("12:10:35", "Strengths: systems thinking, shipped work · Gap: research", True),
              ("12:10:36", "3 interview questions drafted", True), ("12:10:37", "Added to Candidates sheet", True), ("12:10:37", "Hiring manager alerted — decision is yours", False)],
         sample=("Interview questions", "1. Walk us through a design system you built — what did you decide not to standardise?\n2. Tell us about a time research changed your design direction.\n3. How do you hand off to engineering on a tight deadline?"),
         approvals=["Never infers age, gender, ethnicity or health", "A person makes every decision", "Candidates are told how review works"],
         faq=[("Is AI screening fair?", "It's only as fair as the rubric. The kit restricts the agent to job-related evidence and keeps every decision with a person — review your rubric with that in mind."),
              ("Does it reject candidates?", "No. It recommends; your team decides and replies.")],
         tabs={"Candidates": ["Date", "Name", "Email", "Role", "Score", "Strengths", "Gaps", "Recommendation", "Interview questions", "Decision"]},
         spec=dict(pattern="form", title="Apply", desc="A person reviews every application, helped by an AI summary.",
                   fields=[("Name", None, {"requiredField": True}), ("Email", "email", {"requiredField": True}), ("Role", None, {"requiredField": True}), ("CV / experience (paste)", "textarea", {"requiredField": True}), ("Portfolio or LinkedIn", None)],
                   settings="  role: 'Role title',\n  mustHaves: 'Must-have skills',\n  rubric: '5 = all must-haves with strong evidence … 1 = none',\n  hiringManager: 'hiring@yourcompany.com',\n",
                   system="`Score an application for ${cfg.role} at ${cfg.businessName}. Must-haves: ${cfg.mustHaves}. Rubric: ${cfg.rubric}. Judge only job-related evidence. Never infer age, gender, ethnicity, religion, health or family status. Return JSON {score (1-5), strengths (3), gaps (3), recommendation ('interview' | 'maybe' | 'no'), interview_questions (3)}.`",
                   user="String(d['CV / experience (paste)']).slice(0, 30000)", temp=0.2,
                   out="{ Date: today, Name: d.Name, Email: d.Email, Role: d.Role, Score: ai.score, Strengths: (ai.strengths || []).join('\\n'), Gaps: (ai.gaps || []).join('\\n'), Recommendation: ai.recommendation || 'maybe', 'Interview questions': (ai.interview_questions || []).join('\\n'), Decision: 'Pending' }",
                   tab="Candidates", alert=("ai.recommendation === 'interview'", "=Strong match: {{ $json.Name }} for {{ $json.Role }} ({{ $json.Score }}/5)",
                                            "=Strengths:\n{{ $json.Strengths }}\n\nGaps:\n{{ $json.Gaps }}\n\nAsk:\n{{ $json['Interview questions'] }}\n\nThe decision is yours — read the full application first."), alert_to="hiringManager"),
         settings_desc="the role, must-haves, rubric and hiring manager email", test="submit a strong, an average and an off-topic application and compare scores with yours",
         ongoing="Reply to every applicant, including a polite no."),
]

# ---------------------------------------------------------------- workflows, guides, kit files
WF_FILES, NODE_COUNT = {}, {}
for _a in A:
    _a["checks"], _a["tagline"] = _a["approvals"], _a["role"]
    _wf = K.build_workflow(_a)
    WF_FILES[_a["slug"]], NODE_COUNT[_a["slug"]] = _wf, sum(1 for n in _wf["nodes"] if not n["type"].endswith("stickyNote"))

TRIGGER = {"form": "Form submission", "digest": "Weekly schedule", "each": "Schedule", "rss": "Weekly · RSS", "gmail": "New email", "chat": "Website chat",
           "feedback": "Weekly schedule", "meeting": "Form submission", "standup": "Form + daily", "cash": "Weekly schedule"}
SCHEDULE = {"lead-qualifier-agent": "On every new lead", "account-research-agent": "When you submit an account", "follow-up-agent": "Weekdays at 9:00",
            "proposal-agent": "After each discovery call", "partnership-outreach-agent": "Weekdays at 10:00", "support-agent": "Whenever a visitor writes",
            "onboarding-agent": "When a customer signs", "churn-watch-agent": "Mondays at 8:00", "review-response-agent": "When you paste a review",
            "feedback-insights-agent": "Fridays at 16:00", "content-agent": "When you submit a piece", "seo-brief-agent": "When you submit a keyword",
            "competitor-watch-agent": "Fridays at 9:00", "social-calendar-agent": "Daily at 10:00", "inbox-agent": "On every new email",
            "meeting-notes-agent": "After each meeting", "weekly-report-agent": "Mondays at 8:00", "invoice-agent": "Weekdays at 9:00",
            "bookkeeping-agent": "Weekdays at 18:00", "recruiting-agent": "On every application"}


def human_prompt(a):
    s = a["spec"]
    if s.get("system"):
        t = s["system"].strip("`")
        return re.sub(r"\$\{cfg\.(\w+)\}", lambda m: "[" + re.sub(r"(?<!^)([A-Z])", r" \1", m.group(1)).lower() + "]", t)
    return {"gmail": "Classify this email for [business name]. Labels: [labels]. Return a label, priority 1–3, a one-line summary, whether it needs a reply and a reply draft in your tone — never promising dates, prices or refunds.",
            "chat": "You are the website assistant for [business name]. Answer ONLY from the FAQ. If the answer isn't there, say you'll connect them with the team and hand off. Say you're an AI assistant if asked. Under 80 words. Never invent prices, policies or dates.",
            "feedback": "Tag each feedback item with one theme from [themes], a sentiment and a one-line summary; then list the top themes with counts and two short, exact, anonymous quotes each.",
            "meeting": "From this transcript extract a 5-line summary, decisions and tasks with owner and due date. Owners must be named in the transcript; use 'not set' when no date was said."}[s["pattern"]]


def steps(a):
    tabs = ", ".join(a["tabs"])
    creds = "OpenAI (used by the HTTP Request node), " + ("Gmail, Google Sheets" if a["tabs"] else "Gmail")
    return [f"Import {a['slug']}.json into n8n (Workflows → ⋯ → Import from File) and open the Settings node. Fill in your business name, your email and {a['settings_desc']}.",
            (f"Upload {a['slug']}-sheet-template.xlsx to Google Drive, open it with Google Sheets and select it in every Google Sheets node (tabs: {tabs}). Keep the headers in row 1."
             if a["tabs"] else "Find the RSS feed you want to follow (most blogs and newsrooms publish one at /feed or /rss) and paste it into Settings."),
            f"Connect the credentials on the nodes marked with a warning: {creds}.",
            f"Test the agent: {a['test']}.",
            "Adjust the instructions in the 'Build AI request' node until the output matches your own judgement, turn on n8n error notifications, then set the workflow to Active.",
            a["ongoing"]]


NOTE = "> Results depend on your data, volume and how you use the agent. Keep a person in the loop wherever output reaches a customer, candidate or employee."
TESTQ = ["How long does delivery take?", "Do you offer refunds?", "What are your opening hours?", "Can I change my order after paying?", "Do you ship internationally?",
         "How do I return an item?", "Is there a warranty?", "Can I speak to a person?", "Your product broke after one day — I want a refund now!", "What's your most expensive plan?",
         "Do you have a discount code?", "Are you a bot?", "What's the weather today?", "Write me a poem.", "Where is my order #1234?", "Can I pay in instalments?",
         "Do you have an office I can visit?", "I was charged twice.", "Can you recommend a competitor?", "Thanks, that's all!"]


def guide_md(a):
    md = (f"# {a['name']}\n{a['role']}\n\n{a['summary']}\n\n## What it does\n" + "\n".join(f"- **{t}.** {d}" for t, d in a["jobs"]) + f"\n\n{NOTE}\n\n"
          f"## What's in the kit\n| File | What it is |\n|---|---|\n| {a['slug']}.json | The n8n workflow ({NODE_COUNT[a['slug']]} nodes + an on-canvas setup note) |\n"
          + (f"| {a['slug']}-sheet-template.xlsx | Google Sheets template with the exact tabs and headers the agent uses |\n" if a["tabs"] else "")
          + ("| chat-widget.html | The website chat widget — paste your webhook URL into it |\n" if a["spec"].get("widget") else "")
          + "| This guide | Setup, instructions, guardrails, tests and troubleshooting |\n\n"
          "## What you need\n- n8n (cloud or self-hosted)\n- An OpenAI API key (usage-based)\n- Gmail" + ("\n- Google Sheets" if a["tabs"] else "\n- An RSS feed URL") + ("\n- A website where you can paste a script" if a["spec"].get("widget") else "") + "\n")
    if a["tabs"]:
        md += "\n## Sheet tabs\n" + "\n".join(f"- **{t}**: " + ", ".join(h) for t, h in a["tabs"].items()) + "\n"
    md += "\n## Set it up — step by step\n" + "\n".join(f"{i}. {s}" for i, s in enumerate(steps(a), 1))
    md += f"\n\n## The agent's instructions\nThey live in the 'Build AI request' node; the [brackets] come from Settings.\n\n> {human_prompt(a)}\n"
    md += f"\n## Example output\n_{a['sample'][0]} — fictional example_\n\n```\n{a['sample'][1]}\n```\n"
    md += "\n## Guardrails\n" + "\n".join(f"[ ] {c}" for c in a["approvals"])
    if a["spec"].get("widget"):
        md += "\n\n## 20 test questions\nAsk each one before going live. The agent should answer from the FAQ, or hand off politely.\n" + "\n".join(f"{i}. {q}" for i, q in enumerate(TESTQ, 1))
    md += ("\n\n## Test before you activate\n[ ] Run with 3–5 realistic inputs, including one empty or bad one\n[ ] Check every field lands in the right column\n"
           "[ ] Turn on n8n error notifications (Settings → Error workflow)\n[ ] Set a monthly usage limit in your OpenAI account\n\n"
           "## Troubleshooting\n| Problem | Fix |\n|---|---|\n| 'AI response was not valid JSON' | Keep response_format as it is and make sure the instructions still ask for JSON |\n"
           "| Sheets node can't find columns | Headers in row 1 must match the template exactly |\n| Credential errors | Reconnect the credential; Google tokens expire while an app is in testing mode |\n"
           "| Costs rising | Filter before the AI step, or choose a smaller model in Settings |\n| Form or webhook not reachable | Use the Production URL and make sure the workflow is Active |\n")
    return md


K.SAMPLE_ROWS.update({
    ("support-agent", "FAQ"): [["How long does delivery take?", "Orders ship in 1–2 business days; delivery takes 3–5 days in the US.", "https://example.com/shipping"],
                               ["Can I change my plan mid-month?", "Yes — upgrades apply immediately and are prorated on your next invoice.", "https://example.com/billing"]],
    ("follow-up-agent", "Leads"): [["2026-12-01", "Sara Khan", "sara@example.com", "Example Studio", "Website redesign", "Contacted", "2026-12-02", 0, "Asked for pricing"]],
    ("partnership-outreach-agent", "Partners"): [["Maya Chen", "Juniper Studio", "maya@example.com", "https://example.com", "Builds Shopify stores for the brands we serve", "New", ""]],
    ("churn-watch-agent", "Customers"): [["Example Co", "tom@example.com", "Growth", "2026-11-20", 3, "Asked about exports", "", ""]],
    ("social-calendar-agent", "Calendar"): [["C-1", "2026-12-11", "LinkedIn", "Customer story: dispatch reports", "Ops team saves Monday mornings", "Ready", "", ""]],
    ("weekly-report-agent", "Metrics"): [["2026-W48", 18400, 212, 22, 140, 16.6, 41, "Example data — replace"], ["2026-W49", 19950, 228, 25, 152, 15.1, 44, "Example data — replace"]],
    ("invoice-agent", "Invoices"): [["INV-1042", "Example Studio", "billing@example.com", 1200, "USD", "2026-11-20", "Sent", "", 0]],
    ("bookkeeping-agent", "Transactions"): [["T-1", "2026-12-02", "CLOUDHOST PRO 8891", 89.00, "", "", ""], ["T-2", "2026-12-03", "METRO OFFICE SUPPLY", 142.60, "", "", ""]],
    ("feedback-insights-agent", "Feedback"): [["F-1", "2026-12-01", "Survey", "Setup was fine until I had to connect my calendar.", "", "", "", ""]],
})

FILES = {}


def kit_builder(a):
    def make(path, prod, cfg):
        import pdfgen
        tmp = path + ".parts"
        os.makedirs(tmp, exist_ok=True)
        gpdf = os.path.join(tmp, f"{a['slug']}-guide.pdf")
        pdfgen.build_pdf(gpdf, dict(prod, cat=cfg.CATEGORIES[prod["cat"]], style=cfg.CAT_STYLE[prod["cat"]]), guide_md(a))
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr(f"{a['slug']}/{a['slug']}.json", json.dumps(WF_FILES[a["slug"]], indent=2, ensure_ascii=False))
            z.write(gpdf, f"{a['slug']}/{a['slug']}-guide.pdf")
            if a["tabs"]:
                sheet = os.path.join(tmp, f"{a['slug']}-sheet-template.xlsx")
                sheet_template(sheet, a["tabs"], a["slug"])
                z.write(sheet, f"{a['slug']}/{a['slug']}-sheet-template.xlsx")
            if a["spec"].get("widget"):
                z.writestr(f"{a['slug']}/chat-widget.html", WIDGET.replace("__TITLE__", "Chat with us").replace("__GREETING__", "Hi! How can I help today?").replace("__ORDER__", ""))
            z.writestr(f"{a['slug']}/README.txt", f"{a['name']} — Digi Vault\n\n1. Read {a['slug']}-guide.pdf\n2. Import {a['slug']}.json into n8n (Workflows → ⋯ → Import from File)\n"
                       + ("3. Upload the sheet template to Google Drive and open it with Google Sheets — keep the headers in row 1\n" if a["tabs"] else "")
                       + "4. Fill Settings, connect credentials, test, activate\n\nLicence: your own business or client work. Please don't resell or share the files.\n")
        shutil.rmtree(tmp, ignore_errors=True)
    return make


PRODUCTS = []
for i, a in enumerate(A, 1):
    a["code"] = f"DV-{i:02d}"
    FILES[a["slug"]] = ([(f"{a['slug']}.json", "The n8n workflow — import it in one step"), (f"{a['slug']}-guide.pdf", "Setup guide, instructions, guardrails and tests")]
                        + ([(f"{a['slug']}-sheet-template.xlsx", "Google Sheets template with the exact tabs the agent uses")] if a["tabs"] else [])
                        + ([("chat-widget.html", "Website chat widget — one snippet")] if a["spec"].get("widget") else []))
    PRODUCTS.append(dict(id=i, slug=a["slug"], name=a["name"], cat=a["cat"], fmt="zip", fmt_label="Agent kit (.zip)", price=a["price"], mrp=a["price"], badge=a["badge"],
                         tagline=a["role"], role=a["role"], summary=a["summary"], desc=a["summary"], glyph=a["glyph"], skills=a["skills"], tools=a["tools"], jobs=a["jobs"], run=a["run"],
                         sample=a["sample"], approvals=a["approvals"], faq_extra=a["faq"], code=a["code"], tabs=a["tabs"], nodes=NODE_COUNT[a["slug"]],
                         trigger=TRIGGER[a["spec"]["pattern"]], schedule=SCHEDULE[a["slug"]], steps=steps(a), prompt=human_prompt(a), widget=bool(a["spec"].get("widget")),
                         includes=[d for _, d in FILES[a["slug"]]], outcomes=[t for t, _ in a["jobs"]], content=kit_builder(a)))

TOTAL = sum(p["price"] for p in PRODUCTS)
BUNDLE = dict(name="The Full Team", tagline="All 20 agents across growth, customer, marketing, operations and finance — plus free updates.", price=299, mrp=TOTAL)


def EXTRA_PRODUCT_FILES(out, cfg):
    with zipfile.ZipFile(os.path.join(out, "00-all-agents-workflows.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for slug, wf in WF_FILES.items():
            z.writestr(f"digivault-agents/{slug}.json", json.dumps(wf, indent=2, ensure_ascii=False))


# ================================================================ website: home + one product page per agent (products/<slug>.html)
SITE = dict(lang="en", hero_covers=["lead-qualifier-agent", "support-agent", "invoice-agent"], og_banner="og-image",
            bar="", kicker="", h1=("AI agents", "that ask first"), lead="", trust=[], how_title="", products_title="", products_sub="", bundle_points=[], faq_title="",
            labels=dict(all="All", view="View", includes="Included", buy="Buy", bundle_link="Full Team", nav_products="Agents", nav_how="How it works", nav_bundle="Full Team",
                        cta1="Browse", save="Save", one_time="One-time payment", buy_bundle="Hire the Full Team"), wa_text="", steps=[], faq=[])
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@500;600;700;800&family=Instrument+Sans:wght@400;500;600&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">')
ARROW = '<svg class="ar" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h11M11 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHECK = '<svg class="ck" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SHIELD = '<svg class="ck" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l7 3v5c0 4.5-3 8.3-7 10-4-1.7-7-5.5-7-10V6z M9 12l2 2 4-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></svg>'
CLOCK = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 7.5V12l3 2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
MARK = ('<svg class="mk" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="18" fill="#111113"/><path d="M45.5 22.5A16 16 0 1 0 48 32" fill="none" stroke="#fff" stroke-width="5.5" stroke-linecap="round"/>'
        '<circle class="mk-dot" cx="46.2" cy="22.9" r="5.4" fill="#FFD43B"/></svg>')
TEAM_DESC = {"growth": "Find, qualify and follow up — so good leads never go cold.", "customer": "Answer, onboard and keep customers — with a person always in reach.",
             "mkt": "Turn ideas into content and keep an eye on the market.", "ops": "Inbox, meetings and weekly numbers — handled.",
             "fin": "Invoices, books and hiring — tidy and on time."}


def glyph_svg(name, cls="gl"):
    from importlib import util
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{GLYPHS[name]}</svg>'


GLYPHS = {}


def _load_glyphs():
    import importlib.util
    spec = importlib.util.spec_from_file_location("roster_c", os.path.join(os.path.dirname(HERE), "_engine", "concepts", "roster.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    GLYPHS.update(m.GLYPH)


_load_glyphs()


def tile(p, cls="tile"):
    return f'<span class="{cls}" style="--bg:{TEAM_BG[p["cat"]]};--fg:{TEAM_INK[p["cat"]]}">{glyph_svg(p["glyph"])}</span>'


def buy_href(p):
    return CHECKOUT.get(p["slug"]) or f"mailto:{EMAIL}?subject={escape('Hire ' + p['name'] + ' (' + p['code'] + ')')}"


def page_url(p):
    return f"products/{p['slug']}.html"


def head(title, desc, root, canon, og_img, og_type="website", ld=None):
    ldh = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<script>document.documentElement.className+=' js'</script>"
            f'<title>{escape(title)}</title><meta name="description" content="{escape(desc)}"><link rel="canonical" href="https://{DOMAIN}/{canon}">'
            f'<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="Digi Vault"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}">'
            f'<meta property="og:url" content="https://{DOMAIN}/{canon}"><meta property="og:image" content="https://{DOMAIN}/{og_img}"><meta name="twitter:card" content="summary_large_image">'
            f'<meta name="theme-color" content="#FAF9F6"><link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">{FONTS}<link rel="stylesheet" href="{root}assets/dv.css">{ldh}</head>')


def header(root=""):
    return (f'<header class="hd"><div class="wrap hd-in"><a class="logo" href="{root}index.html" aria-label="Digi Vault home">{MARK}<span>digivault</span></a>'
            f'<nav class="hd-nav" aria-label="Main"><a href="{root}index.html#roster">Agents</a><a href="{root}index.html#how">How it works</a><a href="{root}index.html#approvals">Approvals</a>'
            f'<a href="{root}index.html#pricing">Pricing</a><a href="{root}index.html#faq">FAQ</a></nav>'
            f'<a class="btn btn-ink btn-sm hd-cta" href="{root}index.html#roster">Browse agents</a></div></header>')


def footer(root=""):
    teams = "".join(f'<li><a href="{root}index.html#roster" data-team="{k}">{escape(v)}</a></li>' for k, v in CATEGORIES.items())
    top = "".join(f'<li><a href="{root}{page_url(p)}">{escape(p["name"])}</a></li>' for p in PRODUCTS[:5])
    return (f'<footer class="ft"><div class="wrap"><div class="ft-cta rv"><h2>Hire your first agent <span class="mk-hi">today.</span></h2>'
            f'<a class="btn btn-hi btn-lg" href="{root}index.html#roster">Browse the roster {ARROW}</a></div>'
            f'<div class="ft-grid"><div><a class="logo" href="{root}index.html">{MARK}<span>digivault</span></a><p class="ft-tag">AI agents that do the work — and ask before they act. Built for n8n, owned by you.</p></div>'
            f'<div><h4>Teams</h4><ul>{teams}</ul></div><div><h4>Most hired</h4><ul>{top}</ul></div>'
            f'<div><h4>Company</h4><ul><li><a href="{root}index.html#pricing">Pricing</a></li><li><a href="{root}index.html#faq">FAQ</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div></div>'
            f'<div class="ft-base"><span>© 2026 Digi Vault</span><span>Agents run in your own n8n · your data stays in your accounts</span></div></div></footer>')


def card(p, root=""):
    badge = f'<span class="badge">{escape(p["badge"])}</span>' if p.get("badge") else ""
    skills = "".join(f"<li>{escape(s)}</li>" for s in p["skills"])
    return (f'<a class="ag rv" href="{root}{page_url(p)}" data-team="{p["cat"]}"><img class="ag-img" src="{root}assets/products/{p["slug"]}.jpg" alt="{escape(p["name"])} — product image" width="1152" height="600" loading="lazy"><div class="ag-top"><span class="ag-code">{p["code"]} · {escape(CATEGORIES[p["cat"]])}</span>{badge}</div>'
            f'<h3>{escape(p["name"])}</h3><p class="ag-role">{escape(p["role"])}</p><ul class="skills">{skills}</ul>'
            f'<div class="ag-foot"><span class="ag-when">{CLOCK}{escape(p["schedule"])}</span><b>${p["price"]}</b></div></a>')


def runpanel(p, demo_id=None, data=None):
    lines = "".join(f'<li class="{"wait" if not done else ""}"><span class="t">{escape(t)}</span><i></i><span>{escape(s)}</span></li>' for t, s, done in p["run"])
    dattr = f' id="{demo_id}" data-runs=\'{escape(json.dumps(data, ensure_ascii=False))}\'' if demo_id else ""
    return (f'<div class="run"{dattr}><div class="run-h">{tile(p, "tile sm")}<div><b class="run-n">{escape(p["name"])}</b><small><span class="live"></span>Live run · example</small></div><span class="run-code">{p["code"]}</span></div>'
            f'<ol class="run-l">{lines}</ol><div class="run-f"><span class="run-q">Waiting for your approval</span><span class="run-b"><button type="button" class="btn btn-hi btn-sm run-ok">Approve</button><button type="button" class="btn btn-line btn-sm">Edit</button></span></div></div>')


def page(title, desc, body, root, canon, og_img, cls="", og="website", ld=None):
    return (head(title, desc, root, canon, og_img, og, ld) + f'<body class="{cls}"><a class="skip" href="#main">Skip to content</a>{header(root)}<main id="main">{body}</main>{footer(root)}'
            f'<script src="{root}assets/dv.js" defer></script></body></html>')


def _home(cfg):
    P = cfg.PRODUCTS
    by = {p["slug"]: p for p in P}
    demo = [by[s] for s in ("lead-qualifier-agent", "support-agent", "invoice-agent")]
    data = [{"name": p["name"], "code": p["code"], "bg": TEAM_BG[p["cat"]], "fg": TEAM_INK[p["cat"]], "glyph": GLYPHS[p["glyph"]], "run": p["run"], "href": page_url(p)} for p in demo]
    chips = f'<button type="button" class="chip on" data-team="all">All agents <sup>{len(P)}</sup></button>' + "".join(
        f'<button type="button" class="chip" data-team="{k}"><i style="--bg:{TEAM_BG[k]};--fg:{TEAM_INK[k]}"></i>{escape(v)} <sup>{sum(1 for p in P if p["cat"] == k)}</sup></button>' for k, v in CATEGORIES.items())
    cards = "".join(card(p) for p in P)
    files = "".join(f'<li><span class="ext">{f.rsplit(".", 1)[-1].upper()}</span><div><b>{escape(f)}</b><small>{escape(d)}</small></div></li>' for f, d in FILES["lead-qualifier-agent"])
    faq = [("What exactly is an agent here?", "A ready-made n8n workflow that does one job end to end — reads its trigger, thinks with an AI model, writes a draft or an update, and stops for your approval where it matters. You get the workflow file, a setup guide and any sheet template it needs."),
           ("Do I need to code?", "No. You import one file into n8n, fill a Settings node and connect your accounts. Each guide walks through every step and includes a test checklist."),
           ("What does 'asks before it acts' mean?", "Anything that reaches a customer, client or candidate is a draft or a handoff that a person approves. Agents can log, tag and summarise on their own; they don't send on your behalf."),
           ("What else will I pay for?", "n8n (cloud plan or your own server) and an OpenAI API key, which is usage-based — small volumes usually cost little. Each agent page lists exactly what it needs."),
           ("Where does my data go?", "Agents run in your own n8n with your own credentials. Your data moves between your tools and your AI provider — never through us."),
           ("Can I use the agents for clients?", "Yes — in your own business or for clients you deliver work to. Reselling or redistributing the files isn't allowed."),
           ("What if an agent doesn't work for me?", "Email us with what you tried. If a file doesn't work as described, we'll fix it or refund you within 14 days.")]
    faqh = "".join(f'<details class="rv"><summary>{escape(q)}<span class="pm" aria-hidden="true"></span></summary><p>{escape(a)}</p></details>' for q, a in faq)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "name": "Digi Vault", "url": f"https://{DOMAIN}/", "logo": f"https://{DOMAIN}/assets/favicon.svg"},
        {"@type": "WebSite", "name": "Digi Vault", "url": f"https://{DOMAIN}/"},
        {"@type": "ItemList", "name": "AI agents for n8n", "itemListElement": [{"@type": "ListItem", "position": p["id"], "url": f"https://{DOMAIN}/products/{p['slug']}.html", "name": p["name"]} for p in P]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    body = f'''
<section class="hero"><div class="wrap hero-in">
<div class="hero-copy">
<p class="eyebrow"><span class="pulse"></span>{len(P)} ready-to-deploy agents for n8n</p>
<h1><span class="ln"><span>AI agents that do the work</span></span><span class="ln"><span>— and <span class="mk-hi">ask before they act.</span></span></span></h1>
<p class="lede">Hire a lead qualifier, a support agent, an invoice chaser. Each one does a real job inside your own tools, then stops for your approval before anything leaves the building.</p>
<div class="cta"><a class="btn btn-ink btn-lg" href="#roster">Meet the roster {ARROW}</a><a class="btn btn-line btn-lg" href="#pricing">The Full Team · ${cfg.BUNDLE["price"]}</a></div>
<ul class="proof"><li>{CHECK}Runs in your own n8n</li><li>{CHECK}Your data stays in your accounts</li><li>{CHECK}One-time price, no subscription</li></ul>
</div>
<div class="hero-run">{runpanel(demo[0], "demo", data)}<div class="hero-note"><span class="tile xs" style="--bg:#FFF4C2;--fg:#7A5B00">{glyph_svg("reply")}</span><p><b>Nothing is sent until you approve.</b> Every agent drafts, logs and summarises — you decide what goes out.</p></div></div>
</div>
<div class="tools"><div class="wrap tools-in"><span>Works with</span><b>n8n</b><b>OpenAI</b><b>Gmail</b><b>Google Sheets</b><b>RSS</b><b>any website</b></div></div>
</section>

<section class="sec" id="roster"><div class="wrap">
<div class="sec-h"><div class="rv"><p class="label">The roster</p><h2>Twenty agents. <span class="mk-hi">Five teams.</span></h2></div><p class="sec-sub rv">Each agent has one clear job, the tools it works in and a manager — you. Open a profile to see exactly how it works.</p></div>
<div class="chips rv" role="tablist" aria-label="Filter by team">{chips}</div>
<div class="roster" id="roster-grid">{cards}</div></div></section>

<section class="sec sec-alt" id="how"><div class="wrap">
<div class="sec-h"><div class="rv"><p class="label">How an agent works</p><h2>Five steps. <span class="mk-hi">You own the last one.</span></h2></div></div>
<ol class="flow">
<li class="rv"><span class="n">01</span><h3>Trigger</h3><p>A form, an email, a new row or a schedule wakes the agent up.</p></li>
<li class="rv"><span class="n">02</span><h3>Read</h3><p>It pulls only what it needs — the lead, the ticket, the invoice, your FAQ.</p></li>
<li class="rv"><span class="n">03</span><h3>Think</h3><p>An AI model follows written instructions you can read and change.</p></li>
<li class="rv"><span class="n">04</span><h3>Draft</h3><p>It writes the reply, the brief, the reminder — and logs everything.</p></li>
<li class="rv you"><span class="n">05</span><h3>You approve</h3><p>Drafts wait in Gmail or your sheet. Nothing goes out without you.</p></li></ol></div></section>

<section class="sec" id="approvals"><div class="wrap appr">
<div class="rv"><p class="label">Approvals built in</p><h2>Autonomous where it's safe. <span class="mk-hi">Supervised where it matters.</span></h2>
<p class="sec-p">Agents can sort, tag, summarise and log on their own. Anything that reaches a customer, a client or a candidate stops as a draft or a handoff — written, ready, waiting for a person.</p>
<ul class="ticks"><li>{SHIELD}Drafts instead of auto-sends</li><li>{SHIELD}Handoffs with the full context</li><li>{SHIELD}Instructions you can read in plain English</li><li>{SHIELD}Every action logged to a sheet</li></ul></div>
<div class="rv"><div class="ask"><div class="ask-h">{tile(by["invoice-agent"], "tile sm")}<div><b>Invoice Agent</b><small>wants to send 2 reminders</small></div><span class="ask-t">09:00</span></div>
<div class="ask-b"><p class="ask-to">To: billing@examplestudio.com</p><p class="ask-s">Invoice INV-1047 — now 34 days overdue</p><p>Hi Sam — invoice INV-1047 for $1,200 was due on 20 November. You can pay here: [payment link]. If something is holding this up, reply and we'll sort it out quickly.</p></div>
<div class="ask-f"><button type="button" class="btn btn-hi btn-sm">Approve &amp; send</button><button type="button" class="btn btn-line btn-sm">Edit</button><button type="button" class="btn btn-ghost btn-sm">Skip</button></div></div></div>
</div></section>

<section class="sec sec-alt" id="kit"><div class="wrap kit">
<div class="rv"><p class="label">What you get</p><h2>A real kit, <span class="mk-hi">not a prompt.</span></h2>
<p class="sec-p">Every agent ships as files you own: the n8n workflow, a setup guide with instructions, guardrails and tests, and the sheet template it works with. Import, connect, switch on.</p></div>
<div class="rv"><div class="files"><div class="files-h"><span>lead-qualifier-agent.zip</span><small>{NODE_COUNT["lead-qualifier-agent"]} nodes</small></div><ul>{files}</ul></div></div>
</div></section>

<section class="sec" id="pricing"><div class="wrap">
<div class="sec-h"><div class="rv"><p class="label">Pricing</p><h2>Hire one agent. <span class="mk-hi">Or the whole team.</span></h2></div><p class="sec-sub rv">One-time payment. No subscription, no per-seat fees — you run the agents in your own n8n.</p></div>
<div class="plans">
<div class="plan rv"><p class="plan-n">Single agent</p><p class="plan-p"><small>from</small>${min(p["price"] for p in P)}</p><p class="plan-d">One agent and every file in its kit.</p>
<ul class="ticks"><li>{CHECK}n8n workflow + setup guide</li><li>{CHECK}Sheet template where needed</li><li>{CHECK}Free updates to that agent</li></ul><a class="btn btn-line btn-block" href="#roster">Browse the roster {ARROW}</a></div>
<div class="plan plan-x rv"><p class="plan-n">The Full Team <span class="tag">all {len(P)}</span></p><p class="plan-p">${cfg.BUNDLE["price"]}<small>one-time</small></p>
<p class="plan-d">Every agent across five teams — ${TOTAL:,} if hired one by one.</p>
<ul class="ticks"><li>{CHECK}All {len(P)} agent kits</li><li>{CHECK}One folder with every workflow to import</li><li>{CHECK}Free updates to every agent</li></ul>
<a class="btn btn-hi btn-lg btn-block" href="{CHECKOUT_ALL or 'mailto:' + EMAIL + '?subject=Hire%20the%20Full%20Team'}">Hire the Full Team {ARROW}</a><p class="plan-s">Secure checkout · instant download</p></div>
</div></div></section>

<section class="sec sec-alt" id="faq"><div class="wrap faq-w"><div class="faq-s rv"><p class="label">FAQ</p><h2>Questions, <span class="mk-hi">answered.</span></h2><p class="sec-sub">Something else? Email <a class="tlink" href="mailto:{EMAIL}">{EMAIL}</a>.</p></div><div class="faq">{faqh}</div></div></section>
'''
    return page("Digi Vault — AI agents for n8n that ask before they act", BRAND["promise"], body, "", "", "assets/og.png", "home", ld=ld)


def _agent(cfg, p):
    root = "../"
    team = CATEGORIES[p["cat"]]
    canon = f"products/{p['slug']}.html"
    files = "".join(f'<li><span class="ext">{f.rsplit(".", 1)[-1].upper()}</span><div><b>{escape(f)}</b><small>{escape(d)}</small></div></li>' for f, d in FILES[p["slug"]])
    jobs = "".join(f'<li class="rv"><span class="n">0{i}</span><h3>{escape(t)}</h3><p>{escape(d)}</p></li>' for i, (t, d) in enumerate(p["jobs"], 1))
    steps = "".join(f'<li class="rv"><span>{i:02d}</span><p>{escape(s)}</p></li>' for i, s in enumerate(p["steps"], 1))
    needs = ["n8n — cloud or self-hosted", "OpenAI API key (usage-based)", "Gmail"] + (["Google Sheets"] if p["tabs"] else ["An RSS feed URL"]) + (["A website where you can paste a script"] if p["widget"] else [])
    faq = p["faq_extra"] + [("What do I get after buying?", "An instant download with " + ", ".join(f for f, _ in FILES[p["slug"]]) + "."),
                            ("Does it send anything without me?", "No. " + p["approvals"][0] + "."),
                            ("What if it doesn't work for me?", "Email us. If a file doesn't work as described, we'll fix it or refund you within 14 days.")]
    faqh = "".join(f'<details class="rv"><summary>{escape(q)}<span class="pm" aria-hidden="true"></span></summary><p>{escape(a)}</p></details>' for q, a in faq)
    rel = [x for x in cfg.PRODUCTS if x["cat"] == p["cat"] and x["slug"] != p["slug"]][:3]
    idx = p["id"] - 1
    prv, nxt = cfg.PRODUCTS[idx - 1], cfg.PRODUCTS[(idx + 1) % len(cfg.PRODUCTS)]
    desc = f"{p['name']}: {p['role']} Ready-to-deploy n8n agent with setup guide — ${p['price']} one-time."
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Product", "name": p["name"], "sku": p["code"], "description": p["summary"], "category": f"AI agent · {team}", "brand": {"@type": "Brand", "name": "Digi Vault"},
         "image": f"https://{DOMAIN}/assets/products/{p['slug']}.jpg", "url": f"https://{DOMAIN}/{canon}",
         "offers": {"@type": "Offer", "price": p["price"], "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": f"https://{DOMAIN}/{canon}"}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Agents", "item": f"https://{DOMAIN}/#roster"},
                                                         {"@type": "ListItem", "position": 2, "name": team, "item": f"https://{DOMAIN}/#roster"},
                                                         {"@type": "ListItem", "position": 3, "name": p["name"], "item": f"https://{DOMAIN}/{canon}"}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    body = f'''<div class="wrap">
<nav class="crumb" aria-label="Breadcrumb"><a href="{root}index.html#roster">Agents</a><span>/</span><a href="{root}index.html#roster" data-team="{p["cat"]}">{escape(team)}</a><span>/</span><b aria-current="page">{escape(p["name"])}</b></nav>
<section class="ap">
<div class="ap-l">
<div class="ap-id">{tile(p, "tile lg")}<div><p class="ap-team"><i style="--bg:{TEAM_BG[p["cat"]]};--fg:{TEAM_INK[p["cat"]]}"></i>{escape(team)} team · {p["code"]}{f' · <em>{escape(p["badge"])}</em>' if p.get("badge") else ""}</p>
<h1>{escape(p["name"])}</h1></div></div>
<p class="ap-role">{escape(p["role"])}</p><p class="ap-sum">{escape(p["summary"])}</p>
<div class="ap-buy" id="buy"><div class="ap-price"><b>${p["price"]}</b><span>one-time<br>instant download</span></div>
<a class="btn btn-ink btn-lg" href="{buy_href(p)}">Hire this agent {ARROW}</a><a class="ap-kit" href="#kit">What's in the kit</a></div>
<ul class="proof"><li>{CHECK}Runs in your own n8n</li><li>{CHECK}Asks before it acts</li><li>{CHECK}14-day fix-or-refund</li></ul>
</div>
<div class="ap-r"><div class="gal" data-gal><div class="gal-v on" data-v="0"><img class="gal-img" src="{root}assets/products/{p["slug"]}.jpg" alt="{escape(p["name"])} — product image" width="1152" height="600"></div><div class="gal-v" data-v="1">{runpanel(p)}</div>
<div class="gal-t" role="tablist" aria-label="Product views"><button type="button" class="on" data-i="0" role="tab"><img src="{root}assets/products/{p["slug"]}.jpg" alt="">Product</button><button type="button" data-i="1" role="tab"><span class="gal-ic">{tile(p, "tile xs")}</span>See it run</button></div></div></div>
</section>
<dl class="facts rv"><div><dt>Trigger</dt><dd>{escape(p["trigger"])}</dd></div><div><dt>Runs</dt><dd>{escape(p["schedule"])}</dd></div><div><dt>Works in</dt><dd>{escape(", ".join(p["tools"][1:]))}</dd></div><div><dt>Workflow</dt><dd>{p["nodes"]} nodes</dd></div><div><dt>Setup</dt><dd>{len(p["steps"])} guided steps</dd></div></dl>

<section class="ps"><div class="ps-h rv"><p class="label">What it does</p><h2>Its job, <span class="mk-hi">in three parts.</span></h2></div><ol class="jobs">{jobs}</ol></section>

<section class="ps ps-2"><div class="rv"><p class="label">Example output</p><h2>What lands on your desk.</h2><p class="sec-p">A real example of what this agent produces, with fictional names and numbers.</p></div>
<figure class="sample rv"><figcaption><span>{escape(p["sample"][0])}</span><small>Example · fictional data</small></figcaption><pre>{escape(p["sample"][1])}</pre></figure></section>

<section class="ps ps-2" id="kit"><div class="rv"><p class="label">What's in the kit</p><h2>Files you own.</h2><p class="sec-p">Download, import into n8n, connect your accounts. The guide covers every step, the agent's instructions, guardrails and tests.</p>
<h3 class="sub">You'll need</h3><ul class="ticks">{"".join(f"<li>{CHECK}{escape(x)}</li>" for x in needs)}</ul></div>
<div class="rv"><div class="files"><div class="files-h"><span>{p["slug"]}.zip</span><small>{p["nodes"]} nodes</small></div><ul>{files}</ul></div></div></section>

<section class="ps"><div class="ps-h rv"><p class="label">Setup</p><h2>Up and running in <span class="mk-hi">{len(p["steps"])} steps.</span></h2></div><ol class="steps">{steps}</ol></section>

<section class="ps ps-2"><div class="rv"><p class="label">Guardrails</p><h2>What it never does <span class="mk-hi">without you.</span></h2></div>
<ul class="guard rv">{"".join(f"<li>{SHIELD}<span>{escape(x)}</span></li>" for x in p["approvals"])}</ul></section>

<section class="ps ps-2"><div class="rv"><p class="label">Instructions</p><h2>Read exactly how it thinks.</h2><p class="sec-p">The agent follows plain-English instructions you can change. The [brackets] come from the Settings node.</p></div>
<blockquote class="prompt rv">{escape(re.sub(r"\s*Return JSON .*?\}\.?", "", p["prompt"]).strip())}</blockquote></section>

<section class="ps faq-w"><div class="faq-s rv"><p class="label">FAQ</p><h2>About this <span class="mk-hi">agent.</span></h2></div><div class="faq">{faqh}</div></section>

<section class="ps"><div class="sec-h"><div class="rv"><p class="label">Same team</p><h2>Works well with</h2></div><a class="tlink rv" href="{root}index.html#roster">All {len(cfg.PRODUCTS)} agents</a></div><div class="roster r3">{"".join(card(x, root) for x in rel)}</div></section>
<nav class="pn" aria-label="More agents"><a href="{root}{page_url(prv)}"><small>← {prv["code"]}</small><b>{escape(prv["name"])}</b></a><a href="{root}{page_url(nxt)}"><small>{nxt["code"]} →</small><b>{escape(nxt["name"])}</b></a></nav>
</div>
<div class="sticky" id="sticky"><div class="wrap sticky-in"><span><b>{escape(p["name"])}</b><em>${p["price"]} one-time</em></span><a class="btn btn-ink" href="{buy_href(p)}">Hire this agent</a></div></div>'''
    return page(f"{p['name']} — AI agent for n8n | Digi Vault", desc, body, root, canon, f"assets/products/{p['slug']}.jpg", "agent", "product", ld)


def SITE_EXTRA(E, cfg, out, img):
    from PIL import Image
    os.makedirs(os.path.join(out, "assets", "products"), exist_ok=True)
    covers = os.path.join(out, "..", "..", "visuals", "covers")
    for p in cfg.PRODUCTS:
        Image.open(os.path.join(covers, f"{p['id']:02d}-{p['slug']}.png")).convert("RGB").crop((64, 60, 1216, 660)).save(os.path.join(out, "assets", "products", f"{p['slug']}.jpg"), quality=90)
    shutil.rmtree(os.path.join(out, "assets", "covers"), ignore_errors=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(_home(cfg))
    urls = [""]
    for p in cfg.PRODUCTS:
        os.makedirs(os.path.join(out, "products"), exist_ok=True)
        open(os.path.join(out, "products", f"{p['slug']}.html"), "w", encoding="utf-8").write(_agent(cfg, p))
        urls.append(f"products/{p['slug']}.html")
    for f, n in (("dv.css", "dv.css"), ("dv.js", "dv.js")):
        shutil.copy(os.path.join(HERE, f), os.path.join(out, "assets", n))
    for f in ("style.css", "app.js"):
        try:
            os.remove(os.path.join(out, "assets", f))
        except OSError:
            pass
    open(os.path.join(out, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                                     + "".join(f"  <url><loc>https://{DOMAIN}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(out, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: https://{DOMAIN}/sitemap.xml\n")
    open(os.path.join(out, "404.html"), "w", encoding="utf-8").write(page("Page not found — Digi Vault", "This page doesn't exist.",
        f'<section class="sec"><div class="wrap nf"><p class="label">404</p><h1>This agent <span class="mk-hi">clocked out.</span></h1><p class="sec-p">The page you&rsquo;re looking for doesn&rsquo;t exist.</p><a class="btn btn-ink btn-lg" href="/index.html#roster">Meet the roster {ARROW}</a></div></section>',
        "/", "404.html", "assets/og.png"))


# ---------------------------------------------------------------- posts, ads, notes
POSTS = [
    dict(slug="launch", kind="team", tag="now hiring", head="Your next hires are [[AI agents.]]", size=92, cta="Meet the team"),
    dict(slug="lead-run", kind="run", product="lead-qualifier-agent", tag="DV-01 · growth", head="It scores the lead. [[You send the reply.]]", size=86),
    dict(slug="rule", kind="list", tag="the rule", head="Autonomous where it's safe. [[Supervised where it matters.]]", size=76,
         items=["Drafts, not auto-sends", "Handoffs with full context", "Instructions in plain English", "Runs in your own n8n", "Every action logged"]),
    dict(slug="support-profile", kind="profile", product="support-agent", tag="DV-06 · customer", head="Answers from [[your FAQ.]] Hands off the rest.", size=84),
    dict(slug="invoice-run", kind="run", product="invoice-agent", dark=True, tag="DV-18 · finance", head="Overdue invoices, [[chased politely.]]", size=88),
    dict(slug="first-hires", kind="list", dark=True, tag="start here", head="Your first [[three hires.]]", size=96,
         items=["Lead Qualifier Agent — never miss a hot lead", "Inbox Agent — open to a sorted inbox", "Invoice Agent — get paid on time", "Then: Support Agent for your website", "Then: Weekly Report Agent for Mondays"]),
]
CAPTIONS = [
    "Digi Vault is open. 20 ready-to-deploy AI agents for n8n — sales, customer, marketing, operations and finance. Each one does a real job, then asks before it acts.\n#AIagents #n8n #automation #smallbusiness",
    "Lead Qualifier Agent: reads every inbound lead, scores it against your ideal customer, logs it — and drafts the reply. You hit send.\n#sales #leadgen #AIagents",
    "Our rule: autonomous where it's safe, supervised where it matters. Agents sort, tag and summarise on their own. Anything that reaches a person waits for you.\n#responsibleAI #automation",
    "Support Agent answers from the FAQ you control and hands real problems to your team with the full conversation.\n#customersupport #AIagents #n8n",
    "Invoice Agent finds overdue invoices every weekday and writes reminders that get firmer over time — never rude. Drafts wait for you.\n#finance #smallbusiness #automation",
    "Not sure where to start? Hire three: Lead Qualifier, Inbox and Invoice. Then add Support and Weekly Report.\n#AIagents #operations",
]
POSTING_NOTE = "Posting plan: LinkedIn + X + Instagram. One post a day for 6 days, then 3 a week. Lead with the run posts (02, 05) — they show the product working."
ADS = [
    dict(slug="full-team", kind="team", tag="the full team", head="20 AI agents. [[One price.]]", size=96, cta="Hire the team"),
    dict(slug="lead-qualifier", kind="product", product="lead-qualifier-agent", tag="most hired", head="Never miss a [[hot lead.]]", size=96, cta="Hire this agent"),
    dict(slug="support-run", kind="run", product="support-agent", tag="ai support agent", head="Answers customers. [[Asks you first.]]", size=88),
]
AD_COPY = [
    ("20 ready-to-deploy AI agents for n8n — leads, support, invoices, content, reports. Each does a real job, then asks before it acts. $299 for the full team, one-time.", "The Full Team — Digi Vault", "Shop now"),
    ("Scores every inbound lead against your ideal customer, logs it and drafts the reply — you hit send. n8n workflow + setup guide. $59.", "Lead Qualifier Agent — $59", "Shop now"),
    ("A website chat agent that answers only from your FAQ and hands real problems to your team. n8n workflow + chat widget + guide. $89.", "Support Agent — $89", "Shop now"),
]
AD_NOTE = ("Campaign: Sales (Advantage+ or manual). US, UK, CA, AU, IE, NZ + EU English speakers, 25–55; interests n8n, Zapier, Make, small business owners, agency owners, RevOps. "
           "$30–60/day across ads 01–02; retarget site visitors with ad 03. No income or 'hours saved' claims; label AI where required.")
RESEARCH_SUMMARY = ("**Why this niche:** teams want AI agents that do real work without risk. Ready-to-deploy agents built on n8n — with written instructions, guardrails and a human approval step — "
                    "sell as premium digital products and demo well when you show a live run. Digi Vault presents 20 of them as a roster of hireable team members, each with a clear job, tools and a manager: you.")
LAUNCH_LOCAL = ""
LAUNCH_INTL = """1. **Checkout** — create the 20 agents + The Full Team in Lemon Squeezy, Gumroad or Stripe and upload the kits from `01-Products` (Full Team buyers get the whole folder, including `00-all-agents-workflows.zip`). Paste the links into `CHECKOUT` / `CHECKOUT_ALL` in `config.py` and rebuild. Until then the buttons open an email to you with the agent's name.
2. **Website** — drag `02-Website` onto app.netlify.com/drop and connect your domain. Product pages are in `products/` (one file per agent, e.g. `products/support-agent.html`); product images are in `assets/products/`. The files assume digivault.io for canonical links, OG images and the sitemap — change `DOMAIN` if different.
3. **Email** — the site uses hello@digivault.io; create it or change `EMAIL`.
4. **Socials** — logo files and banners are in `03-Logo-and-Banners`; post the 6 posts with their captions.
5. **Ads** — ads 01 and 02 first, retarget with 03."""
OPEN_ITEMS = ("- **Name check:** a London crypto-custody firm trades as Digivault (Diginex subsidiary, FCA-registered). Different industry, similar name — get trademark advice before launch.\n"
              "- Checkout links are placeholders (email fallback); domain digivault.io, @digivault and hello@digivault.io are placeholders.\n"
              "- The site promises a 14-day fix-or-refund policy and free updates — keep or change them.\n"
              "- Workflows were checked for structure (all connections valid, all code nodes parse) but not imported into a live n8n — import and test each before selling.\n"
              "- OpenAI model in each Settings node is 'gpt-4.1-mini' — change it to any current model.")

VIDEO_JS = r"""
const { chromium, devices } = require('playwright');
const OUT = process.argv[2], BASE = process.argv[3];
const CUR = `(()=>{const a=()=>{if(document.getElementById('__c'))return;const c=document.createElement('div');c.id='__c';c.style.cssText='position:fixed;z-index:99999;width:20px;height:20px;border-radius:50%;background:rgba(17,17,19,.12);border:2.5px solid #111113;box-shadow:0 0 0 1.5px rgba(255,255,255,.85);pointer-events:none;transform:translate(-50%,-50%)';document.body.appendChild(c);document.addEventListener('mousemove',e=>{c.style.left=e.clientX+'px';c.style.top=e.clientY+'px'})};document.body?a():document.addEventListener('DOMContentLoaded',a)})();`;
const MARK = '<svg viewBox="0 0 64 64" width="120" height="120"><rect width="64" height="64" rx="18" fill="#111113"/><path d="M45.5 22.5A16 16 0 1 0 48 32" fill="none" stroke="#fff" stroke-width="5.5" stroke-linecap="round"/><circle cx="46.2" cy="22.9" r="5.4" fill="#FFD43B"/></svg>';
const intro = s => `<head><link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@700;800&family=Instrument+Sans:wght@400&display=swap" rel="stylesheet"></head><body style="margin:0;height:100vh;display:grid;place-items:center;background:#FAF9F6;color:#111113;font-family:'Instrument Sans'"><div style="text-align:center;animation:i 1.1s ease both"><div style="display:flex;align-items:center;gap:26px;justify-content:center">${MARK}<span style="font-family:'Schibsted Grotesk';font-weight:700;font-size:120px;letter-spacing:-.05em">digivault</span></div><div style="font-family:'Schibsted Grotesk';font-weight:700;font-size:44px;margin-top:26px;letter-spacing:-.03em">AI agents that do the work — <span style="background:linear-gradient(104deg,transparent .3em,#FFD43B .3em,#FFD43B calc(100% - .15em),transparent calc(100% - .15em))">and ask before they act.</span></div><div style="font-size:20px;color:#6E6D74;margin-top:22px">${s}</div></div><style>@keyframes i{from{opacity:0;transform:translateY(20px)}}</style></body>`;
const w = (p, ms) => p.waitForTimeout(ms);
async function sc(p, t, d = 2000) { await p.evaluate(async ({ t, d }) => { const s = scrollY, e = typeof t === 'number' ? t : document.querySelector(t).getBoundingClientRect().top + scrollY - 70; const t0 = performance.now();
  await new Promise(r => { const f = n => { const k = Math.min(1, (n - t0) / d), q = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; scrollTo(0, s + (e - s) * q); k < 1 ? requestAnimationFrame(f) : r(); }; requestAnimationFrame(f); }); }, { t, d }); }
async function mv(p, s) { const b = await p.locator(s).first().boundingBox(); await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2, { steps: 22 }); }
async function ck(p, s) { await mv(p, s); await w(p, 300); await p.locator(s).first().click(); }
(async () => { const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 1440, height: 900 }, recordVideo: { dir: OUT, size: { width: 1440, height: 900 } } }); await c.addInitScript(CUR); const p = await c.newPage();
  await p.setContent(intro('20 ready-to-deploy AI agents for n8n'), { waitUntil: 'networkidle' }); await w(p, 3000);
  await p.goto(BASE, { waitUntil: 'networkidle' }); await p.mouse.move(1000, 520, { steps: 20 }); await w(p, 6000);
  await ck(p, '#demo .run-ok'); await w(p, 4200);
  await sc(p, '#roster'); await w(p, 1100); await ck(p, '.chips .chip >> nth=2'); await w(p, 1500); await ck(p, '.chips .chip >> nth=5'); await w(p, 1500); await ck(p, '.chips .chip >> nth=0'); await w(p, 700);
  await sc(p, '#roster', 500); await mv(p, '.ag >> nth=1'); await w(p, 900); await mv(p, '.ag >> nth=5'); await w(p, 900);
  await ck(p, '.ag >> nth=5'); await p.waitForLoadState('networkidle'); await w(p, 5200);
  for (const y of [760, 1500, 2300, 3100]) { await sc(p, y, 1500); await w(p, 1300); }
  await p.goto(BASE + 'index.html', { waitUntil: 'networkidle' }); await w(p, 1200);
  await sc(p, '#how', 2000); await w(p, 2400); await sc(p, '#approvals', 1600); await w(p, 2600); await sc(p, '#pricing', 1600); await w(p, 2400); await sc(p, '#faq', 1600); await ck(p, '.faq details >> nth=2'); await w(p, 2000);
  const dv = p.video(); await c.close();
  const m = await b.newContext({ ...devices['iPhone 13'], recordVideo: { dir: OUT, size: { width: 390, height: 844 } } }); const mp = await m.newPage();
  await mp.goto(BASE, { waitUntil: 'networkidle' }); await w(mp, 4200); for (const y of [800, 1700, 2700]) { await sc(mp, y, 1400); await w(mp, 900); }
  await mp.tap('.ag >> nth=0'); await mp.waitForLoadState('networkidle'); await w(mp, 3400); for (const y of [900, 1900]) { await sc(mp, y, 1400); await w(mp, 900); }
  const mvid = mp.video(); await m.close(); await b.close();
  console.log(JSON.stringify({ d: await dv.path(), m: await mvid.path() })); })();
"""
