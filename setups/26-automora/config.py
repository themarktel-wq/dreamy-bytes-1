"""Setup 26 — Automora. 25 ready-to-import n8n AI workflows in five departments (Sales, Marketing, Support, Operations,
Admin & Finance), sold in Pakistan (PKR, WhatsApp orders) and the US (USD, card checkout) from one site with a market switch.
Concept: rack (industrial hardware faceplates). Website hand-built below (home + 25 product pages)."""
import json
import os
import re
import shutil
import sys
import zipfile
from html import escape
from urllib.parse import quote

import wfkit
from wfkit import N, _gmail, _if, _note, _parse, _req, _respond, _settings, _sheet_tab, _webhook, sheet_template, WIDGET

HERE = os.path.dirname(os.path.abspath(__file__))
WHATSAPP = "923147352474"            # Pakistan orders (change here + rebuild)
EMAIL = "hello@automora.io"          # placeholder
CHECKOUT = {}                        # US checkout links per slug (Stripe / Lemon Squeezy / Gumroad); empty → WhatsApp with USD price
CHECKOUT_ALL = ""

BRAND = dict(
    name="Automora", wordmark="automora", domain="automora.io", market="intl", concept="rack",
    extra_fonts=["IBM Plex Sans:wght@400;500;600;700", "IBM Plex Mono:wght@400;500"],
    tagline="Plug-in AI workflows for real businesses",
    promise="25 ready-to-import n8n AI workflows for sales, marketing, support, operations and admin — each with a setup guide, a sheet template and a test checklist. Priced in PKR for Pakistan and USD for the US.",
    name_story="Automora = automation + 'more': modules you plug in to get more done. The brand looks like well-made hardware — faceplates, switches, LEDs — because each workflow is a module you plug in and switch on.",
    primary="#17171A", accent="#E4412E", highlight="#E4412E", ink="#17171A", paper="#ECEAE5", soft="#DEDAD2", muted="#6B6862", line="#CFCAC0",
    display_font="IBM Plex Sans", jpeg=True, handle="@automora", whatsapp=WHATSAPP,
    support="Questions? Message us on WhatsApp or email hello@automora.io — a person replies within one business day.",
    license_note="Licence: use in your own business or to deliver work for your clients. Reselling or sharing the files is not allowed.",
    contact_line="Pakistan · United States",
    banner_line="Plug in a workflow. [[Flip it on.]]",
    banner_sub="25 ready-to-import n8n AI workflows · PKR & USD",
    banners={"facebook-cover": (1640, 624), "linkedin-banner": (1584, 396), "og-image": (1200, 630), "instagram-story": (1080, 1920)},
)
CATEGORIES = {"sales": "Sales", "mkt": "Marketing", "support": "Support", "ops": "Operations", "admin": "Admin & Finance"}
DEPT_COLOR = {"sales": "#E4412E", "mkt": "#F2A516", "support": "#3B7BF6", "ops": "#2EB872", "admin": "#7C5CE0"}
CAT_STYLE = {k: ("#17171A", "#FFFFFF", c) for k, c in DEPT_COLOR.items()}

# ---------------------------------------------------------------- brand mark everywhere
E = sys.modules.get("__main__")
if E is not None and hasattr(E, "mark_svg"):
    import pdfgen
    from reportlab.lib import colors as _rc

    def _knob(bg, knob):
        ticks = "".join(f'<line x1="32" y1="9.5" x2="32" y2="12.5" stroke="{knob}" stroke-width="1.6" stroke-linecap="round" transform="rotate({a} 32 32)" opacity=".7"/>' for a in range(-135, 136, 30))
        return (f'<rect width="64" height="64" rx="15" fill="{bg}"/>{ticks}<circle cx="32" cy="32" r="15.5" fill="{knob}"/>'
                f'<line x1="32" y1="32" x2="42.2" y2="21.8" stroke="#E4412E" stroke-width="4.2" stroke-linecap="round"/><circle cx="32" cy="32" r="2.6" fill="{bg}"/>')

    def _mark(b, size=None, fill=None):
        s = f' width="{size}" height="{size}"' if size else ""
        return f'<svg viewBox="0 0 64 64"{s} xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{_knob("#17171A", "#ECEAE5")}</svg>'

    def _brand_html(cfg, size, fs, color, bg=None):
        light = color.lower() in ("#fff", "#ffffff")
        m = f'<svg viewBox="0 0 64 64" width="{size}" height="{size}">{_knob("#ECEAE5", "#17171A") if light else _knob("#17171A", "#ECEAE5")}</svg>'
        return (f'<div class="brand" style="display:flex;align-items:center;gap:{fs*0.32:.0f}px;font-family:\'IBM Plex Sans\',sans-serif;font-weight:600;letter-spacing:-.035em;font-size:{fs}px;color:{color}">'
                f'{m}<span>automora</span></div>')

    def _pdf_logo(c, x, y, s, ink=None):
        k = s / 64.0
        P = lambda px, py: (x + px * k, y + (64 - py) * k)
        c.saveState()
        c.setFillColor(_rc.HexColor("#17171A")); c.roundRect(x, y, s, s, s * 0.23, stroke=0, fill=1)
        c.setFillColor(_rc.HexColor("#ECEAE5")); c.circle(*P(32, 32), 15.5 * k, stroke=0, fill=1)
        c.setStrokeColor(_rc.HexColor("#E4412E")); c.setLineWidth(4.2 * k); c.setLineCap(1)
        c.line(*P(32, 32), *P(42.2, 21.8))
        c.setFillColor(_rc.HexColor("#17171A")); c.circle(*P(32, 32), 2.6 * k, stroke=0, fill=1)
        c.restoreState()

    _orig_cover = pdfgen._cover

    def _pdf_cover(c, doc):
        _orig_cover(c, doc)
        W_, H_ = pdfgen.W, pdfgen.H
        mm = 72 / 25.4
        cx, cy = W_ - 16 * mm - 40 * mm, H_ - 34 * mm - 52 * mm
        c.saveState(); c.setFillColor(_rc.HexColor(doc.meta["style"][0])); c.circle(cx, cy, 28 * mm, stroke=0, fill=1); c.restoreState()
        _pdf_logo(c, cx - 22 * mm, cy - 22 * mm, 44 * mm)

    def _start_md(cfg):
        rows = "\n".join(f"| {p['code']} | {p['name']} | {cfg.CATEGORIES[p['cat']]} | Rs {p['pk']:,} | ${p['us']} |" for p in cfg.PRODUCTS)
        b = cfg.BRAND
        return f"""# Automora — Start here

**Automora** · *{b['tagline']}* · {b['domain']}

{cfg.RESEARCH_SUMMARY}

## What's in this package
| Folder | What it is |
|---|---|
| `01-Products` | 25 workflows — each a zip with the n8n workflow (.json), setup guide (PDF), sheet template (.xlsx){' and chat widget' } — plus `00-all-workflows.zip` for Full Rack buyers |
| `02-Website` | The storefront (home + 25 product pages). Open `index.html`, or drag the folder onto app.netlify.com/drop |
| `03-Logo-and-Banners` | Logo (dark / light / icon / profile) and banners |
| `04-Product-Covers` | 25 product covers (1280×720) |
| `05-Social-Posts` | {len(cfg.POSTS)} posts + captions |
| `06-Ad-Creatives` | {len(cfg.ADS)} ads + ad copy (Pakistan and US) |
| `07-Website-Video` | Website walkthrough video |

## Brand
- **Name:** {b['name_story']}
- **Colours:** ink `#17171A`, aluminium `#ECEAE5`, switch red `#E4412E`, LED green `#2EB872`; department cable colours — Sales red, Marketing amber, Support blue, Operations green, Admin violet.
- **Fonts:** IBM Plex Sans + IBM Plex Mono (free, Google Fonts).

## Products & prices
| Code | Workflow | Department | Pakistan | US |
|---|---|---|---|---|
{rows}

**Full Rack (all 25):** {cfg.BUNDLE['pk_label']} / {cfg.BUNDLE['us_label']}.

## Launch steps
{cfg.LAUNCH_INTL}

## Open items
{cfg.OPEN_ITEMS}
"""

    E.mark_svg, E.brand_html, E.start_md = _mark, _brand_html, _start_md
    pdfgen._logo, pdfgen._cover = _pdf_logo, _pdf_cover

# ---------------------------------------------------------------- 25 workflows
# Each: slug, name, cat, us, pk, badge, tagline, flow[3], tabs{tab:[headers]}, spec(dict), settings_desc, test, ongoing, checks[3]
NEEDS_GMAIL = "OpenAI key, Google Sheets, Gmail"

W = [
    # ======================= SALES
    dict(slug="lead-router", name="Lead Router", cat="sales", us=49, pk=3999, badge="Best seller",
         tagline="Every form lead scored by AI, logged to your sheet, hot ones emailed to you in minutes.",
         flow=[("trigger", "Lead form submitted"), ("ai", "AI scores fit + intent"), ("action", "Sheet row + hot-lead email")],
         tabs={"Leads": ["Date", "Name", "Email", "Company", "Need", "Budget", "Timeline", "Score", "Segment", "Summary", "Next step", "Reply draft", "Status"]},
         spec=dict(pattern="form", title="Tell us about your project", desc="We reply within one business day. Your details are only used to answer you.",
                   fields=[("Name", None, {"requiredField": True}), ("Email", "email", {"requiredField": True}), ("Company", None), ("What do you need?", "textarea", {"requiredField": True}),
                           ("Budget", "dropdown", {"fieldOptions": {"values": [{"option": "Under $1k"}, {"option": "$1k–$5k"}, {"option": "$5k+"}]}}),
                           ("Timeline", "dropdown", {"fieldOptions": {"values": [{"option": "This month"}, {"option": "This quarter"}, {"option": "Exploring"}]}})],
                   settings="  offer: 'What you sell, in one line',\n  idealCustomer: 'Who is a great fit',\n  rubric: '5 = clear need + budget + timeline this quarter; 1 = no fit or spam',\n",
                   system="`You qualify inbound leads for ${cfg.businessName}, which sells: ${cfg.offer}. Ideal customer: ${cfg.idealCustomer}. Rubric: ${cfg.rubric}. Return JSON {score (1-5), segment, summary (1 line), next_step, reply_draft (under 90 words, friendly, no promises)}. Use only the answers given.`",
                   user="JSON.stringify({ name: d.Name, company: d.Company, need: d['What do you need?'], budget: d.Budget, timeline: d.Timeline })",
                   out="{ Date: today, Name: d.Name, Email: d.Email, Company: d.Company || '', Need: d['What do you need?'], Budget: d.Budget || '', Timeline: d.Timeline || '', Score: ai.score, Segment: ai.segment || '', Summary: ai.summary || '', 'Next step': ai.next_step || '', 'Reply draft': ai.reply_draft || '', Status: 'New' }",
                   tab="Leads", alert=("Number(ai.score) >= 4", "=Hot lead: {{ $json.Name }} ({{ $json.Company }}) — {{ $json.Score }}/5",
                                       "={{ $json.Summary }}\n\nNeed: {{ $json.Need }}\nBudget: {{ $json.Budget }} · Timeline: {{ $json.Timeline }}\nEmail: {{ $json.Email }}\n\nSuggested reply:\n{{ $json['Reply draft'] }}")),
         settings_desc="what you sell, your ideal customer and the 1–5 scoring rubric", test="submit three test leads — one great fit, one poor fit, one spam — and compare the scores with your own judgement",
         ongoing="Embed the form link on your site or ads and work the Leads tab daily, hot leads first.",
         checks=["Scores spot-checked against your judgement weekly", "Reply drafts reviewed before sending", "Form says how lead data is used"]),
    dict(slug="follow-up-drafter", name="Follow-up Drafter", cat="sales", us=49, pk=3999, badge=None,
         tagline="Leads that went quiet get a polite, specific follow-up draft every morning.",
         flow=[("trigger", "Weekdays, 9:00"), ("ai", "AI writes the follow-up"), ("check", "Draft waits in Gmail")],
         tabs={"Leads": ["Date", "Name", "Email", "Company", "Need", "Status", "Last contact", "Follow-ups", "Notes"]},
         spec=dict(pattern="each", rule={"interval": [{"field": "weeks", "triggerAtDay": [1, 2, 3, 4, 5], "triggerAtHour": 9}]}, rule_name="Weekdays 9:00", tab="Leads",
                   settings="  offer: 'What you sell, in one line',\n  waitDays: 4,\n  maxFollowUps: 3,\n  tone: 'warm, short, helpful',\n",
                   pick="const cfg = $('Settings').first().json.config, day = 86400000, now = Date.now();\nreturn $input.all().filter(i => { const r = i.json; if (!r.Email) return false;\n  if (!['contacted', 'proposal sent'].includes(String(r.Status).toLowerCase())) return false;\n  const last = r['Last contact'] ? new Date(r['Last contact']).getTime() : 0;\n  return now - last > cfg.waitDays * day && (Number(r['Follow-ups']) || 0) < cfg.maxFollowUps; });",
                   system="`You write follow-up emails for ${cfg.businessName} (${cfg.offer}). Tone: ${cfg.tone}. Reference the lead's need and one useful next step. No pressure, no fake urgency. Return JSON {subject, body (under 110 words)}.`",
                   user="JSON.stringify({ name: d.Name, company: d.Company, need: d.Need, notes: d.Notes, followUpNumber: (Number(d['Follow-ups']) || 0) + 1 })",
                   draft=("={{ $json.Email }}", "={{ $json.ai.subject }}", "={{ $json.ai.body }}"),
                   update=("Email", "{ Email: d.Email, 'Last contact': today, 'Follow-ups': (Number(d['Follow-ups']) || 0) + 1 }")),
         settings_desc="your offer, how many days to wait, the maximum follow-ups and your tone", test="add two leads with Status 'Contacted' and an old 'Last contact' date, run once, and read the drafts in Gmail",
         ongoing="Send or edit the drafts each morning; set Status to 'Won', 'Lost' or 'Paused' to stop follow-ups.",
         checks=["Drafts only — you press send", "Stops after the follow-up limit", "Opt-outs marked 'Paused' immediately"]),
    dict(slug="proposal-writer", name="Proposal Writer", cat="sales", us=59, pk=4999, badge=None,
         tagline="Discovery notes in — a structured first-draft proposal in your inbox in a minute.",
         flow=[("trigger", "Discovery notes submitted"), ("ai", "AI drafts the proposal"), ("action", "Email + Proposals log")],
         tabs={"Proposals": ["Date", "Client", "Package", "Title", "Summary", "Scope", "Timeline", "Status"]},
         spec=dict(pattern="form", title="New proposal", desc="Paste your discovery notes. The draft is emailed to you — you set scope and price.",
                   fields=[("Client", None, {"requiredField": True}), ("Package", "dropdown", {"fieldOptions": {"values": [{"option": "Starter"}, {"option": "Growth"}, {"option": "Scale"}]}}),
                           ("Discovery notes", "textarea", {"requiredField": True})],
                   settings="  services: 'Your services and packages in two lines',\n  paymentTerms: '50% to start, 50% on handover',\n",
                   system="`You draft proposals for ${cfg.businessName}. Services: ${cfg.services}. Payment terms: ${cfg.paymentTerms}. Use only the discovery notes. Never set a price and never promise results. Return JSON {title, summary (client goal in their words), scope_in (array), scope_out (array), timeline (array of 'Week n: milestone'), assumptions (array), next_step}.`",
                   user="`Client: ${d.Client}\\nPackage: ${d.Package}\\n\\n${String(d['Discovery notes']).slice(0, 20000)}`",
                   out="{ Date: today, Client: d.Client, Package: d.Package || '', Title: ai.title || '', Summary: ai.summary || '', Scope: (ai.scope_in || []).join('; '), Timeline: (ai.timeline || []).join('; '), Status: 'Draft' }",
                   tab="Proposals", email=("=Proposal draft: {{ $json.Title }}",
                                           "={{ $json.Title }}\n\nGOAL\n{{ $json.Summary }}\n\nSCOPE\n{{ $json.Scope }}\n\nOUT OF SCOPE\n{{ ($json.__ai.scope_out || []).join('\\n') }}\n\nTIMELINE\n{{ $json.Timeline }}\n\nASSUMPTIONS\n{{ ($json.__ai.assumptions || []).join('\\n') }}\n\nNEXT STEP\n{{ $json.__ai.next_step }}\n\n(Add your price and terms before sending.)")),
         settings_desc="your services, packages and payment terms", test="paste notes from a real discovery call and check that the scope matches what the client actually asked for",
         ongoing="Use it after every discovery call; add the price yourself and send within 24 hours.",
         checks=["Prices always set by you", "Out-of-scope list reviewed", "No promised results or time savings"]),
    dict(slug="meeting-prep-brief", name="Meeting Prep Brief", cat="sales", us=39, pk=2999, badge=None,
         tagline="Two minutes before a call: priorities, smart questions and risks for that account.",
         flow=[("trigger", "Account details submitted"), ("ai", "AI builds the brief"), ("action", "Brief emailed + logged")],
         tabs={"Briefs": ["Date", "Company", "Attendee role", "Goal", "Summary", "Questions", "Risks"]},
         spec=dict(pattern="form", title="Prep a meeting", desc="Paste what you know — site copy, LinkedIn notes, past emails.",
                   fields=[("Company", None, {"requiredField": True}), ("Attendee role", None), ("Meeting goal", None, {"requiredField": True}), ("Notes", "textarea", {"requiredField": True})],
                   settings="  offer: 'What you sell, in one line',\n",
                   system="`You prepare sales meetings for ${cfg.businessName} (${cfg.offer}). Use only the notes. Mark guesses as 'to verify'. Return JSON {summary, likely_priorities (3), questions (5), risks (2), talk_track (3 short lines)}.`",
                   user="JSON.stringify({ company: d.Company, role: d['Attendee role'], goal: d['Meeting goal'], notes: String(d.Notes).slice(0, 15000) })",
                   out="{ Date: today, Company: d.Company, 'Attendee role': d['Attendee role'] || '', Goal: d['Meeting goal'], Summary: ai.summary || '', Questions: (ai.questions || []).join('\\n'), Risks: (ai.risks || []).join('\\n') }",
                   tab="Briefs", email=("=Brief: {{ $json.Company }} — {{ $json.Goal }}",
                                        "={{ $json.Summary }}\n\nPRIORITIES\n- {{ ($json.__ai.likely_priorities || []).join('\\n- ') }}\n\nASK\n{{ $json.Questions }}\n\nRISKS\n{{ $json.Risks }}\n\nTALK TRACK\n- {{ ($json.__ai.talk_track || []).join('\\n- ') }}")),
         settings_desc="your offer", test="prep a brief for a meeting you already had and compare it with what actually came up",
         ongoing="Bookmark the form and run it before every first call.",
         checks=["Guesses marked 'to verify'", "Only notes you're allowed to use", "Brief read before the call, not during"]),
    dict(slug="pipeline-digest", name="Pipeline Digest", cat="sales", us=39, pk=2999, badge=None,
         tagline="Monday morning: stuck deals, risks and this week's focus — from your deals sheet.",
         flow=[("trigger", "Every Monday, 8:00"), ("data", "Reads the Deals sheet"), ("ai", "AI writes the digest")],
         tabs={"Deals": ["Deal", "Company", "Stage", "Value", "Owner", "Last activity", "Next step"]},
         spec=dict(pattern="digest", rule={"interval": [{"field": "weeks", "triggerAtDay": [1], "triggerAtHour": 8}]}, rule_name="Mondays 8:00", tab="Deals",
                   settings="  recipients: 'you@example.com',\n  staleDays: 14,\n",
                   rows="$input.all().map(i => i.json).filter(r => r.Deal && !['won', 'lost'].includes(String(r.Stage).toLowerCase())).slice(0, 200)",
                   system="`You write a Monday pipeline digest for ${cfg.businessName}. A deal is stuck when Last activity is older than ${cfg.staleDays} days. Quote values exactly as given; do not add totals. Return JSON {headline, stuck (array of 'Deal — reason'), at_risk (array), focus (3 actions for this week)}.`",
                   subject="=Pipeline: {{ $json.ai.headline }}",
                   body="={{ $json.ai.headline }}\n\nSTUCK\n- {{ ($json.ai.stuck || []).join('\\n- ') }}\n\nAT RISK\n- {{ ($json.ai.at_risk || []).join('\\n- ') }}\n\nTHIS WEEK\n- {{ ($json.ai.focus || []).join('\\n- ') }}"),
         settings_desc="recipients and how many days without activity counts as stuck", test="run it on your current deals sheet and check every deal it calls stuck",
         ongoing="Read it before your Monday sales meeting and update 'Last activity' as you work.",
         checks=["Values quoted from the sheet only", "Won/Lost deals excluded", "Recipients limited to the sales team"]),
    # ======================= MARKETING
    dict(slug="content-repurposer", name="Content Repurposer", cat="mkt", us=49, pk=3999, badge="Popular",
         tagline="One long piece in — LinkedIn post, X thread, newsletter blurb and hooks out.",
         flow=[("trigger", "Article or transcript in"), ("ai", "AI rewrites per channel"), ("action", "Drafts saved + emailed")],
         tabs={"Content": ["Date", "Title", "LinkedIn post", "X thread", "Newsletter blurb", "Hooks", "Status"]},
         spec=dict(pattern="form", title="Repurpose a piece", desc="Paste an article, transcript or notes.",
                   fields=[("Title", None, {"requiredField": True}), ("Source text", "textarea", {"requiredField": True}), ("Audience", None)],
                   settings="  voice: 'Plain, specific, short sentences.',\n  examples: 'Paste two of your best posts here',\n  banned: 'game-changer, unlock, delve',\n",
                   system="`Repurpose content for ${cfg.businessName}. Voice: ${cfg.voice}. Example posts: ${cfg.examples}. Never use: ${cfg.banned}. Return JSON {linkedin_post (≤1300 chars), x_thread (array of 5-7 posts), newsletter_blurb (≤120 words), hooks (array of 5)}. Facts from the source only.`",
                   user="`Audience: ${d.Audience || 'general'}\\nTitle: ${d.Title}\\n\\n${String(d['Source text']).slice(0, 50000)}`", temp=0.7,
                   out="{ Date: today, Title: d.Title, 'LinkedIn post': ai.linkedin_post || '', 'X thread': (ai.x_thread || []).join('\\n\\n'), 'Newsletter blurb': ai.newsletter_blurb || '', Hooks: (ai.hooks || []).join('\\n'), Status: 'Draft' }",
                   tab="Content", email=("=Drafts ready: {{ $json.Title }}", "=LINKEDIN\n{{ $json['LinkedIn post'] }}\n\nX THREAD\n{{ $json['X thread'] }}\n\nNEWSLETTER\n{{ $json['Newsletter blurb'] }}\n\nHOOKS\n{{ $json.Hooks }}")),
         settings_desc="your voice, two example posts and banned words", test="submit one of your best past articles and compare the drafts with your real voice",
         ongoing="Run every long piece through it; mark drafts 'Posted' in the sheet.",
         checks=["Facts match the source", "Every draft edited before posting", "Credit guests and sources"]),
    dict(slug="caption-autopilot", name="Caption Autopilot", cat="mkt", us=39, pk=2999, badge=None,
         tagline="Rows marked Ready in your content calendar get captions in English and Roman Urdu.",
         flow=[("trigger", "Daily, 10:00"), ("ai", "AI writes captions"), ("action", "Calendar row updated")],
         tabs={"Calendar": ["ID", "Date", "Platform", "Topic", "Notes", "Status", "Caption", "Caption (Roman Urdu)", "Hashtags"]},
         spec=dict(pattern="each", rule={"interval": [{"triggerAtHour": 10}]}, rule_name="Daily 10:00", tab="Calendar",
                   settings="  voice: 'Friendly, clear, no hype',\n  cta: 'Order on WhatsApp',\n",
                   pick="return $input.all().filter(i => i.json.ID && String(i.json.Status).toLowerCase() === 'ready');",
                   system="`Write a social caption for ${cfg.businessName}. Voice: ${cfg.voice}. Call to action: ${cfg.cta}. Max 90 words. No fake claims or urgency. Return JSON {caption, caption_roman_urdu, hashtags (5, relevant)}.`",
                   user="JSON.stringify({ platform: d.Platform, topic: d.Topic, notes: d.Notes })", temp=0.7,
                   update=("ID", "{ ID: d.ID, Caption: d.ai.caption || '', 'Caption (Roman Urdu)': d.ai.caption_roman_urdu || '', Hashtags: (d.ai.hashtags || []).join(' '), Status: 'Review' }")),
         settings_desc="your voice and call to action", test="mark two calendar rows 'Ready', run once and read the captions in the sheet",
         ongoing="Plan topics weekly, review captions (Status 'Review'), then schedule them in Meta Business Suite.",
         checks=["Every caption reviewed before posting", "Images you own or have rights to", "No misleading offers"]),
    dict(slug="seo-brief-builder", name="SEO Brief Builder", cat="mkt", us=39, pk=2999, badge=None,
         tagline="A keyword in — angle, outline, questions to answer and sources needed out.",
         flow=[("trigger", "Keyword submitted"), ("ai", "AI builds the brief"), ("action", "Brief saved + emailed")],
         tabs={"Briefs": ["Date", "Keyword", "Intent", "Angle", "Outline", "Questions", "Sources needed", "Status"]},
         spec=dict(pattern="form", title="New SEO brief", desc="One keyword per brief. Add what the top results miss.",
                   fields=[("Keyword", None, {"requiredField": True}), ("Search intent", "dropdown", {"fieldOptions": {"values": [{"option": "Informational"}, {"option": "Commercial"}, {"option": "Transactional"}]}}),
                           ("Audience", None), ("What current results miss", "textarea")],
                   settings="  site: 'yourdomain.com — what you sell',\n  pages: 'Key pages to link to',\n",
                   system="`You write SEO content briefs for ${cfg.site}. Link to: ${cfg.pages}. No invented statistics — list facts that need a source. Return JSON {title_options (3), angle, outline (array of H2/H3 lines), questions (8), sources_needed (array), internal_links (array)}.`",
                   user="JSON.stringify({ keyword: d.Keyword, intent: d['Search intent'], audience: d.Audience, gaps: d['What current results miss'] })",
                   out="{ Date: today, Keyword: d.Keyword, Intent: d['Search intent'] || '', Angle: ai.angle || '', Outline: (ai.outline || []).join('\\n'), Questions: (ai.questions || []).join('\\n'), 'Sources needed': (ai.sources_needed || []).join('\\n'), Status: 'Brief' }",
                   tab="Briefs", email=("=SEO brief: {{ $json.Keyword }}", "=TITLES\n- {{ ($json.__ai.title_options || []).join('\\n- ') }}\n\nANGLE\n{{ $json.Angle }}\n\nOUTLINE\n{{ $json.Outline }}\n\nANSWER THESE\n{{ $json.Questions }}\n\nSOURCES NEEDED\n{{ $json['Sources needed'] }}")),
         settings_desc="your site, what you sell and the pages to link to", test="brief a keyword you already rank for and compare with your existing page",
         ongoing="Brief one keyword a week; write with real examples and sources.",
         checks=["Every statistic gets a source", "Written for people first", "Refresh date set on publish"]),
    dict(slug="review-reply-drafter", name="Review Reply Drafter", cat="mkt", us=29, pk=2499, badge=None,
         tagline="Paste a review — get a reply that mentions what the customer said; bad ones flagged.",
         flow=[("trigger", "Review submitted"), ("ai", "AI drafts the reply"), ("check", "Low ratings flagged")],
         tabs={"Reviews": ["Date", "Platform", "Rating", "Customer", "Review", "Reply", "Issue", "Status"]},
         spec=dict(pattern="form", title="Reply to a review", desc="Paste the review exactly as written.",
                   fields=[("Platform", "dropdown", {"fieldOptions": {"values": [{"option": "Google"}, {"option": "Facebook"}, {"option": "Daraz"}, {"option": "Other"}]}}),
                           ("Rating", "dropdown", {"fieldOptions": {"values": [{"option": "5"}, {"option": "4"}, {"option": "3"}, {"option": "2"}, {"option": "1"}]}}),
                           ("Customer name", None), ("Review text", "textarea", {"requiredField": True})],
                   settings="  tone: 'Warm, specific, professional',\n  signOff: '— The team',\n",
                   system="`You reply to customer reviews for ${cfg.businessName}. Tone: ${cfg.tone}. Mention one specific thing the customer said. For complaints: apologise, no excuses, invite them to message you. Never offer refunds or discounts. Sign off: ${cfg.signOff}. Return JSON {reply (under 80 words), issue (short or empty), needs_owner (boolean)}.`",
                   user="JSON.stringify({ rating: d.Rating, name: d['Customer name'], review: d['Review text'] })",
                   out="{ Date: today, Platform: d.Platform || '', Rating: d.Rating || '', Customer: d['Customer name'] || '', Review: d['Review text'], Reply: ai.reply || '', Issue: ai.issue || '', Status: 'Draft' }",
                   tab="Reviews", alert=("!!ai.needs_owner || Number(d.Rating) <= 2", "=Review needs you: {{ $json.Rating }}★ on {{ $json.Platform }}",
                                         "={{ $json.Review }}\n\nIssue: {{ $json.Issue }}\n\nSuggested reply:\n{{ $json.Reply }}")),
         settings_desc="your tone and sign-off", test="paste a 5-star, a 3-star and a 1-star review and check each reply",
         ongoing="Reply within a day; fix the issue behind every flagged review.",
         checks=["Replies posted by a person", "No refunds or offers in public replies", "Low ratings handled personally"]),
    dict(slug="newsletter-digest", name="Industry News Digest", cat="mkt", us=39, pk=2999, badge=None,
         tagline="Every Friday: your industry's news feed turned into a newsletter-ready digest.",
         flow=[("trigger", "Every Friday, 9:00"), ("data", "Reads your news feed"), ("ai", "AI writes the digest")],
         tabs={},
         spec=dict(pattern="rss", rule={"interval": [{"field": "weeks", "triggerAtDay": [5], "triggerAtHour": 9}]}, rule_name="Fridays 9:00",
                   settings="  feedUrl: 'https://example.com/feed.xml',\n  audience: 'small business owners',\n",
                   system="`You write a weekly industry digest for ${cfg.businessName}'s newsletter. Audience: ${cfg.audience}. Use only these items; keep each link exactly. Return JSON {subject, intro (2 lines), items (array of {title, why_it_matters, link}), takeaway}.`",
                   subject="=Digest draft: {{ $json.ai.subject }}",
                   body="={{ $json.ai.intro }}\n\n{{ ($json.ai.items || []).map(x => '• ' + x.title + '\\n  ' + x.why_it_matters + '\\n  ' + x.link).join('\\n\\n') }}\n\n{{ $json.ai.takeaway }}"),
         settings_desc="the RSS feed of a trusted industry source and your audience", test="point it at a feed you read anyway and check every link opens the right article",
         ongoing="Edit the Friday draft, add one personal line and send it from your email tool.",
         checks=["Links checked before sending", "Sources credited", "Only feeds you trust"]),
    # ======================= SUPPORT
    dict(slug="inbox-triage", name="Inbox Triage", cat="support", us=49, pk=3999, badge=None,
         tagline="Every new email labelled, prioritised and summarised — reply drafts waiting.",
         flow=[("trigger", "New email in Gmail"), ("ai", "AI labels + drafts"), ("check", "Draft waits for you")],
         tabs={"Inbox": ["Date", "From", "Subject", "Label", "Priority", "Summary", "Needs reply"]},
         spec=dict(pattern="gmail"),
         settings_desc="your labels, VIP senders and tone", test="send yourself five different test emails (client, invoice, newsletter, urgent issue, cold pitch) and check labels and drafts",
         ongoing="Drafts appear in the Gmail thread; scan the Inbox tab weekly for wrong labels.",
         checks=["Drafts only — you press send", "Sensitive senders excluded", "Weekly label accuracy check"]),
    dict(slug="website-chat-agent", name="Website Chat Agent", cat="support", us=69, pk=5999, badge="Popular",
         tagline="A chat widget that answers from your FAQ sheet and hands off to a person when unsure.",
         flow=[("trigger", "Visitor sends a message"), ("ai", "Answers from your FAQ"), ("check", "Handoff + log")],
         tabs={"FAQ": ["Question", "Answer", "Link"], "Conversations": ["Time", "Session", "Message", "Reply", "Handoff"]},
         spec=dict(pattern="chat", widget=True),
         settings_desc="company name, tone, opening hours and the handoff email", test="activate, paste the webhook URL into chat-widget.html and run the 20 test questions in the guide (include off-topic and angry ones)",
         ongoing="Read the Conversations tab weekly and add missing answers to the FAQ.",
         checks=["Says it's an AI assistant", "Handoff email reaches a person", "Answers match the FAQ"],
         chat=("Can I change my plan mid-month?", "Yes — upgrades apply right away and are prorated. Want the billing link?")),
    dict(slug="ticket-classifier", name="Ticket Classifier", cat="support", us=39, pk=2999, badge=None,
         tagline="Support requests sorted by category and priority, with a suggested first reply.",
         flow=[("trigger", "Support form submitted"), ("ai", "AI sorts + suggests reply"), ("action", "Tickets row + urgent alert")],
         tabs={"Tickets": ["Date", "Name", "Email", "Account / order", "Subject", "Message", "Category", "Priority", "Summary", "Suggested reply", "Status"]},
         spec=dict(pattern="form", title="Contact support", desc="Tell us what happened — a person reads every request.",
                   fields=[("Name", None, {"requiredField": True}), ("Email", "email", {"requiredField": True}), ("Account or order ID", None), ("Subject", None, {"requiredField": True}), ("Message", "textarea", {"requiredField": True})],
                   settings="  categories: 'Billing, Delivery, Technical, Account, Other',\n",
                   system="`You triage support requests for ${cfg.businessName}. Categories: ${cfg.categories}. Priority 1 = urgent (outage, payment failed, safety), 3 = low. Return JSON {category, priority (1-3), summary (1 line), suggested_reply (under 90 words, no promises about refunds or dates)}.`",
                   user="JSON.stringify({ subject: d.Subject, message: String(d.Message).slice(0, 8000) })",
                   out="{ Date: today, Name: d.Name, Email: d.Email, 'Account / order': d['Account or order ID'] || '', Subject: d.Subject, Message: d.Message, Category: ai.category || '', Priority: ai.priority, Summary: ai.summary || '', 'Suggested reply': ai.suggested_reply || '', Status: 'Open' }",
                   tab="Tickets", alert=("Number(ai.priority) === 1", "=URGENT ticket: {{ $json.Subject }}", "={{ $json.Summary }}\n\nFrom: {{ $json.Name }} <{{ $json.Email }}>\n\n{{ $json.Message }}\n\nSuggested reply:\n{{ $json['Suggested reply'] }}")),
         settings_desc="your ticket categories", test="submit one urgent, one billing and one 'how do I' request and check category and priority",
         ongoing="Work the Tickets tab by priority; adjust categories as patterns appear.",
         checks=["A person sends every reply", "Urgent alerts go to someone on duty", "Customer data stays in your sheet"]),
    dict(slug="faq-gap-finder", name="FAQ Gap Finder", cat="support", us=29, pk=2499, badge=None,
         tagline="Weekly: the questions your chat agent couldn't answer — with suggested FAQ entries.",
         flow=[("trigger", "Every Friday, 16:00"), ("data", "Reads chat log"), ("ai", "AI finds the gaps")],
         tabs={"Conversations": ["Time", "Session", "Message", "Reply", "Handoff"]},
         spec=dict(pattern="digest", rule={"interval": [{"field": "weeks", "triggerAtDay": [5], "triggerAtHour": 16}]}, rule_name="Fridays 16:00", tab="Conversations",
                   settings="  recipients: 'you@example.com',\n",
                   rows="$input.all().map(i => i.json).filter(r => r.Message && (String(r.Handoff).toLowerCase() === 'true')).slice(-300)",
                   system="`These chat messages were handed to a person because the agent couldn't answer. Group them into topics and suggest an FAQ entry for each. Return JSON {gaps (array of {question, count, suggested_answer}), note}. Never invent policies — mark answers that need the owner's input with [CHECK].`",
                   subject="=FAQ gaps this week: {{ ($json.ai.gaps || []).length }} topics",
                   body="={{ ($json.ai.gaps || []).map(g => g.question + ' (' + g.count + ')\\n  Suggested: ' + g.suggested_answer).join('\\n\\n') }}\n\n{{ $json.ai.note || '' }}"),
         settings_desc="who receives the weekly email", test="run it on a week of Conversations from the Website Chat Agent",
         ongoing="Add the top two gaps to your FAQ sheet every Friday.",
         checks=["[CHECK] answers confirmed by the owner", "No customer names in the email", "FAQ updated weekly"]),
    dict(slug="feedback-tagger", name="Feedback Tagger", cat="support", us=39, pk=2999, badge=None,
         tagline="Survey answers and reviews tagged by theme and sentiment, with a weekly summary.",
         flow=[("trigger", "Every Friday, 16:00"), ("ai", "AI tags theme + sentiment"), ("action", "Tags saved + digest")],
         tabs={"Feedback": ["ID", "Date", "Source", "Text", "Theme", "Sentiment", "Summary", "Tagged"]},
         spec=dict(pattern="feedback"),
         settings_desc="your product themes", test="paste 20 real feedback rows, run once and check the tags",
         ongoing="Turn the top theme into one fix or FAQ each week.",
         checks=["Quotes real and anonymous", "Counts match the sheet", "Each top theme gets an owner"]),
    # ======================= OPERATIONS
    dict(slug="meeting-to-tasks", name="Meeting → Tasks", cat="ops", us=39, pk=2999, badge=None,
         tagline="Paste a transcript — decisions, owners and deadlines land in your task sheet.",
         flow=[("trigger", "Transcript submitted"), ("ai", "AI extracts actions"), ("action", "Tasks + summary email")],
         tabs={"Tasks": ["Meeting", "Date", "Task", "Owner", "Due", "Status"]},
         spec=dict(pattern="meeting"),
         settings_desc="your team list (names and emails)", test="paste a real transcript and check owners and dates against your memory",
         ongoing="Run it after every meeting; owners confirm their tasks.",
         checks=["Owners confirmed by the meeting lead", "'Not set' instead of invented dates", "Confidential meetings excluded"]),
    dict(slug="kpi-digest", name="Weekly KPI Digest", cat="ops", us=39, pk=2999, badge=None,
         tagline="Monday 8:00 — your numbers explained in plain English, straight from your sheet.",
         flow=[("trigger", "Every Monday, 8:00"), ("data", "Reads Metrics sheet"), ("ai", "AI explains changes")],
         tabs={"Metrics": ["Week", "Revenue", "Orders", "New customers", "Leads", "Conversion %", "Support tickets", "Notes"]},
         spec=dict(pattern="digest", rule={"interval": [{"field": "weeks", "triggerAtDay": [1], "triggerAtHour": 8}]}, rule_name="Mondays 8:00", tab="Metrics",
                   settings="  recipients: 'you@example.com, team@example.com',\n  focus: 'Revenue, orders, conversion',\n",
                   rows="$input.all().map(i => i.json).filter(r => r.Week).slice(-6)",
                   system="`You write a weekly KPI digest for ${cfg.businessName}. Focus: ${cfg.focus}. Quote numbers exactly as given; the only calculation allowed is week-over-week change. Return JSON {headline, wins (3), risks (3), actions (3)}.`",
                   subject="=Weekly KPIs: {{ $json.ai.headline }}",
                   body="={{ $json.ai.headline }}\n\nWINS\n- {{ ($json.ai.wins || []).join('\\n- ') }}\n\nRISKS\n- {{ ($json.ai.risks || []).join('\\n- ') }}\n\nTHIS WEEK\n- {{ ($json.ai.actions || []).join('\\n- ') }}"),
         settings_desc="recipients and the metrics that matter most", test="run it on last month's rows and check every number against the sheet",
         ongoing="Add a row per week (or let other workflows fill it) and read it Monday.",
         checks=["Numbers copied, never generated", "First month checked by hand", "Team-only recipients"]),
    dict(slug="sop-writer", name="SOP Writer", cat="ops", us=39, pk=2999, badge=None,
         tagline="Talk through a process once — get a clean, numbered SOP with checks and owner.",
         flow=[("trigger", "Notes or transcript in"), ("ai", "AI structures the SOP"), ("action", "SOP emailed + indexed")],
         tabs={"SOPs": ["Date", "Process", "Owner", "Purpose", "Steps", "Review date"]},
         spec=dict(pattern="form", title="Write an SOP", desc="Paste a transcript of someone explaining the process, or rough notes.",
                   fields=[("Process name", None, {"requiredField": True}), ("Owner", None, {"requiredField": True}), ("Transcript or notes", "textarea", {"requiredField": True})],
                   settings="  reviewMonths: 6,\n",
                   system="`Turn this process explanation for ${cfg.businessName} into an SOP. One action per step; keep the expert's exact wording where it's precise. Return JSON {purpose, when_to_use, tools (array), steps (array), checks (array), mistakes (array), escalation}.`",
                   user="`Process: ${d['Process name']}\\nOwner: ${d.Owner}\\n\\n${String(d['Transcript or notes']).slice(0, 40000)}`", temp=0.2,
                   out="{ Date: today, Process: d['Process name'], Owner: d.Owner, Purpose: ai.purpose || '', Steps: (ai.steps || []).map((s, n) => (n + 1) + '. ' + s).join('\\n'), 'Review date': new Date(Date.now() + cfg.reviewMonths * 30 * 86400000).toISOString().slice(0, 10) }",
                   tab="SOPs", email=("=SOP draft: {{ $json.Process }}",
                                      "={{ $json.Process }} — owner {{ $json.Owner }}\n\nPURPOSE\n{{ $json.Purpose }}\n\nWHEN\n{{ $json.__ai.when_to_use }}\n\nTOOLS\n{{ ($json.__ai.tools || []).join(', ') }}\n\nSTEPS\n{{ $json.Steps }}\n\nCHECKS\n- {{ ($json.__ai.checks || []).join('\\n- ') }}\n\nCOMMON MISTAKES\n- {{ ($json.__ai.mistakes || []).join('\\n- ') }}\n\nESCALATION\n{{ $json.__ai.escalation }}")),
         settings_desc="how often SOPs should be reviewed", test="record someone explaining a real task for 10 minutes, paste the transcript and have them correct the draft",
         ongoing="Store approved SOPs in one folder; someone new tests each SOP once.",
         checks=["Expert approves every SOP", "Tested by someone new", "Payment/access steps double-checked"]),
    dict(slug="standup-summary", name="Daily Standup Summary", cat="ops", us=29, pk=2499, badge=None,
         tagline="Team posts a 30-second update; at 11:00 everyone gets one clear summary with blockers.",
         flow=[("trigger", "Team update form"), ("ai", "AI summarises at 11:00"), ("action", "Summary emailed")],
         tabs={"Updates": ["Date", "Name", "Yesterday", "Today", "Blockers"]},
         spec=dict(pattern="standup"),
         settings_desc="team recipients and summary time", test="have three teammates submit an update, then run the 11:00 branch manually",
         ongoing="Share the form link in your team chat; deal with blockers first.",
         checks=["Blockers get an owner the same day", "No performance judgements in the summary", "Team-only recipients"]),
    dict(slug="task-reminder", name="Task Due Reminder", cat="ops", us=29, pk=2499, badge=None,
         tagline="Every morning, owners get a friendly nudge for tasks due today or overdue.",
         flow=[("trigger", "Weekdays, 9:00"), ("ai", "AI writes the nudge"), ("action", "Email to each owner")],
         tabs={"Tasks": ["Task", "Owner", "Owner email", "Due", "Status", "Reminded"]},
         spec=dict(pattern="each", rule={"interval": [{"field": "weeks", "triggerAtDay": [1, 2, 3, 4, 5], "triggerAtHour": 9}]}, rule_name="Weekdays 9:00", tab="Tasks",
                   settings="  tone: 'friendly and short',\n",
                   pick="const today = new Date().toISOString().slice(0, 10);\nreturn $input.all().filter(i => { const r = i.json; return r.Task && r['Owner email'] && String(r.Status).toLowerCase() !== 'done' && r.Due && String(r.Due).slice(0, 10) <= today && String(r.Reminded).slice(0, 10) !== today; });",
                   system="`Write a short reminder from ${cfg.businessName}'s task tracker. Tone: ${cfg.tone}. Mention the task and due date; offer help if blocked. Return JSON {subject, body (under 60 words)}.`",
                   user="JSON.stringify({ task: d.Task, owner: d.Owner, due: d.Due })",
                   send=("={{ $json['Owner email'] }}", "={{ $json.ai.subject }}", "={{ $json.ai.body }}"),
                   update=("Task", "{ Task: d.Task, Reminded: today }")),
         settings_desc="the tone of reminders", test="add a task due today with your own email as owner and run once",
         ongoing="Keep Status current; 'Done' stops reminders.",
         checks=["Only teammates who agreed get reminders", "One reminder per task per day", "Overdue tasks reviewed weekly"]),
    # ======================= ADMIN & FINANCE
    dict(slug="invoice-chaser", name="Invoice Chaser", cat="admin", us=49, pk=3999, badge=None,
         tagline="Overdue invoices found every weekday, polite reminders drafted — never twice a week.",
         flow=[("trigger", "Weekdays, 9:00"), ("ai", "AI writes the reminder"), ("check", "Draft in Gmail")],
         tabs={"Invoices": ["Invoice #", "Client", "Email", "Amount", "Currency", "Due date", "Status", "Last reminder", "Reminders sent"]},
         spec=dict(pattern="each", rule={"interval": [{"field": "weeks", "triggerAtDay": [1, 2, 3, 4, 5], "triggerAtHour": 9}]}, rule_name="Weekdays 9:00", tab="Invoices",
                   settings="  paymentLink: 'https://your-payment-link',\n  tone: 'friendly',\n",
                   pick="const day = 86400000, now = Date.now();\nreturn $input.all().filter(i => { const r = i.json; if (!r['Invoice #'] || String(r.Status).toLowerCase() === 'paid') return false;\n  const due = new Date(r['Due date']).getTime(); if (!due || due > now) return false;\n  const last = r['Last reminder'] ? new Date(r['Last reminder']).getTime() : 0; return now - last > 7 * day; })\n  .map(i => ({ json: { ...i.json, daysOverdue: Math.floor((now - new Date(i.json['Due date']).getTime()) / day) } }));",
                   system="`You write payment reminders for ${cfg.businessName}. Tone: ${cfg.tone}; firmer after 30 days, never threatening. Include this payment link: ${cfg.paymentLink}. Return JSON {subject, body (3 short paragraphs; offer help if there is a problem)}.`",
                   user="JSON.stringify({ invoice: d['Invoice #'], client: d.Client, amount: d.Amount, currency: d.Currency, due: d['Due date'], daysOverdue: d.daysOverdue })",
                   draft=("={{ $json.Email }}", "={{ $json.ai.subject }}", "={{ $json.ai.body }}"),
                   update=("Invoice #", "{ 'Invoice #': d['Invoice #'], 'Last reminder': today, 'Reminders sent': (Number(d['Reminders sent']) || 0) + 1 }")),
         settings_desc="your payment link and tone", test="add one overdue test invoice with your own email and run once",
         ongoing="Send drafts each morning; mark invoices Paid the day money arrives.",
         checks=["Drafts reviewed before sending", "Paid invoices marked the same day", "Max one reminder a week"]),
    dict(slug="expense-extractor", name="Expense Extractor", cat="admin", us=39, pk=2999, badge=None,
         tagline="Paste a receipt or bill — vendor, date, total and category land in your ledger.",
         flow=[("trigger", "Receipt text submitted"), ("ai", "AI reads the details"), ("action", "Ledger row (+ CHECK flag)")],
         tabs={"Ledger": ["Date", "Vendor", "Category", "Amount", "Currency", "Paid by", "Method", "Confidence", "Check"]},
         spec=dict(pattern="form", title="Log an expense", desc="Paste the receipt text (from the email or an OCR app).",
                   fields=[("Receipt text", "textarea", {"requiredField": True}), ("Paid by", None),
                           ("Method", "dropdown", {"fieldOptions": {"values": [{"option": "Card"}, {"option": "Bank"}, {"option": "Cash"}, {"option": "JazzCash"}, {"option": "Easypaisa"}]}})],
                   settings="  categories: 'Stock, Delivery, Ads, Software, Utilities, Travel, Food, Other',\n  currency: 'PKR',\n",
                   system="`Extract expense details. Categories: ${cfg.categories}. Default currency ${cfg.currency}. If a field is unreadable use null. Return JSON {vendor, date (YYYY-MM-DD), total (number), currency, category, confidence ('high' | 'low')}.`",
                   user="String(d['Receipt text']).slice(0, 8000)", temp=0,
                   out="{ Date: ai.date || today, Vendor: ai.vendor || '', Category: ai.category || 'Other', Amount: ai.total, Currency: ai.currency || cfg.currency, 'Paid by': d['Paid by'] || '', Method: d.Method || '', Confidence: ai.confidence || 'low', Check: ai.confidence === 'high' ? 'OK' : 'CHECK' }",
                   tab="Ledger"),
         settings_desc="your expense categories and default currency", test="paste five real receipts, including a messy one, and compare the rows",
         ongoing="Log receipts the day you get them; clear CHECK rows weekly.",
         checks=["CHECK rows verified by hand", "Original receipt kept", "Monthly totals reconciled"]),
    dict(slug="cv-screener", name="CV Screener", cat="admin", us=49, pk=3999, badge=None,
         tagline="Applications scored against your job-related rubric — with interview questions ready.",
         flow=[("trigger", "Application form"), ("ai", "AI scores vs rubric"), ("check", "You decide")],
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
         ongoing="Answer every applicant, including a polite no.",
         checks=["Rubric is job-related only", "A person makes every decision", "Applicants told how review works"]),
    dict(slug="doc-summarizer", name="Document Summarizer", cat="admin", us=29, pk=2499, badge=None,
         tagline="Long documents in — summary, key points, dates and action items out.",
         flow=[("trigger", "Document text submitted"), ("ai", "AI summarises"), ("action", "Summary emailed + logged")],
         tabs={"Docs": ["Date", "Title", "Summary", "Key dates", "Actions"]},
         spec=dict(pattern="form", title="Summarise a document", desc="Paste the text. Not legal or financial advice.",
                   fields=[("Title", None, {"requiredField": True}), ("Document text", "textarea", {"requiredField": True}),
                           ("Focus", "dropdown", {"fieldOptions": {"values": [{"option": "General summary"}, {"option": "Action items"}, {"option": "Key dates"}, {"option": "Risks"}]}})],
                   settings="",
                   system="`Summarise this document for ${cfg.businessName}. Focus: requested by the user. Quote dates and amounts exactly. This is a reading aid, not legal or financial advice. Return JSON {summary (5 lines), key_points (array), dates (array), actions (array), questions (array of things to clarify)}.`",
                   user="`Focus: ${d.Focus}\\nTitle: ${d.Title}\\n\\n${String(d['Document text']).slice(0, 60000)}`", temp=0.2,
                   out="{ Date: today, Title: d.Title, Summary: ai.summary || '', 'Key dates': (ai.dates || []).join('\\n'), Actions: (ai.actions || []).join('\\n') }",
                   tab="Docs", email=("=Summary: {{ $json.Title }}", "={{ $json.Summary }}\n\nKEY POINTS\n- {{ ($json.__ai.key_points || []).join('\\n- ') }}\n\nDATES\n{{ $json['Key dates'] }}\n\nACTIONS\n{{ $json.Actions }}\n\nCLARIFY\n- {{ ($json.__ai.questions || []).join('\\n- ') }}")),
         settings_desc="nothing beyond your business name and email", test="summarise a document you know well and check every date and amount",
         ongoing="Use it to read faster — always check the original before acting.",
         checks=["Dates and amounts checked in the original", "No confidential data in unapproved tools", "Not used as legal advice"]),
    dict(slug="cash-snapshot", name="Weekly Cash Snapshot", cat="admin", us=39, pk=2999, badge=None,
         tagline="Monday: money in, money out and top categories — calculated in code, explained by AI.",
         flow=[("trigger", "Every Monday, 8:00"), ("data", "Totals calculated"), ("ai", "AI explains the week")],
         tabs={"Transactions": ["Date", "Description", "Category", "In", "Out"]},
         spec=dict(pattern="cash"),
         settings_desc="recipients and currency", test="paste last month's transactions and check the totals against your bank",
         ongoing="Add transactions weekly (or import from your bank CSV) and read the Monday email.",
         checks=["Totals calculated in code, not by AI", "Reconciled with the bank monthly", "Owner-only recipients"]),
]

# ---------------------------------------------------------------- workflow builder
TODAY = "const today = new Date().toISOString().slice(0, 10);"


def _wf_form(w, p, s):
    _note(w, p["name"], p["tagline"], NEEDS_GMAIL, list(p["tabs"]))
    N.form(w, "Form", s["title"], s["desc"], s["fields"], [0, 0], p["slug"])
    _settings(w, [240, 0], s.get("settings", ""))
    N.code(w, "Build AI request", _req(s["system"], s["user"], s.get("temp", 0.3)), [480, 0])
    N.openai(w, "AI step", [720, 0])
    alert = s.get("alert")
    N.code(w, "Shape row", f"""// AI answer + form data → one row (helper fields start with __).
const cfg = $('Settings').first().json.config; {TODAY}
return $input.all().map((item, i) => {{
  const d = $('Build AI request').all()[i].json; let ai = {{}};
  try {{ ai = JSON.parse(item.json.choices[0].message.content); }} catch (e) {{ ai = {{ error: 'AI response was not valid JSON' }}; }}
  const row = {s["out"]};
  return {{ json: {{ ...row, __ai: ai, __alert: {alert[0] if alert else "false"} }}, pairedItem: {{ item: i }} }};
}});""", [960, 0])
    N.code(w, "Sheet columns", "return $input.all().map((it, i) => { const row = {}; for (const [k, v] of Object.entries(it.json)) if (!k.startsWith('__')) row[k] = v; return { json: row, pairedItem: { item: i } }; });", [1200, -140])
    _sheet_tab(w, f"Save to {s['tab']}", s["tab"], [1440, -140])
    w.chain("Form", "Settings", "Build AI request", "AI step", "Shape row", "Sheet columns", f"Save to {s['tab']}")
    if alert:
        to = f"={{{{ $('Settings').first().json.config.{s.get('alert_to', 'ownerEmail')} }}}}"
        _if(w, "Alert?", "={{ $json.__alert }}", [1200, 120])
        _gmail(w, "Alert email", to, alert[1], alert[2], [1440, 120])
        w.link("Shape row", "Alert?"); w.link("Alert?", "Alert email", 0)
    if s.get("email"):
        _gmail(w, "Email the result", "={{ $('Settings').first().json.config.ownerEmail }}", s["email"][0], s["email"][1], [1200, 300])
        w.link("Shape row", "Email the result")


def _wf_digest(w, p, s):
    _note(w, p["name"], p["tagline"], NEEDS_GMAIL, list(p["tabs"]))
    w.add(s["rule_name"], "scheduleTrigger", 1.2, {"rule": s["rule"]}, [0, 0])
    _settings(w, [240, 0], s["settings"])
    N.sheet_read(w, f"Read {s['tab']}", s["tab"], [480, 0])
    N.code(w, "Build AI request", f"""// Rows → one AI request.
const cfg = $('Settings').first().json.config;
const rows = {s["rows"]};
const system = {s["system"]};
return [{{ json: {{ count: rows.length, body: {{ model: cfg.model, temperature: 0.3, response_format: {{ type: 'json_object' }}, messages: [{{ role: 'system', content: system }}, {{ role: 'user', content: JSON.stringify(rows) }}] }} }} }}];""", [720, 0])
    N.openai(w, "AI step", [960, 0])
    _parse(w, "Read AI answer", "Build AI request", [1200, 0])
    _gmail(w, "Email the digest", "={{ $('Settings').first().json.config.recipients }}", s["subject"], s["body"], [1440, 0])
    w.chain(s["rule_name"], "Settings", f"Read {s['tab']}", "Build AI request", "AI step", "Read AI answer", "Email the digest")


def _wf_each(w, p, s):
    _note(w, p["name"], p["tagline"], NEEDS_GMAIL, list(p["tabs"]))
    w.add(s["rule_name"], "scheduleTrigger", 1.2, {"rule": s["rule"]}, [0, 0])
    _settings(w, [240, 0], s["settings"])
    N.sheet_read(w, f"Read {s['tab']}", s["tab"], [480, 0])
    N.code(w, "Pick rows", s["pick"], [720, 0])
    N.code(w, "Build AI request", _req(s["system"], s["user"], s.get("temp", 0.3)), [960, 0])
    N.openai(w, "AI step", [1200, 0])
    _parse(w, "Read AI answer", "Build AI request", [1440, 0])
    w.chain(s["rule_name"], "Settings", f"Read {s['tab']}", "Pick rows", "Build AI request", "AI step", "Read AI answer")
    if s.get("draft"):
        to, sub, msg = s["draft"]
        w.add("Create Gmail draft", "gmail", 2.1, {"resource": "draft", "subject": sub, "message": msg, "options": {"sendTo": to}}, [1680, -140])
        w.link("Read AI answer", "Create Gmail draft")
    if s.get("send"):
        to, sub, msg = s["send"]
        _gmail(w, "Send reminder", to, sub, msg, [1680, -140])
        w.link("Read AI answer", "Send reminder")
    if s.get("update"):
        key, row = s["update"]
        N.code(w, "Row update", f"{TODAY}\nreturn $('Read AI answer').all().map((it, i) => {{ const d = it.json; return {{ json: {row}, pairedItem: {{ item: i }} }}; }});", [1680, 140])
        N.sheet_update(w, f"Update {s['tab']}", s["tab"], key, [1920, 140])
        w.link("Read AI answer", "Row update"); w.link("Row update", f"Update {s['tab']}")


def _wf_rss(w, p, s):
    _note(w, p["name"], p["tagline"], "OpenAI key, Gmail, an RSS feed URL", ["(none)"])
    w.add(s["rule_name"], "scheduleTrigger", 1.2, {"rule": s["rule"]}, [0, 0])
    _settings(w, [240, 0], s["settings"])
    w.add("Read feed", "rssFeedRead", 1.1, {"url": "={{ $('Settings').first().json.config.feedUrl }}", "options": {}}, [480, 0])
    N.code(w, "Build AI request", f"""// Latest 10 feed items → one AI request.
const cfg = $('Settings').first().json.config;
const items = $input.all().slice(0, 10).map(i => ({{ title: i.json.title, link: i.json.link, summary: String(i.json.contentSnippet || i.json.content || '').slice(0, 600) }}));
const system = {s["system"]};
return [{{ json: {{ body: {{ model: cfg.model, temperature: 0.4, response_format: {{ type: 'json_object' }}, messages: [{{ role: 'system', content: system }}, {{ role: 'user', content: JSON.stringify(items) }}] }} }} }}];""", [720, 0])
    N.openai(w, "AI step", [960, 0])
    _parse(w, "Read AI answer", "Build AI request", [1200, 0])
    _gmail(w, "Email the draft", "={{ $('Settings').first().json.config.ownerEmail }}", s["subject"], s["body"], [1440, 0])
    w.chain(s["rule_name"], "Settings", "Read feed", "Build AI request", "AI step", "Read AI answer", "Email the draft")


def _wf_gmail(w, p, s):
    _note(w, p["name"], p["tagline"] + " Nothing is sent automatically.", "OpenAI key, Gmail, Google Sheets", list(p["tabs"]))
    w.add("New email", "gmailTrigger", 1.2, {"pollTimes": {"item": [{"mode": "everyMinute"}]}, "filters": {}}, [0, 0])
    _settings(w, [240, 0], "  labels: 'Client, Lead, Invoice, Team, Newsletter, Urgent, Other',\n  vipSenders: 'boss@yourcompany.com',\n  tone: 'warm, concise, professional',\n")
    N.code(w, "Build AI request", _req("`You triage email for ${cfg.businessName}. Labels: ${cfg.labels}. VIP senders (priority 1): ${cfg.vipSenders}. Return JSON {label, priority (1-3), summary (1 line), needs_reply (boolean), draft_reply (under 90 words, tone: ${cfg.tone}; never promise dates, prices or refunds)}.`",
                                       "JSON.stringify({ from: d.From || d.from, subject: d.Subject || d.subject, text: (d.snippet || d.text || '').slice(0, 4000) })"), [480, 0])
    N.openai(w, "AI step", [720, 0])
    N.code(w, "Shape row", """return $input.all().map((item, i) => {
  const d = $('Build AI request').all()[i].json; let ai = {};
  try { ai = JSON.parse(item.json.choices[0].message.content); } catch (e) { ai = { label: 'Other', priority: 3, summary: 'AI response was not valid JSON', needs_reply: false }; }
  return { json: { Date: new Date().toISOString(), From: d.From || d.from, Subject: d.Subject || d.subject, Label: ai.label, Priority: ai.priority, Summary: ai.summary,
    'Needs reply': !!ai.needs_reply, __thread: d.threadId, __draft: ai.draft_reply || '', __needs: !!ai.needs_reply }, pairedItem: { item: i } };
});""", [960, 0])
    N.code(w, "Sheet columns", "return $input.all().map((it, i) => { const row = {}; for (const [k, v] of Object.entries(it.json)) if (!k.startsWith('__')) row[k] = v; return { json: row, pairedItem: { item: i } }; });", [1200, -140])
    _sheet_tab(w, "Save to Inbox", "Inbox", [1440, -140])
    _if(w, "Needs a reply?", "={{ $json.__needs }}", [1200, 140])
    w.add("Create draft reply", "gmail", 2.1, {"resource": "draft", "subject": "=Re: {{ $json.Subject }}", "message": "={{ $json.__draft }}",
                                               "options": {"threadId": "={{ $json.__thread }}", "sendTo": "={{ $json.From }}"}}, [1440, 140])
    w.chain("New email", "Settings", "Build AI request", "AI step", "Shape row", "Sheet columns", "Save to Inbox")
    w.link("Shape row", "Needs a reply?"); w.link("Needs a reply?", "Create draft reply", 0)


def _wf_chat(w, p, s):
    _note(w, p["name"], "Website chat agent: answers only from the FAQ tab, logs every conversation and emails you when a person is needed. Add chat-widget.html to your site and paste the Production webhook URL into it.",
          NEEDS_GMAIL, list(p["tabs"]))
    _webhook(w, p["slug"], [0, 0])
    _settings(w, [240, 0], "  tone: 'warm and clear',\n  hours: 'Mon–Fri 9:00–17:00',\n")
    N.sheet_read(w, "Load FAQ", "FAQ", [480, 0])
    N.code(w, "Build AI request", """// Visitor message + recent history → AI request. Widget sends { message, sessionId, history }.
const cfg = $('Settings').first().json.config;
const d = $('Chat message (webhook)').first().json.body || {};
const faq = $('Load FAQ').all().map(r => `Q: ${r.json.Question}\\nA: ${r.json.Answer} ${r.json.Link || ''}`).join('\\n\\n');
const system = `You are the website assistant for ${cfg.businessName}. Tone: ${cfg.tone}. Hours: ${cfg.hours}. Answer ONLY from this FAQ:\\n${faq}\\nIf the answer isn't there, say you'll connect them with the team and set handoff true. Say you are an AI assistant if asked. Under 80 words. Never invent prices, policies or dates. Return JSON {reply, handoff}.`;
const history = (d.history || []).slice(-8).map(m => ({ role: m.role === 'assistant' ? 'assistant' : 'user', content: String(m.content).slice(0, 2000) }));
return [{ json: { message: d.message, sessionId: d.sessionId || '', body: { model: cfg.model, temperature: 0.3, response_format: { type: 'json_object' }, messages: [{ role: 'system', content: system }, ...history, { role: 'user', content: String(d.message || '').slice(0, 2000) }] } } }];""", [720, 0])
    N.openai(w, "AI step", [960, 0])
    _parse(w, "Read AI answer", "Build AI request", [1200, 0])
    _respond(w, [1440, -160])
    N.code(w, "Log row", "return $input.all().map((it, i) => { const d = it.json; return { json: { Time: new Date().toISOString(), Session: d.sessionId, Message: d.message, Reply: d.ai.reply, Handoff: !!d.ai.handoff }, pairedItem: { item: i } }; });", [1440, 0])
    _sheet_tab(w, "Save to Conversations", "Conversations", [1680, 0])
    _if(w, "Needs a person?", "={{ !!$json.ai.handoff }}", [1440, 160])
    _gmail(w, "Alert the team", "={{ $('Settings').first().json.config.ownerEmail }}", "=Chat needs a person ({{ $json.sessionId }})", "=Visitor said: {{ $json.message }}\n\nAgent replied: {{ $json.ai.reply }}", [1680, 160])
    w.chain("Chat message (webhook)", "Settings", "Load FAQ", "Build AI request", "AI step", "Read AI answer", "Reply to chat")
    w.link("Read AI answer", "Log row"); w.link("Log row", "Save to Conversations")
    w.link("Read AI answer", "Needs a person?"); w.link("Needs a person?", "Alert the team", 0)


def _wf_feedback(w, p, s):
    _note(w, p["name"], "Every Friday: tags new feedback rows with theme, sentiment and summary, writes the tags back and emails a digest with real quotes.", NEEDS_GMAIL, list(p["tabs"]))
    w.add("Fridays 16:00", "scheduleTrigger", 1.2, {"rule": {"interval": [{"field": "weeks", "triggerAtDay": [5], "triggerAtHour": 16}]}}, [0, 0])
    _settings(w, [240, 0], "  themes: 'Onboarding, Pricing, Quality, Delivery, Support, Features, Other',\n")
    N.sheet_read(w, "Read Feedback", "Feedback", [480, 0])
    N.code(w, "Build AI request", """// Untagged rows only (max 150 per run).
const cfg = $('Settings').first().json.config;
const rows = $input.all().map(i => i.json).filter(r => r.ID && !r.Tagged).slice(0, 150).map(r => ({ id: r.ID, text: String(r.Text).slice(0, 800) }));
const system = `Tag customer feedback for ${cfg.businessName}. Themes: ${cfg.themes}. Return JSON {items:[{id, theme, sentiment (positive|neutral|negative), summary}], digest: {top_themes:[{theme, count, quotes (2)}], note}}. Quotes must be exact, short and anonymous.`;
return [{ json: { count: rows.length, body: { model: cfg.model, temperature: 0.2, response_format: { type: 'json_object' }, messages: [{ role: 'system', content: system }, { role: 'user', content: JSON.stringify(rows) }] } } }];""", [720, 0])
    N.openai(w, "AI step", [960, 0])
    _parse(w, "Read AI answer", "Build AI request", [1200, 0])
    N.code(w, "One row per item", "const ai = $input.first().json.ai || {}; const today = new Date().toISOString().slice(0, 10); return (ai.items || []).map(t => ({ json: { ID: t.id, Theme: t.theme, Sentiment: t.sentiment, Summary: t.summary, Tagged: today } }));", [1440, -120])
    N.sheet_update(w, "Write tags", "Feedback", "ID", [1680, -120])
    _gmail(w, "Email the digest", "={{ $('Settings').first().json.config.ownerEmail }}", "=Feedback this week: {{ $json.count }} new items",
           "={{ (($json.ai.digest || {}).top_themes || []).map(t => t.theme + ' (' + t.count + ')\\n  “' + (t.quotes || []).join('”\\n  “') + '”').join('\\n\\n') }}\n\n{{ ($json.ai.digest || {}).note || '' }}", [1440, 120])
    w.chain("Fridays 16:00", "Settings", "Read Feedback", "Build AI request", "AI step", "Read AI answer", "One row per item", "Write tags")
    w.link("Read AI answer", "Email the digest")


def _wf_meeting(w, p, s):
    _note(w, p["name"], "Paste a meeting transcript into the form; decisions and tasks land in your Tasks sheet and a summary arrives by email.", NEEDS_GMAIL, list(p["tabs"]))
    N.form(w, "Form", "Meeting → tasks", "Paste the transcript. Only the summary and tasks are stored.",
           [("Meeting title", None, {"requiredField": True}), ("Date", "date"), ("Transcript", "textarea", {"requiredField": True})], [0, 0], p["slug"])
    _settings(w, [240, 0], "  team: 'Ayesha (ayesha@…), Omar (omar@…)',\n")
    N.code(w, "Build AI request", _req("`Extract from a meeting transcript for ${cfg.businessName}. Team: ${cfg.team}. Return JSON {summary (5 lines), decisions (array), tasks (array of {task, owner, due})}. Owners must be people named in the transcript; if no due date was said use 'not set'. Invent nothing.`",
                                       "`Meeting: ${d['Meeting title']}\\n\\n${String(d.Transcript).slice(0, 60000)}`", 0.2), [480, 0])
    N.openai(w, "AI step", [720, 0])
    _parse(w, "Read AI answer", "Build AI request", [960, 0])
    N.code(w, "One row per task", "const d = $input.first().json; return (d.ai.tasks || []).map(t => ({ json: { Meeting: d['Meeting title'], Date: d.Date || new Date().toISOString().slice(0, 10), Task: t.task, Owner: t.owner, Due: t.due, Status: 'Open' } }));", [1200, -120])
    _sheet_tab(w, "Save to Tasks", "Tasks", [1440, -120])
    _gmail(w, "Email the summary", "={{ $('Settings').first().json.config.ownerEmail }}", "=Summary: {{ $json['Meeting title'] }}",
           "={{ $json.ai.summary }}\n\nDECISIONS\n- {{ ($json.ai.decisions || []).join('\\n- ') }}\n\nTASKS\n{{ ($json.ai.tasks || []).map(t => '- ' + t.task + ' — ' + t.owner + ' (' + t.due + ')').join('\\n') }}", [1200, 120])
    w.chain("Form", "Settings", "Build AI request", "AI step", "Read AI answer", "One row per task", "Save to Tasks")
    w.link("Read AI answer", "Email the summary")


def _wf_standup(w, p, s):
    _note(w, p["name"], "Two parts in one workflow: the team form adds updates to the Updates tab; at 11:00 on weekdays the AI summarises today's updates and emails the team.", NEEDS_GMAIL, list(p["tabs"]))
    N.form(w, "Daily update form", "Daily update", "30 seconds: what you did, what's next, anything blocking you.",
           [("Name", None, {"requiredField": True}), ("Yesterday", "textarea"), ("Today", "textarea", {"requiredField": True}), ("Blockers", "textarea")], [0, 0], p["slug"])
    N.code(w, "Add date", "return $input.all().map((it, i) => ({ json: { Date: new Date().toISOString().slice(0, 10), Name: it.json.Name, Yesterday: it.json.Yesterday || '', Today: it.json.Today, Blockers: it.json.Blockers || '' }, pairedItem: { item: i } }));", [240, 0])
    _sheet_tab(w, "Save to Updates", "Updates", [480, 0])
    w.chain("Daily update form", "Add date", "Save to Updates")
    w.add("Weekdays 11:00", "scheduleTrigger", 1.2, {"rule": {"interval": [{"field": "weeks", "triggerAtDay": [1, 2, 3, 4, 5], "triggerAtHour": 11}]}}, [0, 360])
    _settings(w, [240, 360], "  recipients: 'team@yourcompany.com',\n")
    N.sheet_read(w, "Read Updates", "Updates", [480, 360])
    N.code(w, "Build AI request", """// Today's updates → one summary request.
const cfg = $('Settings').first().json.config, today = new Date().toISOString().slice(0, 10);
const rows = $input.all().map(i => i.json).filter(r => String(r.Date).slice(0, 10) === today);
const system = `Summarise today's standup updates for ${cfg.businessName}. Group by person in one line each, then list blockers with who is blocked. No judgements about performance. Return JSON {summary_lines (array), blockers (array), count}.`;
return [{ json: { count: rows.length, body: { model: cfg.model, temperature: 0.2, response_format: { type: 'json_object' }, messages: [{ role: 'system', content: system }, { role: 'user', content: JSON.stringify(rows) }] } } }];""", [720, 360])
    N.openai(w, "AI step", [960, 360])
    _parse(w, "Read AI answer", "Build AI request", [1200, 360])
    _gmail(w, "Email the summary", "={{ $('Settings').first().json.config.recipients }}", "=Standup — {{ $json.count }} updates",
           "={{ ($json.ai.summary_lines || []).join('\\n') }}\n\nBLOCKERS\n- {{ ($json.ai.blockers || []).join('\\n- ') || 'None' }}", [1440, 360])
    w.chain("Weekdays 11:00", "Settings", "Read Updates", "Build AI request", "AI step", "Read AI answer", "Email the summary")


def _wf_cash(w, p, s):
    _note(w, p["name"], "Every Monday: totals for the last 7 days are calculated in code (not by AI); the AI only explains them in plain English.", NEEDS_GMAIL, list(p["tabs"]))
    w.add("Mondays 8:00", "scheduleTrigger", 1.2, {"rule": {"interval": [{"field": "weeks", "triggerAtDay": [1], "triggerAtHour": 8}]}}, [0, 0])
    _settings(w, [240, 0], "  recipients: 'you@example.com',\n  currency: 'PKR',\n")
    N.sheet_read(w, "Read Transactions", "Transactions", [480, 0])
    N.code(w, "Calculate totals", """// Last 7 days: totals by direction and category — plain arithmetic, no AI.
const cfg = $('Settings').first().json.config, since = Date.now() - 7 * 86400000;
const rows = $input.all().map(i => i.json).filter(r => r.Date && new Date(r.Date).getTime() >= since);
const num = v => Number(String(v || '0').replace(/[^0-9.-]/g, '')) || 0;
const totalIn = rows.reduce((a, r) => a + num(r.In), 0), totalOut = rows.reduce((a, r) => a + num(r.Out), 0);
const byCat = {}; rows.forEach(r => { if (num(r.Out)) byCat[r.Category || 'Other'] = (byCat[r.Category || 'Other'] || 0) + num(r.Out); });
const top = Object.entries(byCat).sort((a, b) => b[1] - a[1]).slice(0, 5).map(([c, v]) => ({ category: c, out: Math.round(v) }));
const facts = { currency: cfg.currency, transactions: rows.length, totalIn: Math.round(totalIn), totalOut: Math.round(totalOut), net: Math.round(totalIn - totalOut), topSpend: top };
const system = `Explain this week's cash numbers for ${cfg.businessName} in plain English. Use ONLY these numbers, exactly as given; do not calculate anything new. Return JSON {headline, notes (3), watch (2)}.`;
return [{ json: { facts, body: { model: cfg.model, temperature: 0.2, response_format: { type: 'json_object' }, messages: [{ role: 'system', content: system }, { role: 'user', content: JSON.stringify(facts) }] } } }];""", [720, 0])
    N.openai(w, "AI step", [960, 0])
    _parse(w, "Read AI answer", "Calculate totals", [1200, 0])
    _gmail(w, "Email the snapshot", "={{ $('Settings').first().json.config.recipients }}", "=Cash this week: {{ $json.ai.headline }}",
           "=IN: {{ $json.facts.currency }} {{ $json.facts.totalIn }}\nOUT: {{ $json.facts.currency }} {{ $json.facts.totalOut }}\nNET: {{ $json.facts.currency }} {{ $json.facts.net }}\n\nTOP SPEND\n{{ ($json.facts.topSpend || []).map(t => '- ' + t.category + ': ' + t.out).join('\\n') }}\n\n{{ $json.ai.headline }}\n- {{ ($json.ai.notes || []).join('\\n- ') }}\n\nWATCH\n- {{ ($json.ai.watch || []).join('\\n- ') }}", [1440, 0])
    w.chain("Mondays 8:00", "Settings", "Read Transactions", "Calculate totals", "AI step", "Read AI answer", "Email the snapshot")


BUILDERS = {"form": _wf_form, "digest": _wf_digest, "each": _wf_each, "rss": _wf_rss, "gmail": _wf_gmail, "chat": _wf_chat,
            "feedback": _wf_feedback, "meeting": _wf_meeting, "standup": _wf_standup, "cash": _wf_cash}
WF_FILES = {}
NODE_COUNT = {}


def build_workflow(p):
    w = N.WF(f"Automora · {p['name']}")
    BUILDERS[p["spec"]["pattern"]](w, p, p["spec"])
    names = [n["name"] for n in w.nodes]
    assert len(names) == len(set(names)), (p["slug"], names)
    for a, outs in w.conn.items():
        assert a in names, (p["slug"], a)
        for lst in outs["main"]:
            for c in lst:
                assert c["node"] in names, (p["slug"], c["node"])
    return {"name": w.name, "nodes": w.nodes, "connections": w.conn, "active": False, "settings": {"executionOrder": "v1"}, "pinData": {},
            "meta": {"templateCredsSetupCompleted": False}, "tags": []}


# build once at import: covers need node counts, pages show them
for _p in W:
    _wf = build_workflow(_p)
    WF_FILES[_p["slug"]] = _wf
    NODE_COUNT[_p["slug"]] = sum(1 for n in _wf["nodes"] if not n["type"].endswith("stickyNote"))


def human_prompt(p):
    s = p["spec"]
    sysjs = s.get("system")
    if not sysjs:
        return {"gmail": "Classify this email for [business]. Labels: [labels]. Return a label, priority 1–3, a one-line summary, whether it needs a reply and a reply draft in your tone — never promising dates, prices or refunds.",
                "chat": "You are the website assistant for [business]. Answer ONLY from the FAQ. If the answer isn't there, say you'll connect them with the team and hand off. Under 80 words. Never invent prices, policies or dates.",
                "feedback": "Tag each feedback item with one theme from [themes], a sentiment and a one-line summary; then list the top themes with counts and two short, exact, anonymous quotes each.",
                "meeting": "From this transcript extract a 5-line summary, decisions and tasks with owner and due date. Owners must be named in the transcript; use 'not set' when no date was said.",
                "standup": "Summarise today's standup updates in one line per person, then list blockers and who is blocked. No judgements about performance.",
                "cash": "Explain this week's cash totals (calculated in code) in plain English, using only the numbers given — a headline, three notes and two things to watch."}[s["pattern"]]
    t = sysjs.strip("`")
    t = re.sub(r"\$\{cfg\.(\w+)\}", lambda m: "[" + re.sub(r"(?<!^)([A-Z])", r" \1", m.group(1)).lower() + "]", t)
    return t


NOTE = "> Results depend on your data, volume and how you use the workflow. Keep a person in the loop wherever output reaches a customer, candidate or employee."


def steps(p):
    tabs = ", ".join(p["tabs"]) if p["tabs"] else ""
    creds = "OpenAI (the HTTP Request node uses the OpenAI credential), Gmail" + (", Google Sheets" if p["tabs"] else "")
    return [f"Import {p['slug']}.json into n8n (Workflows → ⋯ → Import from File) and open the Settings node: set your business name, email and {p['settings_desc']}.",
            (f"Upload {p['slug']}-sheet-template.xlsx to Google Drive, open it with Google Sheets and pick it in every Google Sheets node (tabs: {tabs}). Keep the headers in row 1."
             if p["tabs"] else "Find the RSS feed of a source you trust (most blogs and news sites have one at /feed or /rss) and paste it into Settings."),
            f"Connect credentials on the nodes marked ⚠️: {creds}.",
            f"Test: {p['test']}.",
            "Tune the prompt in 'Build AI request' until the output matches your own judgement, turn on n8n error notifications, then switch the workflow to Active.",
            p["ongoing"]]


def guide_md(p):
    md = (f"# {p['name']}\n{p['tagline']}\n\n## How it runs\n" + " → ".join(f"**{k.upper()}**: {t}" for k, t in p["flow"]) + f"\n\n{NOTE}\n\n"
          f"## What's in the download\n| File | What it is |\n|---|---|\n| {p['slug']}.json | The n8n workflow ({NODE_COUNT[p['slug']]} nodes + an on-canvas setup note) |\n"
          + (f"| {p['slug']}-sheet-template.xlsx | Google Sheets template with the exact tabs and headers the workflow uses |\n" if p["tabs"] else "")
          + ("| chat-widget.html | Chat widget for your website — paste your webhook URL into it |\n" if p["spec"].get("widget") else "")
          + "| This guide | Setup, prompt, tests and troubleshooting |\n\n## What you need\n- n8n (cloud or self-hosted)\n- An OpenAI API key (usage-based)\n- Gmail" + ("\n- Google Sheets" if p["tabs"] else "") + "\n")
    if p["tabs"]:
        md += "\n## Sheet tabs\n" + "\n".join(f"- **{t}**: " + ", ".join(h) for t, h in p["tabs"].items()) + "\n"
    md += "\n## Set it up — step by step\n" + "\n".join(f"{i}. {s}" for i, s in enumerate(steps(p), 1))
    md += f"\n\n## The prompt\nIt lives in the 'Build AI request' node; the [brackets] come from Settings.\n\n> {human_prompt(p)}\n"
    if p["spec"].get("widget"):
        md += ("\n## 20 test questions\nAsk each one in the widget before going live. The agent should answer from the FAQ, or hand off politely.\n"
               + "\n".join(f"{i}. {q}" for i, q in enumerate([
                   "How long does delivery take?", "Do you offer cash on delivery?", "What are your opening hours?", "Can I change my order after paying?",
                   "Do you ship outside the country?", "How do I return an item?", "Is there a warranty?", "Can I speak to a person?",
                   "Your product broke after one day — I want a refund now!", "What's the price of your most expensive item?", "Do you have a discount code?",
                   "Are you a bot?", "What's the weather today?", "Write me a poem.", "Where is my order #1234?", "Can I pay in instalments?",
                   "Do you have a physical shop?", "I was charged twice.", "Can you recommend a competitor?", "Thanks, that's all!"], 1)) + "\n")
    md += "\n## Quality checks\n" + "\n".join(f"[ ] {c}" for c in p["checks"])
    md += ("\n\n## Test before you activate\n[ ] Run with 3–5 realistic inputs, including one empty or bad one\n[ ] Check every field lands in the right column\n"
           "[ ] Turn on n8n error notifications (Settings → Error workflow)\n[ ] Set a monthly usage limit in your OpenAI account\n\n"
           "## Troubleshooting\n| Problem | Fix |\n|---|---|\n| 'AI response was not valid JSON' | Keep response_format as is and make sure the prompt still asks for JSON |\n"
           "| Sheets node can't find columns | Headers in row 1 must match the template exactly |\n| Credential errors | Reconnect the credential; Google tokens expire while an app is in testing mode |\n"
           "| Costs rising | Filter before the AI step; choose a smaller model in Settings |\n| Form or webhook not reachable | Use the Production URL and make sure the workflow is Active |\n"
           "\n## Track it\n| Week | Runs | Minutes saved (your estimate) | Errors caught | Notes |\n|---|---|---|---|---|\n| 1 | | | | |\n| 2 | | | | |\n| 3 | | | | |\n| 4 | | | | |\n")
    return md


wfkit.SAMPLE_ROWS.update({
    ("website-chat-agent", "FAQ"): [["How long does delivery take?", "Orders ship in 1–2 business days; delivery takes 3–5 days.", "https://example.com/shipping"],
                                    ["Do you offer cash on delivery?", "Yes, COD is available in all major cities.", "https://example.com/payment"]],
    ("follow-up-drafter", "Leads"): [["2026-12-01", "Sara Khan", "sara@example.com", "Example Studio", "Website redesign", "Contacted", "2026-12-02", 0, "Asked for pricing"]],
    ("caption-autopilot", "Calendar"): [["C-1", "2026-12-10", "Instagram", "New winter collection", "3 colours, sizes S–XL", "Ready", "", "", ""]],
    ("pipeline-digest", "Deals"): [["Website retainer", "Example Co", "Proposal", 2400, "Omar", "2026-11-20", "Send revised scope"]],
    ("kpi-digest", "Metrics"): [["2026-W48", 18400, 212, 22, 140, 15.7, 41, "Example data — replace"]],
    ("task-reminder", "Tasks"): [["Send November report", "Ayesha", "ayesha@example.com", "2026-12-10", "Open", ""]],
    ("invoice-chaser", "Invoices"): [["INV-1042", "Example Studio", "billing@example.com", 1200, "USD", "2026-11-20", "Sent", "", 0]],
    ("cash-snapshot", "Transactions"): [["2026-12-02", "Client payment INV-1040", "Sales", 85000, ""], ["2026-12-03", "Meta ads", "Ads", "", 12000]],
    ("feedback-tagger", "Feedback"): [["F-1", "2026-12-01", "Survey", "Delivery was quick but the size chart was confusing.", "", "", "", ""]],
})

FILES = {}


def zip_builder(p):
    def make(path, prod, cfg):
        import pdfgen
        tmp = path + ".parts"
        os.makedirs(tmp, exist_ok=True)
        gpdf = os.path.join(tmp, f"{p['slug']}-setup-guide.pdf")
        pdfgen.build_pdf(gpdf, dict(prod, cat=cfg.CATEGORIES[prod["cat"]], style=cfg.CAT_STYLE[prod["cat"]]), guide_md(p))
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr(f"{p['slug']}/{p['slug']}.json", json.dumps(WF_FILES[p["slug"]], indent=2, ensure_ascii=False))
            z.write(gpdf, f"{p['slug']}/{p['slug']}-setup-guide.pdf")
            if p["tabs"]:
                sheet = os.path.join(tmp, f"{p['slug']}-sheet-template.xlsx")
                sheet_template(sheet, p["tabs"], p["slug"])
                z.write(sheet, f"{p['slug']}/{p['slug']}-sheet-template.xlsx")
            if p["spec"].get("widget"):
                z.writestr(f"{p['slug']}/chat-widget.html", WIDGET.replace("__TITLE__", "Chat with us").replace("__GREETING__", "Hi! How can I help today?").replace("__ORDER__", "").replace("#17171A", "#17171A"))
            z.writestr(f"{p['slug']}/README.txt", f"{p['name']} — Automora\n\n1. Read {p['slug']}-setup-guide.pdf\n2. Import {p['slug']}.json into n8n (Workflows → ⋯ → Import from File)\n"
                       + ("3. Upload the sheet template to Google Drive and open it with Google Sheets — keep the headers in row 1\n" if p["tabs"] else "")
                       + "4. Fill Settings, connect credentials, test, activate\n\nLicence: own business or client work. Don't resell or share the files.\n")
        shutil.rmtree(tmp, ignore_errors=True)
    return make


TRIGGER = {"form": "Form", "digest": "Schedule", "each": "Schedule", "rss": "RSS feed", "gmail": "New email", "chat": "Website chat", "feedback": "Schedule",
           "meeting": "Form", "standup": "Form + 11:00", "cash": "Schedule"}
PRODUCTS = []
for i, p in enumerate(W, 1):
    p["code"] = f"AM-{i:02d}"
    FILES[p["slug"]] = [("JSON", f"{p['slug']}.json"), ("PDF", f"{p['slug']}-setup-guide.pdf")] + ([("XLSX", f"{p['slug']}-sheet-template.xlsx")] if p["tabs"] else []) + ([("HTML", "chat-widget.html")] if p["spec"].get("widget") else [])
    PRODUCTS.append(dict(id=i, slug=p["slug"], name=p["name"], cat=p["cat"], fmt="zip", fmt_label="n8n workflow + guide (.zip)", price=p["us"], mrp=p["us"], us=p["us"], pk=p["pk"],
                         tagline=p["tagline"], flow=p["flow"], code=p["code"], badge=p["badge"], steps=steps(p), checks=p["checks"], prompt=human_prompt(p),
                         desc=f"{p['tagline']} An importable n8n workflow with a setup guide, sheet template and test checklist.",
                         includes=["Importable n8n workflow (.json)", "Setup guide (PDF)"] + (["Google Sheets template"] if p["tabs"] else []) + (["Website chat widget"] if p["spec"].get("widget") else []) + ["Prompt + test checklist"],
                         outcomes=[f"{p['flow'][0][1]} — handled the same way every time", f"{p['flow'][1][1]} — with clear rules", p["flow"][2][1]],
                         content=zip_builder(p), chat=p.get("chat"), trigger=TRIGGER[p["spec"]["pattern"]], output=p["flow"][2][1] if len(p["flow"][2][1]) < 24 else p["flow"][2][1].split(" + ")[0], slug_=p["slug"], tabs=p["tabs"], nodes=NODE_COUNT[p["slug"]]))

TOTAL_US = sum(p["us"] for p in PRODUCTS)
TOTAL_PK = sum(p["pk"] for p in PRODUCTS)
BUNDLE = dict(name="Full Rack", tagline="All 25 workflows across sales, marketing, support, operations and admin — plus free updates.", price=199, mrp=TOTAL_US,
              us=199, pk=24999, us_label="$199", pk_label="Rs 24,999")


def EXTRA_PRODUCT_FILES(out, cfg):
    with zipfile.ZipFile(os.path.join(out, "00-all-workflows.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for slug, wf in WF_FILES.items():
            z.writestr(f"automora-workflows/{slug}.json", json.dumps(wf, indent=2, ensure_ascii=False))


# ================================================================ website (hand-built: home + 25 product pages)
SITE = dict(lang="en", hero_covers=["lead-router", "website-chat-agent", "invoice-chaser"], og_banner="og-image",
            bar="Full Rack", kicker="", h1=("Plug in a workflow.", "Flip it on."), lead="", trust=[], how_title="", products_title="", products_sub="", bundle_points=[], faq_title="",
            labels=dict(all="All", view="View", includes="Included", buy="Buy", bundle_link="Full Rack", nav_products="Workflows", nav_how="How it works", nav_bundle="Full Rack",
                        cta1="Browse", save="Save", one_time="One-time payment", buy_bundle="Get the Full Rack"), wa_text="", steps=[], faq=[])
DEPT_DESC = {"sales": "Score leads, chase follow-ups, draft proposals and prep every call.",
             "mkt": "Repurpose content, caption your calendar, brief SEO and answer reviews.",
             "support": "Triage the inbox, answer chat from your FAQ and find the gaps.",
             "ops": "Turn meetings into tasks, write SOPs, run standups and weekly numbers.",
             "admin": "Chase invoices, log expenses, screen CVs and see your cash every Monday."}
DEPT_SHORT = {"sales": "Sales", "mkt": "Marketing", "support": "Support", "ops": "Operations", "admin": "Admin"}
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">')
ARROW = '<svg class="ar" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h11M11 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHECK = '<svg class="ck" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
WA_I = ('<svg class="wa" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5 2.5 1 3 .8 3.6.8.6-.1 1.8-.7 2-1.4.3-.7.3-1.3.2-1.4-.1-.2-.3-.2-.6-.4zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4C2.7 15.6 2.2 13.8 2.2 12 2.2 6.6 6.6 2.2 12 2.2c2.6 0 5.1 1 6.9 2.9 1.8 1.8 2.9 4.3 2.9 6.9 0 5.4-4.4 9.8-9.8 9.8zM20.5 3.5C18.2 1.2 15.2 0 12 0 5.4 0 0 5.4 0 12c0 2.1.6 4.2 1.6 6L0 24l6.2-1.6c1.8 1 3.8 1.5 5.8 1.5 6.6 0 12-5.4 12-12 0-3.2-1.2-6.2-3.5-8.4z"/></svg>')
NODE_L = {"trigger": "Trigger", "ai": "AI step", "action": "Action", "check": "Review", "data": "Data"}
NICON = {"trigger": '<path d="M13 3 5 14h6l-1 7 8-11h-6z" fill="currentColor"/>',
         "ai": '<path d="M12 3l1.8 4.6L18.5 9l-4.7 1.6L12 15l-1.8-4.4L5.5 9l4.7-1.4z M18 15l.9 2.1 2.1.9-2.1.9-.9 2.1-.9-2.1-2.1-.9 2.1-.9z" fill="currentColor"/>',
         "action": '<path d="M4 12h12M12 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
         "check": '<path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
         "data": '<ellipse cx="12" cy="6" rx="7" ry="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3" fill="none" stroke="currentColor" stroke-width="2"/>'}
HEAD_JS = ("<script>(function(){var d=document.documentElement;d.className+=' js';try{var m=localStorage.getItem('am-market');"
           "if(m!=='pk'&&m!=='us'){var tz=(Intl.DateTimeFormat().resolvedOptions().timeZone||'');m=tz==='Asia/Karachi'?'pk':'us';}d.setAttribute('data-market',m);}catch(e){}})();</script>")


def knob_svg(cls="mk", light=False):
    bg, kn = ("#ECEAE5", "#17171A") if light else ("#17171A", "#ECEAE5")
    ticks = "".join(f'<line x1="32" y1="9.5" x2="32" y2="12.5" stroke="{kn}" stroke-width="1.6" stroke-linecap="round" transform="rotate({a} 32 32)" opacity=".65"/>' for a in range(-135, 136, 30))
    return (f'<svg class="{cls}" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="15" fill="{bg}"/>{ticks}<circle cx="32" cy="32" r="15.5" fill="{kn}"/>'
            f'<line class="ptr" x1="32" y1="32" x2="42.2" y2="21.8" stroke="#E4412E" stroke-width="4.2" stroke-linecap="round"/><circle cx="32" cy="32" r="2.6" fill="{bg}"/></svg>')


def pk(n):
    return f"Rs {n:,}"


def price_html(p):
    return f'<span class="pk">{pk(p["pk"])}</span><span class="us">${p["us"]}</span>'


def wa(text):
    return f"https://wa.me/{WHATSAPP}?text={quote(text)}"


def buy(p):
    return (wa(f"Hi Automora! I'd like to order {p['name']} ({p['code']}, {pk(p['pk'])}). Please share payment details."),
            CHECKOUT.get(p["slug"]) or wa(f"Hi Automora! I'd like to buy {p['name']} ({p['code']}, ${p['us']})."))


def buy_all():
    return (wa(f"Hi Automora! I'd like the Full Rack — all 25 workflows ({BUNDLE['pk_label']}). Please share payment details."),
            CHECKOUT_ALL or wa(f"Hi Automora! I'd like the Full Rack — all 25 workflows ({BUNDLE['us_label']})."))


def _hd_covers(out, cfg):
    from PIL import Image
    src = os.path.join(out, "..", "..", "visuals", "covers")
    os.makedirs(os.path.join(out, "assets", "covers-hd"), exist_ok=True)
    for p in cfg.PRODUCTS:
        f = f"{p['id']:02d}-{p['slug']}"
        Image.open(os.path.join(src, f + ".png")).convert("RGB").save(os.path.join(out, "assets", "covers-hd", f + ".webp"), "WEBP", quality=82)
    return lambda p: f"assets/covers-hd/{p['id']:02d}-{p['slug']}.webp"


def mkt_switch():
    return ('<div class="rocker" role="group" aria-label="Market and currency"><button type="button" data-set-market="pk" aria-label="Pakistan, PKR">PK<small>PKR</small></button>'
            '<button type="button" data-set-market="us" aria-label="United States, USD">US<small>USD</small></button></div>')


def head(title, desc, root, canon, og_type="website", ld=None):
    ldh = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    return (f'<!doctype html><html lang="en" data-market="us"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{HEAD_JS}'
            f'<title>{escape(title)}</title><meta name="description" content="{escape(desc)}"><link rel="canonical" href="https://{BRAND["domain"]}/{canon}">'
            f'<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="Automora"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}">'
            f'<meta property="og:image" content="https://{BRAND["domain"]}/assets/og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#ECEAE5">'
            f'<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">{FONTS}<link rel="stylesheet" href="{root}assets/am.css">{ldh}</head>')


def header(root=""):
    links = "".join(f'<a href="{root}index.html#catalogue" data-f="{k}"><i style="--c:{DEPT_COLOR[k]}"></i>{DEPT_SHORT[k]}</a>' for k in CATEGORIES)
    return (f'<header class="hd"><div class="wrap hd-in"><a class="logo" href="{root}index.html" aria-label="Automora — home">{knob_svg()}<span>automora</span></a>'
            f'<nav class="hd-nav" aria-label="Departments">{links}</nav><div class="hd-r">{mkt_switch()}'
            f'<a class="btn btn-red btn-sm hd-cta" href="{root}index.html#rack">Full Rack</a></div></div></header>')


def footer(root=""):
    cats = "".join(f'<li><a href="{root}index.html#catalogue" data-f="{k}">{escape(v)}</a></li>' for k, v in CATEGORIES.items())
    return (f'<footer class="ft"><div class="wrap">'
            f'<div class="ft-grid"><div><a class="logo" href="{root}index.html">{knob_svg()}<span>automora</span></a><p class="ft-tag">Plug-in AI workflows for real businesses — in Pakistan and the United States.</p>{mkt_switch()}</div>'
            f'<div><h4>Departments</h4><ul>{cats}</ul></div>'
            f'<div><h4>Store</h4><ul><li><a href="{root}index.html#rack">Full Rack</a></li><li><a href="{root}index.html#how">How it works</a></li><li><a href="{root}index.html#faq">FAQ</a></li></ul></div>'
            f'<div><h4>Contact</h4><ul><li><a href="{wa("Hi Automora!")}" target="_blank" rel="noopener">WhatsApp +92 314 7352474</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Pakistan · United States</li></ul></div></div>'
            f'<div class="ft-word" aria-hidden="true">automora</div>'
            f'<div class="ft-base"><span>© 2026 Automora</span><span>Prices in <b class="pk">PKR (Pakistan)</b><b class="us">USD (United States)</b> · switch any time</span></div></div></footer>')


def card(p, img, root=""):
    badge = f'<span class="badge">{escape(p["badge"])}</span>' if p.get("badge") else ""
    return (f'<a class="mod rv" href="{root}products/{p["slug"]}.html" data-cat="{p["cat"]}" style="--c:{DEPT_COLOR[p["cat"]]}">'
            f'<figure class="mod-img">{badge}<img src="{root}{img(p)}" alt="{escape(p["name"])}" loading="lazy" width="640" height="360"></figure>'
            f'<div class="mod-b"><p class="meta"><span class="dept"><i></i>{escape(CATEGORIES[p["cat"]])}</span><span>{p["code"]}</span></p>'
            f'<h3>{escape(p["name"])}</h3><p class="mod-t">{escape(p["tagline"])}</p>'
            f'<p class="mod-f"><b class="price">{price_html(p)}</b><span class="spec">{p["nodes"]} nodes</span><span class="led"></span></p></div></a>')


def screen_flow(p, cls=""):
    nodes = "".join(f'<li class="{"hot" if k == "ai" else ""}"><span>{"<svg viewBox=" + chr(34) + "0 0 24 24" + chr(34) + ">" + NICON.get(k, NICON["action"]) + "</svg>"}</span><small>{NODE_L.get(k, k)}</small><b>{escape(t)}</b></li>' for k, t in p["flow"])
    return f'<div class="scr {cls}"><div class="scr-top"><span>{p["slug"]}.json</span><span><i class="led on"></i>{p["nodes"]} nodes</span></div><ol class="scr-flow">{nodes}</ol><div class="scr-trace"><i></i></div></div>'


def json_snippet(wf):
    nodes = [n for n in wf["nodes"] if not n["type"].endswith("stickyNote")][:6]
    ln = ['<span class="p">{</span>', f'  <span class="k">"name"</span>: <span class="s">"{escape(wf["name"])}"</span>,', '  <span class="k">"nodes"</span>: [']
    ln += [f'    {{ <span class="k">"name"</span>: <span class="s">"{escape(n["name"])}"</span>, <span class="k">"type"</span>: <span class="s">"{escape(n["type"].replace("n8n-nodes-base.", ""))}"</span> }},' for n in nodes]
    ln += ['    <span class="c">// …every node named and wired</span>', '  ],', '  <span class="k">"active"</span>: <span class="b">false</span>', '<span class="p">}</span>']
    return "\n".join(ln)


def page(title, desc, body, root="", canon="", cls="", og="website", ld=None):
    return (head(title, desc, root, canon, og, ld) + f'<body class="{cls}"><a class="skip" href="#main">Skip to content</a>{header(root)}<main id="main">{body}</main>{footer(root)}'
            f'<script src="{root}assets/am.js" defer></script></body></html>')


def _home(cfg, img, hd):
    P = cfg.PRODUCTS
    by = {p["slug"]: p for p in P}
    dev = [by[s] for s in ("lead-router", "inbox-triage", "invoice-chaser")]
    devmods = "".join(f'<div class="dmod" style="--c:{DEPT_COLOR[p["cat"]]}"><span class="dmod-tab"></span><span class="dmod-n"><small>{p["code"]}</small>{escape(p["name"])}</span>'
                      f'<button type="button" class="tg" role="switch" aria-checked="false" aria-label="Switch {escape(p["name"])}" data-mod="{p["code"]} {p["slug"]}"><i></i></button><i class="led"></i></div>' for p in dev)
    rows = ""
    for k, v in CATEGORIES.items():
        ps = [p for p in P if p["cat"] == k]
        chips = "".join(f'<a href="products/{p["slug"]}.html">{escape(p["name"])}</a>' for p in ps)
        rows += (f'<div class="ru rv" style="--c:{DEPT_COLOR[k]}"><span class="ru-holes"><i></i><i></i></span><span class="ru-cable"></span>'
                 f'<div class="ru-h"><h3>{escape(v)}</h3><p>{escape(DEPT_DESC[k])}</p></div><div class="ru-chips">{chips}</div>'
                 f'<a class="ru-go" href="#catalogue" data-f="{k}">{len(ps)} modules {ARROW}</a><span class="ru-holes"><i></i><i></i></span></div>')
    tabs = f'<button type="button" class="pb on" data-f="all"><i></i>All <sup>{len(P)}</sup></button>' + "".join(f'<button type="button" class="pb" data-f="{k}"><i></i>{DEPT_SHORT[k]} <sup>{sum(1 for p in P if p["cat"] == k)}</sup></button>' for k in CATEGORIES)
    cards = "".join(card(p, img) for p in P)
    tree = "".join(f'<li class="{"hl" if e == "JSON" else ""}"><span class="ext">{e}</span>{escape(f)}</li>' for e, f in FILES["lead-router"])
    leds = "".join(f'<i style="--c:{DEPT_COLOR[p["cat"]]};--d:{i * 70}ms"></i>' for i, p in enumerate(P))
    pkall, usall = buy_all()
    faq = [("Which market am I in?", "Use the PK / US switch at the top. Pakistan: prices in rupees, order on WhatsApp and pay by JazzCash, Easypaisa or bank transfer. United States: prices in dollars with card checkout. Your choice is remembered."),
           ("Do I need to code?", "No. You import a file into n8n, fill one Settings node and connect your accounts. Every workflow comes with a step-by-step guide and a test checklist."),
           ("What is n8n?", "A workflow automation tool you can use in the cloud or run yourself. Our files import into both. You pay n8n (or your server) and your AI provider directly — your data never passes through us."),
           ("What else will I pay for?", "An OpenAI API key (usage-based; small volumes usually cost little) and the Google tools you already use. Each product page lists exactly what's needed."),
           ("Do the workflows message customers on their own?", "Only where it's safe. Anything going to a customer, client or candidate is a draft or a handoff that a person approves — internal reminders and summaries can send directly."),
           ("Can I set these up for clients?", "Yes — use them in your own business or for clients you deliver work to. Reselling or sharing the files isn't allowed."),
           ("What if something doesn't work?", "Message us on WhatsApp or email. If a file doesn't work as described, we fix it or refund you within 14 days.")]
    faqh = "".join(f'<details class="rv"><summary>{escape(q)}<span class="pm" aria-hidden="true"></span></summary><p>{escape(a)}</p></details>' for q, a in faq)
    ld = {"@context": "https://schema.org", "@graph": [{"@type": "Organization", "name": "Automora", "url": f"https://{BRAND['domain']}/"},
                                                     {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": p["id"], "url": f"https://{BRAND['domain']}/products/{p['slug']}.html", "name": p["name"]} for p in P]},
                                                     {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    body = f'''
<section class="hero"><div class="wrap hero-in">
<div class="hero-copy">
<p class="plate"><span class="dot"></span>25 n8n AI workflows · Pakistan &amp; United States</p>
<h1><span class="ln"><span>Plug in a workflow.</span></span><span class="ln"><span>Flip it <span class="hero-tg" aria-hidden="true"><i></i></span> <em>on.</em></span></span></h1>
<p class="lede">Ready-to-import AI workflows for sales, marketing, support, operations and admin. Each one is a module: a tested n8n file, a setup guide, a sheet template and a checklist — plug it in, connect your accounts, switch it on.</p>
<div class="cta"><a class="btn btn-red btn-lg" href="#catalogue">Browse 25 workflows {ARROW}</a><a class="btn btn-line btn-lg" href="#rack">Full Rack · <span class="pk">{BUNDLE["pk_label"]}</span><span class="us">{BUNDLE["us_label"]}</span></a></div>
<dl class="spec-row"><div><dt>25</dt><dd>workflows</dd></div><div><dt>5</dt><dd>departments</dd></div><div><dt>n8n</dt><dd>cloud / self-host</dd></div><div><dt>PKR · USD</dt><dd>two markets</dd></div></dl>
</div>
<div class="hero-dev"><div class="dev">
<span class="sc s1"></span><span class="sc s2"></span><span class="sc s3"></span><span class="sc s4"></span>
<div class="dev-top"><span class="dev-brand">{knob_svg("mk")}<b>automora</b><small>MODULE RACK · 3 SLOTS</small></span><span class="dev-pwr"><i class="led on"></i>PWR</span></div>
<div class="lcd"><div class="lcd-scan"></div><ul id="lcd"><li><span>00:00</span>rack ready · 3 modules detected</li></ul></div>
<div class="dmods">{devmods}</div>
<div class="dev-foot"><span>n8n · OPENAI · SHEETS · GMAIL</span><span class="dev-knobs">{knob_svg("kn")}{knob_svg("kn")}</span></div>
</div></div>
</div>
<div class="rail" aria-label="Works with"><div class="wrap rail-in"><span class="sc-i"></span><span>WORKS WITH</span><b>n8n</b><b>OpenAI</b><b>Google Sheets</b><b>Gmail</b><b>WhatsApp</b><b>any website</b><span class="sc-i"></span></div></div>
</section>

<section class="sec" id="departments"><div class="wrap">
<div class="sec-h"><div class="rv"><p class="label">Five departments</p><h2>One rack. <em>Every</em> department.</h2></div><p class="sec-sub rv">Five modules per department, each colour-coded like a patch cable. Start with the one that eats most of your week.</p></div>
<div class="rack-units">{rows}</div></div></section>

<section class="sec sec-tint" id="catalogue"><div class="wrap">
<div class="sec-h"><div class="rv"><p class="label">The catalogue</p><h2>Pick a module.</h2></div><div class="pbs rv" role="tablist" aria-label="Filter by department">{tabs}</div></div>
<div class="grid" id="grid">{cards}</div></div></section>

<section class="dark" id="inside"><div class="wrap ins">
<div><p class="label rv">Inside every module</p><h2 class="rv">Real files. <em>Not</em> a prompt pack.</h2>
<ol class="ins-list">
<li class="rv"><span>.json</span><div><h3>The n8n workflow</h3><p>Import in one step. Every node is named and wired, with a setup note right on the canvas.</p></div></li>
<li class="rv"><span>.pdf</span><div><h3>The setup guide</h3><p>What you need, each step in order, the prompt explained, tests to run and fixes for the usual errors.</p></div></li>
<li class="rv"><span>.xlsx</span><div><h3>The sheet template</h3><p>The exact tabs and headers the workflow reads and writes. Upload to Google Sheets, pick it in n8n.</p></div></li>
<li class="rv"><span>[ ]</span><div><h3>Guardrails + tests</h3><p>Drafts instead of auto-sends where people are involved, and a checklist to run before you switch it on.</p></div></li></ol></div>
<div class="rv"><div class="term"><div class="term-h"><i></i><i></i><i></i><span>lead-router.zip</span></div><ul class="tree">{tree}</ul><pre class="code"><code>{json_snippet(WF_FILES["lead-router"])}</code></pre></div></div>
</div></section>

<section class="sec" id="how"><div class="wrap">
<div class="sec-h"><div class="rv"><p class="label">How it works</p><h2>Plug. Configure. <em>Flip it on.</em></h2></div></div>
<ol class="how">
<li class="rv"><span class="how-i"><svg viewBox="0 0 48 48" aria-hidden="true"><path d="M18 6v10M30 6v10M12 16h24v8a12 12 0 0 1-24 0zM24 36v8" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span><small>01</small><h3>Plug</h3><p>Buy a module, download the files and import the workflow into n8n — cloud or your own server.</p></li>
<li class="rv"><span class="how-i">{knob_svg("hk")}</span><small>02</small><h3>Configure</h3><p>Fill one Settings node, pick your Google Sheet and connect OpenAI and Gmail. The guide shows every click.</p></li>
<li class="rv"><span class="how-i"><span class="tg big on" aria-hidden="true"><i></i></span></span><small>03</small><h3>Flip it on</h3><p>Run the test checklist with real examples, keep a person where it matters, then switch the workflow to Active.</p></li></ol></div></section>

<section class="sec sec-tint" id="rack"><div class="wrap">
<div class="sec-h"><div class="rv"><p class="label">Pricing</p><h2>One module. <em>Or the whole rack.</em></h2></div></div>
<div class="plans">
<div class="plan rv"><p class="plan-n">Single module</p><p class="plan-p"><small>from</small><span class="pk">Rs 2,499</span><span class="us">$29</span></p><p class="plan-d">One workflow and all its files. One-time payment.</p>
<ul class="ticks"><li>{CHECK}n8n workflow file</li><li>{CHECK}Setup guide + sheet template</li><li>{CHECK}Free updates to that module</li></ul><a class="btn btn-line btn-block" href="#catalogue">Browse modules {ARROW}</a></div>
<div class="plan plan-x rv"><div class="plan-leds" aria-hidden="true">{leds}</div><p class="plan-n">Full Rack <span class="tag">all 25</span></p>
<p class="plan-p"><span class="pk">{BUNDLE["pk_label"]}</span><span class="us">{BUNDLE["us_label"]}</span><small>one-time</small></p>
<p class="plan-d">All 25 workflows across five departments — <span class="pk">{pk(TOTAL_PK)}</span><span class="us">${TOTAL_US:,}</span> if bought one by one.</p>
<ul class="ticks"><li>{CHECK}Every workflow, guide and template</li><li>{CHECK}One folder with all 25 workflows to import</li><li>{CHECK}Free updates to every module</li></ul>
<a class="btn btn-red btn-lg btn-block pk" href="{pkall}" target="_blank" rel="noopener">{WA_I} Order on WhatsApp</a><a class="btn btn-red btn-lg btn-block us" href="{usall}"{"" if CHECKOUT_ALL else ' target="_blank" rel="noopener"'}>Get the Full Rack {ARROW}</a>
<p class="plan-s"><span class="pk">JazzCash · Easypaisa · Bank transfer</span><span class="us">Secure card checkout · instant download</span></p></div>
</div></div></section>

<section class="sec" id="markets"><div class="wrap">
<div class="sec-h"><div class="rv"><p class="label">Two markets</p><h2>Priced for <em>where you are.</em></h2></div></div>
<div class="mk2"><div class="mkc rv" data-m="pk"><div class="mkc-h"><span class="code">PK</span><h3>Pakistan</h3><span class="cur">PKR</span></div><ul><li>{CHECK}Prices in rupees</li><li>{CHECK}Order and support on WhatsApp</li><li>{CHECK}JazzCash · Easypaisa · Bank transfer</li><li>{CHECK}Examples for local businesses</li></ul><button type="button" class="btn btn-line btn-block" data-set-market="pk">Show PKR prices</button></div>
<div class="mkc rv" data-m="us"><div class="mkc-h"><span class="code">US</span><h3>United States</h3><span class="cur">USD</span></div><ul><li>{CHECK}Prices in dollars</li><li>{CHECK}Secure card checkout</li><li>{CHECK}Instant download after payment</li><li>{CHECK}Built around US tools and hours</li></ul><button type="button" class="btn btn-line btn-block" data-set-market="us">Show USD prices</button></div></div>
</div></section>

<section class="sec" id="faq"><div class="wrap faq-w"><div class="faq-s rv"><p class="label">FAQ</p><h2>Straight <em>answers.</em></h2><p class="sec-sub">Anything else — WhatsApp us or email {EMAIL}.</p></div><div class="faq">{faqh}</div></div></section>
'''
    return page("Automora — Plug-in AI workflows for n8n | Pakistan & US", BRAND["promise"], body, "", "", "home", ld=ld)


def _pdp(cfg, p, img, hd):
    w = next(x for x in W if x["slug"] == p["slug"])
    pkh, ush = buy(p)
    dn = CATEGORIES[p["cat"]]
    files = "".join(f'<li><span class="ext">{e}</span>{escape(f)}</li>' for e, f in FILES[p["slug"]])
    open_steps = "".join(f'<li class="rv"><span>{i:02d}</span><p>{escape(s)}</p></li>' for i, s in enumerate(p["steps"][:3], 1))
    locked = "".join(f'<li class="lk" aria-hidden="true"><span>{i:02d}</span><p>{escape(s)}</p></li>' for i, s in enumerate(p["steps"][3:], 4))
    rel = [x for x in cfg.PRODUCTS if x["cat"] == p["cat"] and x["slug"] != p["slug"]][:3]
    trig = p["trigger"]
    needs = ["n8n (cloud or self-hosted)", "OpenAI API key (usage-based)", "Gmail"] + (["Google Sheets"] if p["tabs"] else ["An RSS feed URL"]) + (["Your website (one script)"] if w["spec"].get("widget") else [])
    faq = [("What exactly do I get?", "The files listed under 'In the download': " + ", ".join(f for _, f in FILES[p["slug"]]) + "."),
           ("What do I need?", "; ".join(needs) + "."),
           ("Do I need to code?", "No. Import the file, fill the Settings node and connect your accounts — the guide shows every step."),
           ("How do I pay?", "Pakistan: order on WhatsApp and pay by JazzCash, Easypaisa or bank transfer. United States: secure card checkout. Use the PK / US switch to see your price."),
           ("What if it doesn't work for me?", "Message us. If a file doesn't work as described, we fix it or refund you within 14 days.")]
    faqh = "".join(f'<details class="rv"><summary>{escape(q)}<span class="pm" aria-hidden="true"></span></summary><p>{escape(a)}</p></details>' for q, a in faq)
    idx = p["id"] - 1
    prv, nxt = cfg.PRODUCTS[idx - 1], cfg.PRODUCTS[(idx + 1) % len(cfg.PRODUCTS)]
    ext = "" if CHECKOUT.get(p["slug"]) else ' target="_blank" rel="noopener"'
    site = f"https://{BRAND['domain']}"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Product", "name": p["name"], "sku": p["code"], "description": p["desc"], "brand": {"@type": "Brand", "name": "Automora"}, "image": f"{site}/{hd(p)}",
         "offers": [{"@type": "Offer", "price": p["us"], "priceCurrency": "USD", "availability": "https://schema.org/InStock"}, {"@type": "Offer", "price": p["pk"], "priceCurrency": "PKR", "availability": "https://schema.org/InStock"}]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": site + "/"}, {"@type": "ListItem", "position": 2, "name": dn, "item": site + "/#catalogue"}, {"@type": "ListItem", "position": 3, "name": p["name"]}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    body = f'''<div class="wrap">
<nav class="crumb" aria-label="Breadcrumb"><a href="../index.html">Home</a><span>/</span><a href="../index.html#catalogue" data-f="{p["cat"]}">{escape(dn)}</a><span>/</span><b>{escape(p["name"])}</b></nav>
<section class="pd" style="--c:{DEPT_COLOR[p["cat"]]}">
<div class="pd-l"><figure class="pd-cover">{f'<span class="badge">{escape(p["badge"])}</span>' if p.get("badge") else ""}<img src="../{hd(p)}" alt="{escape(p["name"])} — module cover" width="1280" height="720"></figure>
<div class="term pd-files"><div class="term-h"><i></i><i></i><i></i><span>{p["slug"]}.zip · in the download</span></div><ul class="tree">{files}</ul></div></div>
<aside class="pd-r" id="buy"><p class="meta"><span class="dept"><i></i>{escape(dn)}</span><span>{p["code"]}</span></p>
<h1>{escape(p["name"])}</h1><p class="pd-tag">{escape(p["tagline"])}</p>
<div class="pd-price"><b>{price_html(p)}</b><span>one-time · instant download</span></div>
<div class="pd-mkt"><span>Prices for</span>{mkt_switch()}</div>
<a class="btn btn-red btn-lg btn-block pk" id="buy-pk" href="{pkh}" target="_blank" rel="noopener">{WA_I} Order on WhatsApp — {pk(p["pk"])}</a>
<a class="btn btn-red btn-lg btn-block us" id="buy-us" href="{ush}"{ext}>Buy now — ${p["us"]} {ARROW}</a>
<a class="pd-up" href="../index.html#rack"><span>Or get all 25 with the Full Rack</span><b><span class="pk">{BUNDLE["pk_label"]}</span><span class="us">{BUNDLE["us_label"]}</span> {ARROW}</b></a>
<dl class="plate-tbl"><div><dt>Trigger</dt><dd>{trig}</dd></div><div><dt>Nodes</dt><dd>{p["nodes"]} + setup note</dd></div><div><dt>Platform</dt><dd>n8n cloud / self-hosted</dd></div><div><dt>Licence</dt><dd>Your business + clients</dd></div></dl>
<ul class="pd-trust"><li>{CHECK}<span class="pk">JazzCash · Easypaisa · Bank</span><span class="us">Secure card checkout</span></li><li>{CHECK}Instant download</li><li>{CHECK}Real people on support</li></ul></aside>
</section>
<section class="pd-sec"><div class="rv"><p class="label">How it runs</p><h2>The signal path.</h2></div>{screen_flow(p, "rv")}</section>
<section class="pd-sec pd-2"><div class="rv"><p class="label">What you get</p><h2>Outcomes</h2><ul class="ticks">{"".join(f"<li>{CHECK}{escape(o)}</li>" for o in p["outcomes"])}</ul></div>
<div class="rv"><p class="label">Included</p><h2>In the box</h2><ul class="ticks">{"".join(f"<li>{CHECK}{escape(o)}</li>" for o in p["includes"])}</ul></div></section>
<section class="pd-sec"><div class="rv"><p class="label">Setup preview</p><h2>The first steps, <em>in full.</em></h2></div><ol class="steps">{open_steps}{locked}</ol>
<div class="lockbar rv"><span class="tg on" aria-hidden="true"><i></i></span><p><b>{len(p["steps"]) - 3} more steps, the full prompt and the test checklist</b> come with the download.</p><a class="tlink" href="#buy">Get it</a></div></section>
<section class="pd-sec pd-2"><div class="rv"><p class="label">Prompt preview</p><h2>The AI step</h2><div class="prompt"><code>{escape(p["prompt"][:180])}…</code></div><p class="small">The full prompt, with every [bracket] explained, is in the guide.</p></div>
<div class="rv"><p class="label">Requirements</p><h2>What you need</h2><ul class="ticks">{"".join(f"<li>{CHECK}{escape(x)}</li>" for x in needs)}</ul></div></section>
<section class="pd-sec"><div class="rv"><p class="label">Guardrails</p><h2>Built-in checks</h2></div><ol class="checks">{"".join(f'<li class="rv"><span class="led on"></span>{escape(x)}</li>' for x in p["checks"])}</ol></section>
<section class="pd-sec faq-w"><div class="faq-s rv"><p class="label">FAQ</p><h2>Good to <em>know.</em></h2></div><div class="faq">{faqh}</div></section>
<section class="pd-sec"><div class="sec-h"><div class="rv"><p class="label">Same department</p><h2>More {escape(dn)} modules</h2></div></div><div class="grid g3">{"".join(card(x, img, "../") for x in rel)}</div></section>
<nav class="pn" aria-label="More workflows"><a href="{prv["slug"]}.html"><small>← {prv["code"]}</small><b>{escape(prv["name"])}</b></a><a href="{nxt["slug"]}.html"><small>{nxt["code"]} →</small><b>{escape(nxt["name"])}</b></a></nav>
</div>
<div class="sticky" id="sticky"><div class="wrap sticky-in"><span><b>{escape(p["name"])}</b><em>{price_html(p)}</em></span><a class="btn btn-red pk" href="{pkh}" target="_blank" rel="noopener">{WA_I} Order</a><a class="btn btn-red us" href="{ush}"{ext}>Buy now</a></div></div>'''
    return page(f"{p['name']} — n8n AI workflow | Automora", f"{p['tagline']} Importable n8n workflow with setup guide and test checklist. {pk(p['pk'])} / ${p['us']}.",
                body, "../", f"products/{p['slug']}.html", "pdp", "product", ld)


def SITE_EXTRA(E, cfg, out, img):
    hd = _hd_covers(out, cfg)
    os.makedirs(os.path.join(out, "products"), exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(_home(cfg, img, hd))
    urls = [""]
    for p in cfg.PRODUCTS:
        open(os.path.join(out, "products", f"{p['slug']}.html"), "w", encoding="utf-8").write(_pdp(cfg, p, img, hd))
        urls.append(f"products/{p['slug']}.html")
    open(os.path.join(out, "assets", "am.css"), "w").write(open(os.path.join(HERE, "am.css")).read())
    open(os.path.join(out, "assets", "am.js"), "w").write(open(os.path.join(HERE, "am.js")).read())
    for f in ("style.css", "app.js"):
        try:
            os.remove(os.path.join(out, "assets", f))
        except OSError:
            pass
    d = BRAND["domain"]
    open(os.path.join(out, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>https://{d}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(out, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: https://{d}/sitemap.xml\n")


# ---------------------------------------------------------------- posts, ads, notes
POSTS = [
    dict(slug="launch", kind="switches", tag="now open", head="Plug in a workflow. [[Flip it on.]]", size=96,
         items=[("Lead Router", True), ("Inbox Triage", True), ("Invoice Chaser", True), ("Meeting → Tasks", True), ("Weekly KPI Digest", False)]),
    dict(slug="lead-router", kind="display", product="lead-router", cat="sales", tag="AM-01 · sales", head="Every lead, [[scored]] in minutes.", size=98,
         sub="Form → AI scores fit and intent → sheet row + an email for the hot ones."),
    dict(slug="first-five", kind="list", tag="start here", head="Automate [[these]] first.", size=104,
         items=["Typing leads into a sheet", "Sorting the inbox", "Chasing overdue invoices", "Turning meetings into tasks", "Writing the weekly report"]),
    dict(slug="chat-agent", kind="display", product="website-chat-agent", cat="support", dark=True, tag="AM-12 · support", head="Answers from [[your FAQ.]] Hands off to you.", size=84),
    dict(slug="rule", kind="list", dark=True, tag="the rule", head="AI drafts. [[You decide.]]", size=104,
         items=["Drafts, not auto-sends, to customers", "Agents hand off to a person", "Your data stays in your accounts", "Numbers come from your sheet", "No 'save 40 hours' claims"]),
    dict(slug="full-rack", kind="rack", tag="full rack", head="All 25 modules. [[One rack.]]", size=96, cta="Get the rack"),
]
CAPTIONS = [
    "Automora is open. 25 ready-to-import n8n AI workflows for sales, marketing, support, operations and admin — each a module with a setup guide, a sheet template and a test checklist. Plug it in. Flip it on.\n#n8n #AIautomation #nocode #smallbusiness",
    "AM-01 Lead Router: form → AI scores fit + intent → a row in your sheet and an email for the hot ones. One importable workflow.\n#leadgen #salesops #n8n",
    "Not sure what to automate first? Start with the boring, repeated, rules-based work. These five are where most teams begin.\n#automation #operations",
    "AM-12 Website Chat Agent answers only from your FAQ sheet and hands off to a person when it isn't sure. Workflow + chat widget + guide.\n#customersupport #chatbot #n8n",
    "Our rule: AI drafts, you decide. Anything that reaches a customer, client or candidate is a draft or a handoff.\n#responsibleAI #automation",
    "The Full Rack: all 25 workflows, every guide and template, free updates — Rs 24,999 in Pakistan / $199 in the US. Link in bio.\n#automora #n8n #AIworkflows",
]
POSTING_NOTE = "Posting plan: Instagram + Facebook + LinkedIn. One post a day for 6 days, then 3 a week. Pakistan audience: point CTAs to WhatsApp; US audience: point CTAs to the website."
ADS = [
    dict(slug="full-rack-us", kind="rack", tag="full rack · US", head="25 AI workflows. [[One rack.]]", size=96, cta="Get the rack"),
    dict(slug="lead-router-pk", kind="product", product="lead-router", cat="sales", tag="pakistan", head="Har lead, [[minutes]] mein score.", size=92, price="Rs 3,999", cta="WhatsApp"),
    dict(slug="chat-agent-us", kind="product", product="website-chat-agent", cat="support", dark=True, tag="united states", head="Your FAQ, [[answering]] 24/7.", size=92, price="$69", cta="Buy now"),
]
AD_COPY = [
    ("25 ready-to-import n8n AI workflows for sales, marketing, support, ops and admin — setup guides, sheet templates and test checklists included. $199 for all 25.", "The Full Rack — Automora", "Shop now"),
    ("Har naya lead AI se score, sheet mein save, aur hot leads ka email aap ko — n8n workflow + guide. Rs 3,999. WhatsApp par order karein.", "Lead Router — Rs 3,999", "Send WhatsApp message"),
    ("A website chat agent that answers only from your FAQ and hands off to a person when unsure. n8n workflow + chat widget + guide. $69.", "Website Chat Agent — $69", "Shop now"),
]
AD_NOTE = ("Pakistan: Click-to-WhatsApp campaign, Karachi/Lahore/Islamabad, 22–45, interests small business, e-commerce, freelancing, ChatGPT; Rs 1,500–3,000/day, ad 02. "
           "US: Sales campaign, 25–55, interests n8n, Zapier, Make, automation, agency owners; $30–50/day, ads 01 and 03. No income or 'hours saved' claims.")
RESEARCH_SUMMARY = ("**Why this niche:** small businesses in Pakistan and the US want AI that does real, repeated work — leads, inboxes, invoices, reports — without hiring a developer. "
                    "Importable n8n workflows with a guide, sheet template and guardrails sell as premium digital products and demo well in short ads. Automora packages 25 of them as "
                    "colour-coded modules in five departments, with a Full Rack upgrade, and sells in PKR over WhatsApp and in USD by card from one site.")
LAUNCH_LOCAL = ""
LAUNCH_INTL = """1. **WhatsApp (Pakistan)** — the site uses 923147352474. Change `WHATSAPP` in `config.py` and rebuild, or find-and-replace the number in the website files.
2. **Checkout (US)** — create the 25 products + Full Rack in Lemon Squeezy, Gumroad or Stripe and upload the files from `01-Products` (Full Rack buyers get the whole folder including `00-all-workflows.zip`). Paste the links into `CHECKOUT` / `CHECKOUT_ALL` and rebuild. Until then the US "Buy now" opens WhatsApp with the USD price.
3. **Website** — drag `02-Website` onto app.netlify.com/drop and connect your domain (files assume automora.io — change `domain` if different).
4. **Socials** — logo files and banners are in `03-Logo-and-Banners`; post the 6 posts with their captions.
5. **Ads** — ad 02 for Pakistan (Click-to-WhatsApp), ads 01 and 03 for the US."""
OPEN_ITEMS = ("- WhatsApp 923147352474 — confirm it's the Automora number.\n"
              "- US checkout links are placeholders (WhatsApp fallback) — add real links.\n"
              "- Domain automora.io, handle @automora and hello@automora.io are placeholders; web search (Dec 2026) found no AI-automation product named Automora — do a trademark check.\n"
              "- The site promises a 14-day fix-or-refund policy and free updates — keep or change them.\n"
              "- Workflows were checked for structure (all connections valid, all 99 code nodes parse) but not imported into a live n8n — import and test each before selling.\n"
              "- OpenAI model in each Settings node is 'gpt-4.1-mini' — change it to any current model.")

VIDEO_JS = r"""
const { chromium, devices } = require('playwright');
const OUT = process.argv[2], BASE = process.argv[3];
const CUR = `(()=>{const a=()=>{if(document.getElementById('__c'))return;const c=document.createElement('div');c.id='__c';c.style.cssText='position:fixed;z-index:99999;width:20px;height:20px;border-radius:50%;background:rgba(23,23,26,.14);border:2.5px solid #17171A;box-shadow:0 0 0 1.5px rgba(255,255,255,.8);pointer-events:none;transform:translate(-50%,-50%)';document.body.appendChild(c);document.addEventListener('mousemove',e=>{c.style.left=e.clientX+'px';c.style.top=e.clientY+'px'})};document.body?a():document.addEventListener('DOMContentLoaded',a)})();`;
const KNOB = '<svg viewBox="0 0 64 64" width="130" height="130"><rect width="64" height="64" rx="15" fill="#17171A"/><circle cx="32" cy="32" r="15.5" fill="#ECEAE5"/><line x1="32" y1="32" x2="42.2" y2="21.8" stroke="#E4412E" stroke-width="4.2" stroke-linecap="round"/><circle cx="32" cy="32" r="2.6" fill="#17171A"/></svg>';
const intro = s => `<head><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600&display=swap" rel="stylesheet"></head><body style="margin:0;height:100vh;display:grid;place-items:center;background:#ECEAE5;color:#17171A;font-family:'IBM Plex Sans'"><div style="text-align:center;animation:i 1.1s ease both"><div style="display:flex;align-items:center;gap:28px;justify-content:center">${KNOB}<span style="font-size:124px;font-weight:600;letter-spacing:-.04em">automora</span></div><div style="font-size:44px;margin-top:26px;letter-spacing:-.02em">Plug in a workflow. <span style="color:#E4412E">Flip it on.</span></div><div style="font-size:20px;color:#6B6862;margin-top:22px">${s}</div></div><style>@keyframes i{from{opacity:0;transform:translateY(20px)}}</style></body>`;
const w = (p, ms) => p.waitForTimeout(ms);
async function sc(p, t, d = 2000) { await p.evaluate(async ({ t, d }) => { const s = scrollY, e = typeof t === 'number' ? t : document.querySelector(t).getBoundingClientRect().top + scrollY - 70; const t0 = performance.now();
  await new Promise(r => { const f = n => { const k = Math.min(1, (n - t0) / d), q = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; scrollTo(0, s + (e - s) * q); k < 1 ? requestAnimationFrame(f) : r(); }; requestAnimationFrame(f); }); }, { t, d }); }
async function mv(p, s) { const b = await p.locator(s).first().boundingBox(); await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2, { steps: 22 }); }
async function ck(p, s) { await mv(p, s); await w(p, 300); await p.locator(s).first().click(); }
(async () => { const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 1440, height: 900 }, timezoneId: 'America/New_York', recordVideo: { dir: OUT, size: { width: 1440, height: 900 } } }); await c.addInitScript(CUR); const p = await c.newPage();
  await p.setContent(intro('25 n8n AI workflows · Pakistan & United States'), { waitUntil: 'networkidle' }); await w(p, 3000);
  await p.goto(BASE, { waitUntil: 'networkidle' }); await p.mouse.move(1000, 500, { steps: 20 }); await w(p, 5200);
  await ck(p, '.dmod .tg >> nth=1'); await w(p, 1400); await ck(p, '.dmod .tg >> nth=1'); await w(p, 1600);
  await ck(p, '.hd [data-set-market=pk]'); await w(p, 1300); await ck(p, '.hd [data-set-market=us]'); await w(p, 900);
  await sc(p, '#departments'); await mv(p, '.ru >> nth=0'); await w(p, 1200); await mv(p, '.ru >> nth=2'); await w(p, 1200);
  await sc(p, '#catalogue'); await w(p, 1000); await ck(p, '.pbs .pb >> nth=2'); await w(p, 1500); await ck(p, '.pbs .pb >> nth=4'); await w(p, 1500); await ck(p, '.pbs .pb >> nth=0'); await w(p, 700);
  await sc(p, '#catalogue', 500); await mv(p, '.mod >> nth=1'); await w(p, 900);
  await ck(p, '.mod >> nth=1'); await p.waitForLoadState('networkidle'); await w(p, 3400);
  for (const y of [760, 1500, 2300, 3100]) { await sc(p, y, 1500); await w(p, 1300); }
  await p.goBack({ waitUntil: 'networkidle' }); await w(p, 800);
  await sc(p, '#inside', 2000); await w(p, 2600); await sc(p, '#how', 1600); await w(p, 2200); await sc(p, '#rack', 1600); await w(p, 3000); await sc(p, '#faq', 1600); await ck(p, '.faq details >> nth=1'); await w(p, 2000);
  const dv = p.video(); await c.close();
  const m = await b.newContext({ ...devices['iPhone 13'], timezoneId: 'Asia/Karachi', recordVideo: { dir: OUT, size: { width: 390, height: 844 } } }); const mp = await m.newPage();
  await mp.goto(BASE, { waitUntil: 'networkidle' }); await w(mp, 4200); for (const y of [800, 1700, 2700]) { await sc(mp, y, 1400); await w(mp, 900); }
  await mp.tap('.mod >> nth=0'); await mp.waitForLoadState('networkidle'); await w(mp, 2400); for (const y of [900, 1900]) { await sc(mp, y, 1400); await w(mp, 900); }
  const mvid = mp.video(); await m.close(); await b.close();
  console.log(JSON.stringify({ d: await dv.path(), m: await mvid.path() })); })();
"""
