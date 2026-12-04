"""Setup 23 — Digital Vault, Karachi (Pakistan / local, English content). The client's own brand: name, logo
(Digital VAULT. · Unlock Your Potential), black/white scheme, handles @digitalvaultofficial1.
25 AI automation & AI workflow products. Concept: vault. Site: crossfade hero slider, calm text + scroll animations,
one SEO page per product."""
import json
import os
import shutil
import sys
from html import escape
from urllib.parse import quote
import filegen

HERE = os.path.dirname(os.path.abspath(__file__))
WHATSAPP = "923147352474"  # change here + rebuild if Digital Vault uses a different WhatsApp number

BRAND = dict(
    name="Digital Vault", wordmark="Digital VAULT.", domain="digitalvault.pk", market="local", concept="vault",
    extra_fonts=["Anton", "Inter Tight:wght@400;500;600;700", "Lexend:wght@400;500", "Space Mono:wght@400;700"],
    tagline="AI tools, templates & digital products",
    promise="25 AI automation and AI workflow products for Pakistani businesses, creators and freelancers — blueprints, prompts, Excel workbooks and templates. Order on WhatsApp, instant delivery.",
    name_story="The client's own brand — Digital Vault, Karachi: 'Unlock Your Potential'. A vault of ready-to-use AI systems.",
    primary="#111110", accent="#F2542D", highlight="#F2542D", green="#25D366", ink="#111110", paper="#F1EEE7", soft="#E7E2D6",
    muted="#6A655C", line="#D9D3C6",
    display_font="Inter", jpeg=True, whatsapp=WHATSAPP, handle="@digitalvaultofficial1",
    support="Questions? Message Digital Vault on WhatsApp — we reply within working hours.",
    license_note="Personal/business licence: use these files in your own business or for your clients. Reselling or sharing the files is not allowed.",
    contact_line="Karachi · WhatsApp orders · instant delivery",
    banner_line="Work smarter. [[Create faster.]]",
    banner_sub="25 AI automations, agents & workflows — instant delivery",
    banners={"facebook-cover": (1640, 624), "og-image": (1200, 630), "instagram-story": (1080, 1920)},
)

CATEGORIES = {"auto": "AI Automations", "agents": "AI Agents & Chatbots", "content": "AI Content Studio", "biz": "Business Systems"}
CAT_STYLE = {k: ("#111110", "#FFFFFF", c) for k, c in {"auto": "#F2542D", "agents": "#2F7D5B", "content": "#3557D4", "biz": "#9A7330"}.items()}

# ---------------------------------------------------------------- client brand: wordmark logo, not a letter mark
E = sys.modules.get("__main__")
if E is not None and hasattr(E, "mark_svg"):
    def _mark(b, size=None, fill=None):
        s = f' width="{size}" height="{size}"' if size else ""
        return (f'<svg viewBox="0 0 64 64"{s} xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect width="64" height="64" rx="14" fill="{fill or "#111110"}"/>'
                f'<text x="32" y="44" text-anchor="middle" font-family="Anton, Impact, \'Arial Narrow\', sans-serif" font-size="32" fill="#fff" letter-spacing=".5">DV.</text></svg>')

    def _brand_html(cfg, size, fs, color, bg=None):
        return f'<div class="brand" style="font-family:Anton,Impact,sans-serif;font-weight:400;letter-spacing:.01em;font-size:{fs}px;color:{color}">Digital VAULT.</div>'

    _bv = E.build_visuals

    def _build_visuals(cfg, out, tmp):
        _bv(cfg, out, tmp)
        shutil.copy(os.path.join(HERE, "assets", "logo-original.png"), os.path.join(out, "logo", "digital-vault-logo-original.png"))

    E.mark_svg, E.brand_html, E.build_visuals = _mark, _brand_html, _build_visuals

# ---------------------------------------------------------------- 25 products
# slug, name, cat, price, mrp, tagline, flow(3), tools, steps(5), prompt, checks(3), badge
W = [
    # ---- AI Automations
    ("automation-starter-kit", "AI Automation Starter Kit", "auto", 1999, 3999, "Your first 3 automations in Make, Zapier or n8n — explained from zero.",
     [("trigger", "New form / sheet row"), ("ai", "AI module summarises it"), ("action", "Message or row sent")],
     ["Google account (Sheets, Forms, Gmail)", "Make, Zapier or n8n (free plans are enough to start)", "Any AI assistant with an API or built-in AI module"],
     ["Pick one platform: Make (visual, generous free plan), Zapier (simplest) or n8n (self-host or cloud).",
      "Build automation 1: Google Form → new row in Sheets → email to you. No AI yet — learn triggers and actions.",
      "Build automation 2: add an AI step that summarises each form answer in two lines and writes it to the sheet.",
      "Build automation 3: when a row is marked 'Approved', send a templated email or WhatsApp draft.",
      "Name every scenario clearly, turn on error notifications and keep a log sheet of runs."],
     "You are helping me build my first automation. Platform: [Make/Zapier/n8n]. Trigger: [what starts it]. Goal: [what should happen]. List the exact modules in order, the fields to map in each, and one test I should run before turning it on.",
     ["Test with 3 fake entries before real data", "Error notifications turned on", "No customer data sent to tools you haven't reviewed"], "Start here"),
    ("lead-capture-autopilot", "Lead Capture → CRM Autopilot", "auto", 2999, 5999, "Every Facebook or website lead scored, saved and followed up in minutes.",
     [("trigger", "New lead form submitted"), ("ai", "AI scores need + budget"), ("action", "CRM row + WhatsApp alert")],
     ["Meta Lead Ads or a website form", "Google Sheets or a free CRM", "Make or Zapier", "AI module (OpenAI, Claude or Gemini)"],
     ["Create a Leads sheet: date, name, phone, city, source, need, budget, score, owner, status, next follow-up.",
      "Connect the lead form as the trigger; map name, phone and answers into the sheet.",
      "Add the AI step with the prompt below to return a 1–5 score and a one-line summary.",
      "Send yourself (or the sales person) an alert with the summary and a click-to-WhatsApp link.",
      "Every evening, filter status = New and call or message hot leads first."],
     "Score this lead from 1 (cold) to 5 (ready to buy) for a business that sells [your offer]. Return JSON: {\"score\":n,\"reason\":\"one line\",\"missing\":\"what to ask next\"}. Lead answers: [paste].",
     ["Lead data stays in your own sheet/CRM", "Score reviewed by a person before any call script", "No automatic messages without consent"], "Best seller"),
    ("email-inbox-ai-sorter", "Email Inbox AI Sorter", "auto", 1999, 3999, "Gmail sorted into labels with reply drafts waiting for your approval.",
     [("trigger", "New email arrives"), ("ai", "AI labels + drafts reply"), ("check", "You approve and send")],
     ["Gmail", "Make or Zapier", "AI module"],
     ["Create labels: Customer, Supplier, Invoice, Job application, Newsletter, Urgent.",
      "Trigger on new email in Inbox; skip newsletters with a filter on sender or 'unsubscribe'.",
      "AI step classifies into one label and writes a short reply draft in your tone.",
      "Apply the label and save the reply as a Gmail draft — never auto-send.",
      "Once a week, check 10 random emails for wrong labels and improve the prompt."],
     "Classify this email into exactly one of: Customer, Supplier, Invoice, Job application, Newsletter, Urgent. Then write a polite reply draft under 80 words in this tone: [tone]. Return JSON {\"label\":\"\",\"draft\":\"\"}. Email: [paste]",
     ["Drafts only — a person presses send", "Sensitive emails (bank, legal) excluded by filter", "Weekly accuracy check"], None),
    ("receipt-scanner-ledger", "Receipt Scanner → Expense Ledger", "auto", 2499, 4999, "Snap a bill, AI reads it, your expense sheet fills itself.",
     [("trigger", "Bill photo uploaded"), ("ai", "AI reads vendor, date, total"), ("action", "Ledger row + monthly summary")],
     ["Phone camera + Google Drive folder", "Make or Zapier", "AI module with vision", "The included Excel / Google Sheets ledger"],
     ["Create a Drive folder 'Receipts inbox' and share it with the team.",
      "Trigger on new file in the folder; send the image to an AI vision step with the prompt below.",
      "Write vendor, date, category, amount and payment method into the Ledger sheet.",
      "Move the file to 'Receipts processed/<month>' and link it in the row.",
      "Check the Summary sheet monthly; fix any row the AI marked as 'CHECK'."],
     "Read this receipt image. Return JSON {\"vendor\":\"\",\"date\":\"YYYY-MM-DD\",\"total\":number,\"currency\":\"PKR\",\"category\":one of [Stock, Delivery, Ads, Utilities, Tools, Food, Other],\"confidence\":\"high/low\"}. If any field is unreadable use null.",
     ["Low-confidence rows checked by hand", "Original receipt linked in every row", "Totals cross-checked monthly"], None),
    ("daily-sales-report-bot", "Daily Sales Report Bot", "auto", 1999, 3999, "A plain-English sales summary on your phone every evening.",
     [("trigger", "Every day at 9 pm"), ("ai", "AI summarises the sheet"), ("action", "Report sent to WhatsApp / email")],
     ["Google Sheets (orders or sales)", "Make or Zapier (scheduler)", "AI module", "Email or WhatsApp notification"],
     ["Keep one Sales sheet with date, item, qty, amount, city, channel.",
      "Schedule the automation daily; filter today's rows and calculate totals in the automation or with a summary tab.",
      "Send the totals and top rows to the AI step to write a 5-line summary.",
      "Deliver it to your email or a WhatsApp notification service.",
      "Compare with the sheet for the first week to make sure numbers match."],
     "Here are today's sales totals and rows: [paste]. Write a 5-line summary for the owner: total sales, orders, top 3 items, best city, and one thing to check tomorrow. Only use the numbers given.",
     ["Numbers come from the sheet, not the AI", "First week checked against the sheet", "No customer phone numbers in the report"], None),
    ("form-to-ai-report", "Google Form → AI Insight Report", "auto", 1499, 2999, "Turn survey or feedback answers into a clear report with themes.",
     [("trigger", "Form responses collected"), ("ai", "AI groups themes + quotes"), ("action", "Report doc ready to share")],
     ["Google Forms + Sheets", "AI assistant", "Google Docs"],
     ["Design the form with 1 rating question and 2 open questions (what worked, what to improve).",
      "Export or copy responses in batches of up to 100.",
      "Run the prompt to group answers into themes with counts and short anonymous quotes.",
      "Paste into the report template: summary, themes, actions, owner, deadline.",
      "Repeat monthly and compare themes over time."],
     "Group these survey answers into 5–7 themes. For each: theme name, number of answers, 2 short anonymous quotes, and one suggested action. Do not invent answers. Answers: [paste]",
     ["Quotes are real and anonymous", "Counts checked against the sheet", "Actions have an owner"], None),
    ("social-auto-publisher", "Social Media Auto-Publisher", "auto", 2499, 4999, "Plan once in a sheet — captions written, posts scheduled.",
     [("trigger", "Content row marked Ready"), ("ai", "AI writes captions + hashtags"), ("action", "Scheduled in Meta Business Suite")],
     ["Google Sheets content calendar", "Make or Zapier", "AI module", "Meta Business Suite / Buffer"],
     ["Create a Calendar sheet: date, platform, topic, image link, caption, hashtags, status.",
      "When status = Ready, the AI step writes a caption in English and Roman Urdu and 5 relevant hashtags.",
      "You review the caption in the sheet and change status to Approved.",
      "Approved rows are sent to your scheduler (or exported weekly to Meta Business Suite).",
      "Check post insights weekly and note what to repeat."],
     "Write an Instagram caption (max 90 words) about [topic] for [brand] in English, then a Roman Urdu version, plus 5 relevant hashtags. Friendly, clear call to action: [CTA]. No fake claims or fake urgency.",
     ["Every caption approved before posting", "Images you own or have rights to", "No misleading offers"], None),
    # ---- AI Agents & Chatbots
    ("whatsapp-ai-sales-assistant", "WhatsApp AI Sales Assistant", "agents", 3499, 6999, "Answers product questions 24/7 from your catalogue — hands hot chats to you.",
     [("trigger", "Customer message on WhatsApp"), ("ai", "AI answers from your catalogue"), ("check", "Hot chats handed to a person")],
     ["WhatsApp Business Platform via a Meta-approved provider", "Your catalogue + FAQ in a Google Doc", "An AI agent / chatbot builder that supports WhatsApp", "Google Sheets for leads"],
     ["Write a 1-page knowledge doc: products, prices, sizes, delivery, payment, exchange policy.",
      "Connect your number through a WhatsApp Business Platform provider (the normal WhatsApp Business app can't run bots).",
      "Load the knowledge doc and the system prompt below into the bot builder.",
      "Set handoff rules: order intent, complaints or 'talk to human' → notify you and pause the bot.",
      "Read 20 conversations every week and update the knowledge doc where the bot was unsure."],
     "You are the WhatsApp assistant for [brand]. Answer ONLY from the knowledge below. If the answer isn't there, say you'll connect them to the team. Reply in the customer's language (English or Roman Urdu), max 60 words. Never invent prices, stock or delivery dates. Knowledge: [paste]",
     ["Bot clearly says it's an assistant", "Handoff to a person works", "Prices and policies match the knowledge doc"], "Popular"),
    ("website-faq-chatbot", "Website FAQ Chatbot", "agents", 2499, 4999, "A chat widget on your site that answers from your own FAQ.",
     [("trigger", "Visitor asks a question"), ("ai", "AI answers from your FAQ"), ("action", "Unanswered → lead form")],
     ["Your website (WordPress, Shopify or any site)", "A no-code chatbot builder with a knowledge base", "Google Doc FAQ"],
     ["Collect your real FAQ: 20–40 questions with short answers.",
      "Create the bot in a no-code builder and upload the FAQ as its knowledge source.",
      "Paste the system prompt below; set the fallback to a 'leave your number' form.",
      "Embed the widget code on your site and test 15 real questions.",
      "Review unanswered questions monthly and add them to the FAQ."],
     "You are the website assistant for [business]. Answer only from the FAQ provided, in 2–4 short sentences. If unsure, ask for their name and WhatsApp number so the team can reply. Never give legal, medical or financial advice.",
     ["Answers only from your FAQ", "Fallback captures the lead", "Privacy note next to the form"], None),
    ("clinic-appointment-assistant", "Clinic Appointment Assistant", "agents", 2999, 5999, "Collects patient details and books slots — no medical advice, ever.",
     [("trigger", "Patient asks for appointment"), ("ai", "AI collects name, time, reason"), ("action", "Booking sheet + reminder")],
     ["WhatsApp Business or a chatbot builder", "Google Sheets or Calendar", "Reminder automation (Make/Zapier)"],
     ["List doctors, timings, fees and the clinic address in a knowledge doc.",
      "Bot asks: name, phone, preferred doctor, day/time, new or follow-up — nothing more.",
      "Write the booking to the sheet/calendar and confirm with the clinic's standard message.",
      "Send a reminder the evening before with the address and a reschedule option.",
      "Any symptom or medical question → 'Please speak to the doctor / call the clinic', and notify staff."],
     "You book appointments for [clinic]. Collect: name, phone, doctor, preferred day and time, new/follow-up. Do NOT give medical advice, diagnoses or medicine suggestions — for any health question, say the doctor will advise and offer to book. Keep replies under 50 words.",
     ["Zero medical advice in replies", "Patient data kept private", "Staff can override any booking"], None),
    ("property-lead-qualifier", "Property Lead Qualifier Agent", "agents", 2999, 5999, "Asks budget, area and timeline so agents only call serious buyers.",
     [("trigger", "Enquiry from portal or ad"), ("ai", "AI asks 4 qualifying questions"), ("action", "Shortlist sent to agent")],
     ["Lead source (Facebook ads, property portals, website)", "WhatsApp chatbot builder or form", "Google Sheets"],
     ["Decide your 4 questions: buy/rent, budget range, preferred areas, timeline.",
      "Set the bot or form to ask them one by one, politely, after the first reply.",
      "AI step tags the lead Hot / Warm / Later and suggests 3 matching listings from your sheet.",
      "Agent gets the summary and calls Hot leads the same day.",
      "Track which sources bring Hot leads and shift ad budget accordingly."],
     "From this conversation, extract: buy or rent, budget range (PKR), areas, timeline, and tag the lead Hot (within 1 month + budget fits), Warm, or Later. Suggest up to 3 listings from this list that fit: [listings]. Return a short summary for the agent.",
     ["Only real listings suggested", "No pressure or false scarcity", "Lead can opt out any time"], None),
    ("restaurant-order-bot", "Restaurant Order & Reservation Bot", "agents", 2499, 4999, "Takes menu orders and table bookings in chat, confirms in seconds.",
     [("trigger", "Customer messages the restaurant"), ("ai", "AI reads the order from the menu"), ("action", "Kitchen ticket + confirmation")],
     ["WhatsApp Business Platform provider or chatbot builder", "Menu in Google Sheets (item, price, available)", "Kitchen display / printer or a staff WhatsApp group"],
     ["Put the menu in a sheet with an 'available' column the staff can switch off.",
      "Bot shows categories, takes items + quantities, asks delivery or dine-in, and reads back the total.",
      "On confirmation, send a ticket to the kitchen group and the customer.",
      "Table bookings: ask date, time, people; write to a Reservations sheet.",
      "End-of-day: count orders by item to plan tomorrow's prep."],
     "You take orders for [restaurant] using ONLY this menu: [menu]. Confirm each item and quantity, show the total, ask for delivery address or dine-in time. If an item is unavailable, suggest a similar available item. Never change prices.",
     ["Total read back before confirming", "Unavailable items blocked", "Allergy questions go to staff"], None),
    ("support-knowledge-agent", "Customer Support Knowledge Agent", "agents", 2499, 4999, "Turns your docs into instant, consistent reply drafts for the team.",
     [("trigger", "New support ticket / DM"), ("ai", "AI finds the answer in your docs"), ("check", "Agent edits + sends")],
     ["Your policies, manuals and FAQs (Google Docs/PDF)", "An AI assistant with file/knowledge upload (Custom GPT, Claude Project, Gemini Gem)", "Helpdesk, Gmail or WhatsApp"],
     ["Collect the 5–10 documents your team uses to answer customers.",
      "Create a project / custom assistant and upload them as knowledge.",
      "Add the instructions below so every answer cites the document it used.",
      "Team pastes each ticket, gets a draft, edits and sends.",
      "Update the documents whenever a policy changes — the assistant follows automatically."],
     "Answer this customer message using only the uploaded documents. Start with the answer, keep it under 100 words, friendly tone, and end with the document name you used in brackets. If the documents don't cover it, say 'Escalate to supervisor'. Message: [paste]",
     ["Every draft read by a person", "Source document shown", "Escalation path for edge cases"], None),
    # ---- AI Content Studio
    ("faceless-youtube-pipeline", "Faceless YouTube Pipeline", "content", 2999, 5999, "Topic → script → voice → edit: a repeatable weekly video system.",
     [("trigger", "Weekly topic picked"), ("ai", "AI script + scene list"), ("action", "Voiceover + edit checklist")],
     ["AI assistant", "Text-to-speech or your own voice", "CapCut or any editor", "Stock footage with proper licences", "YouTube Studio"],
     ["Pick a niche and list 20 topics in a sheet (search YouTube to check people want them).",
      "Run the script prompt: hook, 5 sections, outro, 6–8 minutes.",
      "Record or generate the voiceover; split the script into scenes with B-roll notes.",
      "Edit with licensed footage, captions and a clear thumbnail.",
      "Publish on a fixed day and log views/retention to choose next topics."],
     "Write a [6–8] minute YouTube script about [topic] for [audience]. Structure: 10-second hook, 5 sections with one clear point each, short outro with a question for comments. Add a scene/B-roll note after each paragraph. Facts only — mark anything I should verify with [VERIFY].",
     ["Facts marked [VERIFY] are checked", "Footage and music are licensed", "AI voice disclosed where the platform requires it"], None),
    ("reels-script-to-video", "Reels Script-to-Video Workflow", "content", 1999, 3999, "30 short-video scripts and a batch-filming plan in one sitting.",
     [("trigger", "Monthly content day"), ("ai", "AI writes 30 hooks + scripts"), ("action", "Batch film + edit plan")],
     ["AI assistant", "Phone + CapCut", "Google Sheets content tracker"],
     ["List your 3 content pillars (teach, show, behind the scenes).",
      "Generate 30 scripts: hook, 3 beats, on-screen text, CTA.",
      "Group scripts by location/outfit so you can film 10 in one session.",
      "Edit with captions; keep each under 30 seconds.",
      "Track views and saves; repeat the top 5 formats next month."],
     "Create 10 short-video scripts for [business] about [pillar]. Each: hook (max 8 words), 3 beats, on-screen text, and a CTA. Mix English and Roman Urdu naturally. No exaggerated claims.",
     ["Hooks are honest (no clickbait lies)", "Captions on every video", "Music from the platform library"], None),
    ("bilingual-caption-engine", "English + Roman Urdu Caption Engine", "content", 1499, 2999, "On-brand captions in both languages, every time.",
     [("trigger", "Post idea or photo"), ("ai", "AI writes EN + Roman Urdu"), ("check", "You pick + post")],
     ["AI assistant", "Brand voice notes (included template)", "Google Sheets caption bank"],
     ["Fill the brand voice notes: 5 words that describe you, words you never use, emoji rules.",
      "Save the master prompt with your voice notes pasted in.",
      "For each post, give the product/idea and get 3 caption options in both languages.",
      "Pick one, adjust, and save winners in a caption bank sheet.",
      "Reuse top captions as templates for future posts."],
     "Using this brand voice: [voice notes], write 3 caption options for [post idea]. Each in English and Roman Urdu, max 70 words, with a clear CTA ([CTA]) and up to 5 hashtags. No fake discounts or urgency.",
     ["Voice matches your notes", "Offer details are correct", "Hashtags relevant, not spammy"], None),
    ("ai-product-photo-workflow", "AI Product Photo Workflow", "content", 2499, 4999, "Phone photos to clean catalogue and lifestyle shots — product kept true.",
     [("trigger", "Raw phone photo"), ("ai", "AI removes + builds background"), ("check", "Colour + shape match real item")],
     ["Phone with good daylight", "Background removal tool", "AI image tool with editing / generative fill", "Canva or similar"],
     ["Shoot on a plain wall in daylight: front, side, detail and in-hand.",
      "Remove backgrounds for clean white catalogue images.",
      "Use AI backgrounds for lifestyle scenes — keep the product pixels unchanged.",
      "Compare every edit side by side with the real product (colour, size, print).",
      "Export in marketplace sizes and name files by SKU."],
     "Suggest 5 lifestyle background scenes for [product] that suit [audience] in Pakistan. For each give a short image-generation prompt for the background only — the product itself must not be changed.",
     ["Product colour and shape unchanged", "No misleading size or quality", "Model/brand rights respected"], None),
    ("seo-blog-pipeline", "SEO Blog Pipeline", "content", 1999, 3999, "Keyword → brief → draft → human edit, ready to rank and convert.",
     [("trigger", "Keyword chosen"), ("ai", "AI brief + first draft"), ("check", "Human edit + facts")],
     ["Google Search (People also ask)", "AI assistant", "WordPress / Shopify blog"],
     ["Pick a keyword your customers search; note the top 5 results and their headings.",
      "Generate a brief: search intent, outline, FAQs, internal links.",
      "Generate the draft section by section; add your own examples and photos.",
      "Edit for accuracy, add a clear CTA to your product, write the meta title and description.",
      "Publish, submit to Search Console, and refresh posts every 6 months."],
     "Create an SEO brief for the keyword '[keyword]' for a [business] in Pakistan: search intent, H2/H3 outline, 5 FAQs, suggested internal links to [pages], meta title (≤60 chars) and meta description (≤155 chars).",
     ["Facts checked, no copied text", "Real examples added by you", "One clear CTA"], None),
    ("long-video-to-clips", "Long Video → Short Clips Flow", "content", 1999, 3999, "One podcast or webinar becomes 10 short clips with captions.",
     [("trigger", "Long video uploaded"), ("ai", "AI finds best moments"), ("action", "10 clips + captions")],
     ["Transcription tool", "AI assistant", "CapCut or an auto-clipping tool", "Scheduler"],
     ["Get a transcript with timestamps.",
      "Ask the AI for the 10 strongest 20–45 second moments with timestamps and a hook title each.",
      "Cut the clips, add captions and a title card.",
      "Write a caption per clip and schedule across Reels, Shorts and TikTok.",
      "Note which moments perform and plan future episodes around them."],
     "From this timestamped transcript, pick the 10 best standalone moments (20–45 seconds). For each give start–end time, a hook title (max 8 words) and a one-line caption. Don't take quotes out of context. Transcript: [paste]",
     ["Guests agree to clips being shared", "Quotes not taken out of context", "Captions accurate"], None),
    # ---- Business Systems
    ("business-prompt-vault", "The Business Prompt Vault", "biz", 1999, 3999, "60 tested prompts for sales, marketing, ops, HR and finance — editable.",
     [("trigger", "Any business task"), ("ai", "Pick a proven prompt"), ("action", "Fill brackets → result")],
     ["Any AI assistant (ChatGPT, Claude, Gemini)", "Word / Google Docs"],
     ["Open the vault and find your department section.",
      "Copy a prompt and replace every [bracket] with your details.",
      "Ask for 2–3 options and pick the best.",
      "Save your improved versions in the 'My prompts' page.",
      "Share the vault with your team so everyone gets consistent output."],
     "Act as a [role] for a [business type] in Pakistan. Task: [task]. Audience: [who]. Give me [format]. Ask me up to 3 questions first if anything important is missing.",
     ["Brackets filled with real details", "Facts and numbers verified", "No private customer data pasted in"], "Vault pick"),
    ("cv-screening-workflow", "AI Hiring & CV Screening Flow", "biz", 1999, 3999, "Job post, fair scoring rubric and interview questions in one flow.",
     [("trigger", "New role to fill"), ("ai", "AI job post + rubric"), ("check", "Human shortlists")],
     ["AI assistant", "Google Forms for applications", "Google Sheets for scoring"],
     ["Write the role's 5 must-have skills and 3 nice-to-haves.",
      "Generate the job post and a 1–5 scoring rubric for each skill.",
      "Collect applications with a form; score each CV against the rubric (AI can draft scores).",
      "A person reviews every score and shortlists — the AI never rejects anyone on its own.",
      "Use the generated structured interview questions for every candidate."],
     "Create a job post for [role] at [company], a scoring rubric (1–5) for these skills: [skills], and 8 structured interview questions. Use inclusive language; do not consider age, gender, religion or marital status.",
     ["No scoring on personal characteristics", "A person makes every decision", "Applicant data deleted after hiring"], None),
    ("quotation-proposal-generator", "Quotation & Proposal Generator", "biz", 1999, 3999, "Professional quotes and proposals from your notes in 15 minutes.",
     [("trigger", "Client enquiry / meeting notes"), ("ai", "AI drafts scope + pricing table"), ("check", "You set the price")],
     ["AI assistant", "The included Word proposal template", "PDF export"],
     ["Paste your call notes and the client's requirements.",
      "Generate scope, deliverables, timeline and assumptions.",
      "You decide the price — the template has a pricing table and payment terms.",
      "Fill the template, add your logo and export as PDF.",
      "Follow up once after 3 days with a short, helpful message."],
     "From these notes: [notes], draft a proposal for [client]: understanding of the need, scope (in/out), deliverables, timeline in weeks, assumptions, and 3 package options (basic/standard/premium) WITHOUT prices — I will add prices.",
     ["Prices set by you, not the AI", "Scope in/out is explicit", "Payment terms clear"], None),
    ("ai-tool-stack-planner", "AI Tool Stack Planner", "biz", 1499, 2999, "See every AI tool you pay for, what it costs in rupees and what to cancel.",
     [("trigger", "Monthly review"), ("ai", "Usage vs cost scored"), ("action", "Keep / cancel list")],
     ["The included Excel / Google Sheets workbook", "Your bank / card statements"],
     ["List every tool and subscription with its monthly cost (USD or PKR).",
      "Set the USD→PKR rate in Settings; the workbook converts everything.",
      "Rate usage (times per week) and value (1–5) for each tool.",
      "The Verdict column suggests KEEP, REVIEW or CANCEL.",
      "Review monthly and cancel unused trials before renewal dates."],
     "I use these tools: [list with what I use them for]. Suggest overlaps where one tool could replace another, and free alternatives worth testing. Don't recommend anything you're unsure exists.",
     ["Exchange rate updated monthly", "Renewal dates in calendar", "Team asked before cancelling shared tools"], None),
    ("automation-roi-calculator", "Automation ROI Calculator", "biz", 1499, 2999, "Find which tasks are worth automating first — in hours and rupees.",
     [("trigger", "List repeated tasks"), ("ai", "Score time × frequency"), ("action", "Top 5 to automate")],
     ["The included Excel / Google Sheets workbook"],
     ["List every repeated task: minutes each, times per week, who does it.",
      "Set the hourly cost of that person's time in Settings.",
      "The workbook calculates hours and rupees per month and a priority.",
      "Match the HIGH tasks to products in this vault.",
      "After automating, enter the new minutes and track real savings."],
     "Here are my repeated tasks with minutes and frequency: [paste]. Suggest which could be automated, partly automated, or should stay manual, and why. Be realistic about setup effort.",
     ["Estimates are yours — measure real time", "Setup cost counted", "Re-check after 1 month"], None),
    ("ai-freelancer-service-kit", "AI Automation Freelancer Kit", "biz", 2999, 5999, "Package, price and deliver AI automation services for local businesses.",
     [("trigger", "Pick a niche"), ("ai", "AI pitch + demo plan"), ("action", "Proposal + delivery SOP")],
     ["Everything in the Starter Kit", "Portfolio (Notion/Google Doc)", "The Quotation template and ROI calculator from this vault"],
     ["Pick one niche (clinics, restaurants, real estate, e-commerce) and one problem you can solve.",
      "Build a demo of that workflow with fake data.",
      "Use the pitch prompt to write outreach that offers a free 15-minute walkthrough.",
      "Price by package (setup + monthly support); use the ROI calculator in your proposal.",
      "Deliver with a handover SOP, a training video and 30 days of support."],
     "Write a short WhatsApp/email pitch to a [niche] owner offering to set up [workflow]. One line on the problem, one on the result, a link to a demo, and one question. No income guarantees or exaggerated savings.",
     ["Demos use fake data", "No guaranteed-results claims", "Client owns their accounts and data"], None),
]

STEP_NOTE = "> Results depend on your business, data and how consistently you use the workflow. A person should always check AI output before it reaches a customer."


def blueprint(w):
    slug, name, cat, price, mrp, tag, flow, tools, steps, prompt, checks = w[:11]
    nodes = " → ".join(f"**{k.upper()}**: {t}" for k, t in flow)
    return (f"# {name}\n{tag}\n\n## The workflow\n{nodes}\n\n{STEP_NOTE}\n\n## Tools you need\n" + "\n".join(f"- {t}" for t in tools)
            + "\n\n## Build it — step by step\n" + "\n".join(f"{i}. {s}" for i, s in enumerate(steps, 1))
            + f"\n\n## The prompt\nCopy, replace the [brackets], paste into your AI assistant or AI module.\n\n> {prompt}\n\n## Quality checks\n" + "\n".join(f"- [ ] {c}" for c in checks)
            + "\n\n## Make it automatic\nRun it by hand for a week first. Then connect the same steps in Make, Zapier or n8n: the **trigger** becomes a form, sheet row, email or message; "
              "the **AI step** becomes an AI module with the prompt above (ask for JSON output so fields map cleanly); the **action** writes to your sheet/CRM or sends a draft for approval. Keep the human check.\n\n"
              "## Troubleshooting\n| Problem | Fix |\n|---|---|\n| AI output in the wrong format | Ask for JSON and give an example |\n| Wrong or invented details | Add 'use only the information given' and include the source data |\n"
              "| Automation stops | Turn on error emails; check expired connections monthly |\n| Costs rising | Limit runs with filters; use a smaller AI model for simple steps |\n\n"
              "## Track it\n| Week | Times run | Minutes saved (your estimate) | Errors caught | Notes |\n|---|---|---|---|---|\n| 1 | | | | |\n| 2 | | | | |\n| 3 | | | | |\n| 4 | | | | |\n")


def x_ledger(path, p, cfg):
    cats = ["Stock", "Delivery", "Ads", "Utilities", "Tools", "Food", "Other"]
    filegen.xlsx(path, cfg.BRAND, "Expense Ledger", [
        dict(name="Ledger", intro="One row per receipt (the automation fills this). Example rows are fictional — delete them.",
             headers=["Date", "Vendor", "Category", "Amount (Rs)", "Method", "Confidence", "Receipt link", "Check"],
             rows=[["2026-12-01", "Example Traders", "Stock", 18500, "Bank", "high", "", None], ["2026-12-02", "Example Courier", "Delivery", 2400, "Cash", "low", "", None],
                   ["2026-12-03", "Example Ads", "Ads", 6000, "Card", "high", "", None]],
             fill_rows=297, widths=[12, 22, 12, 13, 10, 11, 26, 9], date_cols=["A"], dropdowns={"C": cats, "E": ["Cash", "Bank", "Card", "JazzCash", "Easypaisa"], "F": ["high", "low"]},
             money_cols=["D"], money_fmt='"Rs "#,##0', formulas={"H": '=IF(A{r}="","",IF(F{r}="low","CHECK","OK"))'}, highlight_rules={"H": ("equal", '"CHECK"', "F8D7DA")}),
        dict(name="Summary", intro="Totals by category (all rows).", headers=["Category", "Total (Rs)", "Share"],
             rows=[[c, f'=SUMIF(Ledger!C:C,"{c}",Ledger!D:D)', None] for c in cats], widths=[16, 14, 10],
             formulas={"C": '=IFERROR(B{r}/SUM($B$5:$B$11),0)'}, pct_cols=["C"], money_cols=["B"], money_fmt='"Rs "#,##0', totals={"B": "sum"}),
    ])


def x_stack(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "AI Tool Stack Planner", [
        dict(name="Tools", intro="One row per tool. Cost in USD or PKR — set the rate in Settings. Example rows are fictional.",
             headers=["Tool", "Used for", "Currency", "Monthly cost", "Cost in Rs", "Uses / week", "Value (1-5)", "Renewal date", "Verdict"],
             rows=[["Example AI assistant", "Writing, research", "USD", 20, None, 25, 5, "2027-01-05", None],
                   ["Example design tool", "Social posts", "USD", 13, None, 6, 4, "2027-01-12", None],
                   ["Example trial", "Video", "USD", 15, None, 0, 2, "2026-12-20", None]],
             fill_rows=27, widths=[24, 22, 10, 12, 13, 11, 11, 13, 10], date_cols=["H"], dropdowns={"C": ["USD", "PKR"]},
             formulas={"E": '=IF(A{r}="","",IF(C{r}="USD",D{r}*Settings!$B$5,D{r}))', "I": '=IF(A{r}="","",IF(AND(F{r}>=3,G{r}>=4),"KEEP",IF(F{r}=0,"CANCEL","REVIEW")))'},
             money_cols=["E"], money_fmt='"Rs "#,##0', totals={"E": "sum"}, highlight_rules={"I": ("equal", '"CANCEL"', "F8D7DA")}),
        dict(name="Settings", intro="Update the exchange rate monthly.", headers=["Setting", "Value"], rows=[["USD → PKR rate", 280]], widths=[20, 10]),
    ])


def x_roi(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Automation ROI Calculator", [
        dict(name="Tasks", intro="List repeated tasks. Hours/month and Rs/month calculate from Settings. Automate HIGH first. Example rows are fictional.",
             headers=["Task", "Minutes each", "Times per week", "Hours / month", "Rs / month", "Setup hours", "Payback (months)", "Priority"],
             rows=[["Example: Typing leads into a sheet", 3, 80, None, None, 4, None, None], ["Example: Sorting emails", 20, 10, None, None, 3, None, None],
                   ["Example: Monthly report", 120, 1, None, None, 6, None, None]],
             fill_rows=37, widths=[34, 11, 12, 12, 13, 11, 14, 10],
             formulas={"D": '=IF(A{r}="","",ROUND(B{r}*C{r}*4.33/60,1))', "E": '=IF(A{r}="","",D{r}*Settings!$B$5)',
                       "G": '=IF(A{r}="","",IFERROR(ROUND(F{r}*Settings!$B$5/E{r},1),""))', "H": '=IF(A{r}="","",IF(D{r}>=10,"HIGH",IF(D{r}>=4,"MEDIUM","LOW")))'},
             money_cols=["E"], money_fmt='"Rs "#,##0', totals={"D": "sum", "E": "sum"}, highlight_rules={"H": ("equal", '"HIGH"', "E3F6EA")}),
        dict(name="Settings", intro="Hourly cost of the person doing these tasks.", headers=["Setting", "Value"], rows=[["Hourly cost (Rs)", 600]], widths=[20, 10]),
    ])


PROMPT_VAULT = """
# The Business Prompt Vault
60 prompts. Replace every [bracket]. Ask for 2–3 options, then pick and edit. Never paste private customer data.

## Sales (12)
1. Write a WhatsApp reply to a customer asking the price of [product]. Include price [price], delivery time [days] and one question to move to order. Max 50 words, English + Roman Urdu.
2. Turn these product facts into 5 benefit bullet points for [audience]: [facts]. No claims beyond the facts.
3. Write 3 follow-up messages for a lead who asked about [service] and went quiet — day 1, day 3, day 7. Helpful, no pressure.
4. Create an objection-handling table for [product]: 8 common objections, an honest reply to each.
5. Draft a short script for a 2-minute sales call for [service]: opener, 3 questions, offer, close.
6. Write a bundle offer for [products] at [price] — headline, 3 bullets, CTA. No fake scarcity.
7. Summarise this sales chat and list the next action: [paste].
8. Write a polite payment reminder for invoice [no.] due [date], amount [Rs].
9. Suggest 5 upsell items for a customer buying [product] from this catalogue: [list].
10. Write a thank-you message after purchase with care instructions for [product].
11. Create a 7-day launch plan for [new product] on Instagram and WhatsApp.
12. Rewrite this offer so a 12-year-old understands it: [offer].

## Marketing (12)
13. Give me 30 post ideas for [business] across education, behind-the-scenes and offers.
14. Write 10 scroll-stopping hooks (max 8 words) about [topic].
15. Write a Meta ad: primary text (≤125 chars), headline (≤40), description, for [offer] targeting [audience].
16. Turn this blog post into 5 Instagram carousel slides: [paste].
17. Write an email newsletter for [month] with 1 tip, 1 product, 1 story. Under 200 words.
18. Create a brand voice guide for [business]: 5 traits, do/don't words, 3 example sentences.
19. Write 5 Google Business Profile posts for [business] in [area].
20. Suggest 10 Urdu/English hashtags for [niche] — mix large and small.
21. Draft a collaboration DM to [type of creator] for [brand]. Honest, short, clear offer.
22. Create a content calendar table for [month]: date, platform, topic, format, CTA.
23. Write an SEO meta title and description for the page about [topic].
24. Give me 5 ideas for a low-budget Ramadan/Eid campaign for [business].

## Operations (12)
25. Turn these messy notes into an SOP with numbered steps, checks and owner: [notes].
26. Create a daily opening/closing checklist for [type of shop].
27. Summarise this meeting transcript into decisions, tasks (owner + date) and open questions: [paste].
28. Draft a supplier message asking for a quote on [items], quantity [qty], delivery by [date].
29. Create an inventory reorder rule for [item] with daily sales [n] and lead time [days].
30. Write a polite delay notice to customers for orders placed [dates].
31. Build a weekly team update template: wins, numbers, blockers, next week.
32. Suggest how to organise Google Drive folders for [business].
33. Write a returns/exchange policy for [business] — clear, fair, under 150 words.
34. Turn this complaint into a calm reply and an internal fix: [complaint].
35. List the 10 most repeated tasks in a [business type] and which could be automated.
36. Create a simple KPI list (5 numbers) for [business] and how to track each in Sheets.

## HR & Team (12)
37. Write a job post for [role] with 5 responsibilities and must-have skills: [skills].
38. Create 8 structured interview questions for [role] with what a good answer looks like.
39. Draft an offer letter outline for [role] (salary [Rs], start [date]).
40. Write a 1-week onboarding plan for a new [role].
41. Create a fair performance review form with 5 criteria for [role].
42. Draft a WhatsApp message announcing [policy change] to the team.
43. Suggest 5 low-cost ways to recognise good work in a small team.
44. Write a leave policy summary for a team of [n] people.
45. Turn this feedback into kind, specific coaching points: [feedback].
46. Create a training quiz (10 questions) on [SOP].
47. Write a polite message declining a candidate after interview.
48. Create a team meeting agenda for [topic], 30 minutes.

## Finance (12)
49. Explain this profit and loss summary in simple words and list 3 risks: [numbers].
50. Create a monthly budget table for [business] with these costs: [list].
51. Calculate break-even units for price [Rs], variable cost [Rs], fixed cost [Rs] and show the steps.
52. Draft a payment plan offer for a client who owes [Rs].
53. Suggest how to price [service] using cost-plus and value-based methods; show both.
54. Write a cash-flow checklist for the first week of each month.
55. Turn these expenses into categories and totals: [list].
56. Draft an invoice template text with terms for [business].
57. Compare these two supplier quotes and list pros/cons: [quotes].
58. Create a simple discount policy that protects margin of [x]%.
59. Write questions to ask an accountant about [topic].
60. Summarise this month's numbers vs last month in 5 lines: [numbers].

## My prompts
Save your best edited prompts here.

1. ____________________
2. ____________________
3. ____________________
"""

PROPOSAL_DOC = """
# Proposal template
Prepared for: [Client] · Prepared by: [Your name / company] · Date: [date]

## 1. Your goal
[One paragraph in the client's words.]

## 2. What we'll do
- In scope: [deliverable 1], [deliverable 2], [deliverable 3]
- Not included: [out of scope]

## 3. Timeline
| Week | Milestone |
|---|---|
| 1 | [Kick-off + access] |
| 2 | [Build + test] |
| 3 | [Handover + training] |

## 4. Packages
| Package | What's included | Price (Rs) |
|---|---|---|
| Basic | [ ] | [ ] |
| Standard | [ ] | [ ] |
| Premium | [ ] | [ ] |

## 5. Payment terms
50% to start, 50% on handover. Bank transfer / JazzCash / Easypaisa. Quote valid for 14 days.

## 6. Assumptions
- Client provides access to [accounts] by [date].
- Changes after approval are quoted separately.

## 7. Next step
Reply "Approved" with your package choice and we'll send the first invoice.
"""

XL = {"receipt-scanner-ledger": (x_ledger, ["Vendor", "Amount", "Category", "Check"], [("Example Traders", "18,500", "Stock", "OK"), ("Example Courier", "2,400", "Delivery", "CHECK"), ("Example Ads", "6,000", "Ads", "OK"), ("Example Mart", "3,150", "Food", "OK"), ("Example Net", "4,999", "Utilities", "OK")], ["Ledger", "Summary"]),
      "ai-tool-stack-planner": (x_stack, ["Tool", "Rs / mo", "Uses / wk", "Verdict"], [("AI assistant", "5,600", "25", "KEEP"), ("Design tool", "3,640", "6", "KEEP"), ("Video trial", "4,200", "0", "CANCEL"), ("Scheduler", "2,800", "2", "REVIEW"), ("Transcriber", "2,240", "4", "KEEP")], ["Tools", "Settings"]),
      "automation-roi-calculator": (x_roi, ["Task", "Hrs / mo", "Rs / mo", "Priority"], [("Typing leads", "17.3", "10,392", "HIGH"), ("Sorting emails", "14.4", "8,660", "HIGH"), ("Monthly report", "8.7", "5,196", "MEDIUM"), ("Invoices", "3.2", "1,948", "LOW"), ("Stock count", "6.5", "3,897", "MEDIUM")], ["Tasks", "Settings"])}
DOCS = {"business-prompt-vault": ("The Business Prompt Vault", PROMPT_VAULT, ["60 prompts in 5 departments", "Editable Word / Google Docs", "Fill-the-bracket format", "'My prompts' page"]),
        "quotation-proposal-generator": ("Quotation & Proposal Generator", None, ["Proposal prompt + workflow", "Editable proposal template", "Packages + payment terms", "Follow-up message"])}

CHAT = {"whatsapp-ai-sales-assistant": ("Your store", ("Is the black kurta available in L? Price?", "Yes, L is in stock — Rs 3,200 + delivery. COD available in Karachi. Want me to book it for you?")),
        "website-faq-chatbot": ("Website assistant", ("Do you deliver outside Karachi?", "Yes — all over Pakistan in 3–5 working days. Want delivery charges for your city?")),
        "clinic-appointment-assistant": ("City Clinic", ("Can I see the skin specialist on Friday evening?", "Friday 6–9 pm is available. May I have your name and phone number to book?")),
        "property-lead-qualifier": ("Property desk", ("Looking for a 2-bed flat on rent in Clifton", "Great! What's your monthly budget and when do you want to move in?")),
        "restaurant-order-bot": ("Your restaurant", ("2 zinger burgers and 1 large fries", "Done: 2 Zinger + 1 Large Fries = Rs 1,850. Delivery or pickup?")),
        "support-knowledge-agent": ("Support team", ("My order arrived damaged", "Sorry about that! Please share a photo — exchanges are free within 7 days. A team member will confirm.")) }

PRODUCTS = []
for i, w in enumerate(W, 1):
    slug, name, cat, price, mrp, tag, flow, tools, steps, prompt, checks, badge = w
    p = dict(id=i, slug=slug, name=name, cat=cat, fmt="pdf", price=price, mrp=mrp, tagline=tag, flow=flow, tools=tools, steps=steps, prompt=prompt, checks=checks,
             desc=f"{tag} A step-by-step blueprint: trigger, AI step and action, the tools you need, a copy-paste prompt, quality checks and how to automate it.",
             outcomes=[f"{flow[0][1]} handled the same way every time", f"{flow[1][1]} — with a human check", f"{flow[2][1]}"],
             includes=["Workflow map", f"{len(steps)} build steps", "Copy-paste AI prompt", "Quality checklist", "Automation + troubleshooting notes"], content=blueprint(w))
    if badge:
        p["badge"] = badge
    if slug in XL:
        fn, cols, rows, tabs = XL[slug]
        p.update(fmt="xlsx", content=fn, mock_cols=cols, mock_rows=rows, mock_tabs=tabs,
                 includes=["Ready Excel workbook", "Auto formulas", "Example rows", "PDF blueprint + prompt"])
    if slug in DOCS:
        title, body, inc = DOCS[slug]
        p.update(fmt="docx", includes=inc,
                 content=(lambda w, title, body: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, title, (body or "") + "\n" + blueprint(w) + ("" if body else PROPOSAL_DOC)))(w, title, body))
    if slug in CHAT:
        p["chat_name"], p["chat"] = CHAT[slug]
    PRODUCTS.append(p)


def EXTRA_PRODUCT_FILES(out, cfg):
    import pdfgen
    for p in cfg.PRODUCTS:
        if p["fmt"] == "xlsx":
            w = next(x for x in W if x[0] == p["slug"])
            pdfgen.build_pdf(os.path.join(out, f"{p['id']:02d}-{p['slug']}-blueprint.pdf"), dict(p, cat=cfg.CATEGORIES[p["cat"]], style=cfg.CAT_STYLE[p["cat"]]), blueprint(w))


BUNDLE = dict(name="The Full Vault", tagline="All 25 AI automations, agents, content workflows and business systems.", price=7999, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Unlock the Full Vault — all 25 products for [[Rs 7,999]]",
    kicker="AI automations & workflows · Karachi",
    h1=("Work smarter.", "Create faster."),
    lead="25 ready-to-use AI automations, chatbot blueprints, content workflows and business systems — tools, steps, prompts and checks for Pakistani businesses. [[Order on WhatsApp, get your files instantly.]]",
    trust=["Instant delivery", "JazzCash · Easypaisa · Bank", "Human-checked AI"],
    hero_covers=["lead-capture-autopilot", "whatsapp-ai-sales-assistant", "automation-roi-calculator"],
    hero_slides=["lead-capture-autopilot", "whatsapp-ai-sales-assistant", "faceless-youtube-pipeline", "automation-roi-calculator", "business-prompt-vault"],
    stats=[(25, "", "AI products"), (4, "", "categories"), (60, "", "business prompts"), (7, "-day", "file guarantee")],
    how_title="Pick. Build. Run.",
    steps=[("Pick a product", "Start with the task that eats most of your week — the ROI calculator ranks them for you."),
           ("Build it step by step", "Clear steps for Make, Zapier, n8n, WhatsApp and Google Sheets — no coding needed."),
           ("Check, then switch it on", "Test with real examples and keep a human check where it matters.")],
    products_title="Inside the vault",
    products_sub="Automations, AI agents, content workflows and business systems — open any product for the full breakdown.",
    bundle_points=["All 25 products", "3 Excel workbooks + 2 Word templates", "60-prompt Business Prompt Vault", "Free updates"],
    faq_title="Questions",
    faq=[("Do I need coding?", "No. Every product works with no-code tools — Make, Zapier, n8n, Google Sheets, WhatsApp and an AI assistant. Steps are explained from zero."),
         ("Which AI tool do I need?", "Any mainstream AI assistant works (ChatGPT, Claude, Gemini). Automations use the AI module in Make, Zapier or n8n."),
         ("How do I order?", "Tap 'Order on WhatsApp', pay by bank transfer, JazzCash or Easypaisa, and we send your download link."),
         ("Will it save me X hours?", "No promises — it depends on your volume. The ROI calculator helps you measure your own time before and after."),
         ("Can I set these up for my clients?", "Yes — the Freelancer Kit, proposal template and ROI calculator are made for that. Reselling the files themselves isn't allowed."),
         ("What if a file doesn't open?", "Message us within 7 days and we'll fix it or replace it.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Order on WhatsApp", bundle_link="See the Full Vault", nav_products="Products",
                nav_how="How it works", nav_bundle="Full Vault", cta1="Explore the vault", save="Save", one_time="One-time payment · instant delivery",
                buy_bundle="Order the Full Vault"),
    wa_text="Hi Digital Vault! I'd like to order \"{name}\" ({price}). Please send payment details.",
    og_banner="og-image",
)


# ---------------------------------------------------------------- hand-built website (home + product pages)
CAT_COLOR = {"auto": "#F2542D", "agents": "#2F7D5B", "content": "#3557D4", "biz": "#9A7330"}
CAT_DESC = {"auto": "Make, Zapier and n8n workflows that move leads, emails, receipts and reports without copy-paste.",
            "agents": "WhatsApp and website assistants that answer from your own catalogue — and hand real conversations to you.",
            "content": "Repeatable systems for YouTube, Reels, captions, product photos and blogs.",
            "biz": "Prompt library, hiring, proposals, tool costs and ROI — the back office, organised."}
CAT_SHORT = {"auto": "Automations", "agents": "Agents", "content": "Content", "biz": "Systems"}
IG, FB = "https://www.instagram.com/digitalvaultofficial1", "https://www.facebook.com/digitalvaultofficial1"
ARROW = '<svg class="ar" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h11M11 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def _wa_svg(E):
    return E.WA_SVG.replace("<svg ", '<svg class="wa-i" aria-hidden="true" ')


def _hd_covers(out, cfg):
    """Sharper 1280px WebP covers for large placements (hero, product page)."""
    from PIL import Image
    src = os.path.join(out, "..", "..", "visuals", "covers")
    os.makedirs(os.path.join(out, "assets", "covers-hd"), exist_ok=True)
    for p in cfg.PRODUCTS:
        f = f"{p['id']:02d}-{p['slug']}"
        Image.open(os.path.join(src, f + ".png")).convert("RGB").save(os.path.join(out, "assets", "covers-hd", f + ".webp"), "WEBP", quality=80)
    return lambda p: f"assets/covers-hd/{p['id']:02d}-{p['slug']}.webp"


def _header(b, S, wa_link, root="", active=""):
    links = "".join(f'<a href="{root}index.html#products" data-f="{k}">{CAT_SHORT[k]}</a>' for k in CATEGORIES)
    return (f'<header class="hd" id="top"><div class="wrap hd-in"><a class="wordmark" href="{root}index.html" aria-label="Digital Vault — home">Digital VAULT.</a>'
            f'<nav class="hd-nav" aria-label="Main">{links}<a href="{root}index.html#full-vault">Full Vault</a><a href="{root}index.html#faq">FAQ</a></nav>'
            f'<a class="hd-cta" href="{wa_link}" target="_blank" rel="noopener">WhatsApp us</a></div></header>')


def _footer(b, root=""):
    cats = "".join(f'<li><a href="{root}index.html#products" data-f="{k}">{escape(v)}</a></li>' for k, v in CATEGORIES.items())
    return (f'<footer class="ft"><div class="wrap"><div class="ft-grid"><div><p class="ft-tag">AI tools, templates &amp; digital products.<br>Made in Karachi.</p></div>'
            f'<div><h4>Shop</h4><ul>{cats}<li><a href="{root}index.html#full-vault">The Full Vault</a></li></ul></div>'
            f'<div><h4>Help</h4><ul><li><a href="{root}index.html#faq">FAQ</a></li><li><a href="https://wa.me/{b["whatsapp"]}" target="_blank" rel="noopener">WhatsApp</a></li><li>JazzCash · Easypaisa · Bank</li></ul></div>'
            f'<div><h4>Follow</h4><ul><li><a href="{IG}" target="_blank" rel="noopener">Instagram</a></li><li><a href="{FB}" target="_blank" rel="noopener">Facebook</a></li><li>{escape(b["handle"])}</li></ul></div></div>'
            f'<div class="ft-word" aria-hidden="true">Digital VAULT.</div><div class="ft-base"><span>© 2026 Digital Vault, Karachi</span><span>Unlock Your Potential</span></div></div></footer>')


def _card(E, cfg, p, img, root=""):
    badge = f'<span class="cd-badge">{escape(p["badge"])}</span>' if p.get("badge") else ""
    return (f'<a class="cd rv" href="{root}products/{p["slug"]}.html" data-cat="{p["cat"]}" style="--c:{CAT_COLOR[p["cat"]]}">'
            f'<figure class="cd-img">{badge}<img src="{root}{img(p)}" alt="{escape(p["name"])}" loading="lazy" width="640" height="360"></figure>'
            f'<div class="cd-body"><p class="cd-cat"><i></i>{escape(cfg.CATEGORIES[p["cat"]])}<span>DV-{p["id"]:02d}</span></p>'
            f'<h3>{escape(p["name"])}</h3><p class="cd-tag">{escape(p["tagline"])}</p>'
            f'<p class="cd-foot"><b>{E.money(cfg, p["price"])}</b><span>View {ARROW}</span></p></div></a>')


def _home(E, cfg, img, hd):
    b, S = cfg.BRAND, cfg.SITE
    P = cfg.PRODUCTS
    by = {p["slug"]: p for p in P}
    total = sum(p["price"] for p in P)
    wa_hi = f'https://wa.me/{b["whatsapp"]}?text={quote("Hi Digital Vault! I have a question.")}'
    wa_bundle = f'https://wa.me/{b["whatsapp"]}?text={quote(S["wa_text"].replace("{name}", cfg.BUNDLE["name"]).replace("{price}", E.money(cfg, cfg.BUNDLE["price"])))}'
    art = [by[s] for s in ("lead-capture-autopilot", "whatsapp-ai-sales-assistant", "automation-roi-calculator")]
    art_h = "".join(f'<a class="ha ha{i}" href="products/{p["slug"]}.html" aria-label="{escape(p["name"])}"><img src="{hd(p)}" alt="{escape(p["name"])}" width="1280" height="720"{"" if i == 0 else " loading=lazy"}></a>' for i, p in enumerate(art))
    shelves = ""
    for i, (k, v) in enumerate(CATEGORIES.items(), 1):
        ps = [p for p in P if p["cat"] == k]
        th = "".join(f'<img src="{img(p)}" alt="" loading="lazy" width="640" height="360">' for p in ps[:3])
        shelves += (f'<li class="rv"><a class="sh" href="#products" data-f="{k}" style="--c:{CAT_COLOR[k]}"><span class="sh-no">0{i}</span>'
                    f'<span class="sh-main"><span class="sh-name"><i></i>{escape(v)}</span><span class="sh-desc">{escape(CAT_DESC[k])}</span></span>'
                    f'<span class="sh-thumbs" aria-hidden="true">{th}</span><span class="sh-count">{len(ps)} products {ARROW}</span></a></li>')
    tabs = f'<button class="on" data-f="all">All <sup>{len(P)}</sup></button>' + "".join(f'<button data-f="{k}">{CAT_SHORT[k]} <sup>{sum(1 for p in P if p["cat"] == k)}</sup></button>' for k in CATEGORIES)
    cards = "".join(_card(E, cfg, p, img) for p in P)
    mosaic = "".join(f'<img src="{img(p)}" alt="" loading="lazy" width="640" height="360">' for p in P + P[:5])
    faq = "".join(f'<details class="rv"><summary>{escape(q)}<span aria-hidden="true"></span></summary><p>{escape(a)}</p></details>' for q, a in S["faq"])
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "name": "Digital Vault", "url": f"https://{b['domain']}/", "sameAs": [IG, FB], "address": {"@type": "PostalAddress", "addressLocality": "Karachi", "addressCountry": "PK"}},
        {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i, "url": f"https://{b['domain']}/products/{p['slug']}.html", "name": p["name"]} for i, p in enumerate(P, 1)]}]}
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Digital Vault — AI automations, agents & workflows for Pakistani businesses</title>
<meta name="description" content="{escape(b["promise"])}"><link rel="canonical" href="https://{b["domain"]}/">
<meta property="og:title" content="Digital Vault — Work smarter. Create faster."><meta property="og:description" content="{escape(b["promise"])}"><meta property="og:image" content="assets/og.png">
<meta name="theme-color" content="#F1EEE7"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml">{E.fonts_link(b)}<link rel="stylesheet" href="assets/dv.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body class="home">
{_header(b, S, wa_hi)}
<main>
<section class="hero"><div class="wrap hero-in">
<div class="hero-copy"><p class="kicker"><i></i>Karachi · AI tools, templates &amp; digital products</p>
<h1><span class="ln"><span>Work smarter.</span></span><span class="ln"><span>Create <em>faster.<svg viewBox="0 0 300 24" preserveAspectRatio="none" aria-hidden="true"><path d="M3 17 C 80 6, 190 4, 297 12"/></svg></em></span></span></h1>
<p class="lede">25 ready-to-use AI automations, chatbot blueprints, content workflows and business systems — with the tools, steps, prompts and checks to actually run them.</p>
<div class="hero-cta"><a class="btn" href="#products">Browse the vault {ARROW}</a><a class="tlink" href="#full-vault">Or get all 25 for {E.money(cfg, cfg.BUNDLE["price"])}</a></div>
<ul class="facts"><li><b>25</b> products, 4 categories</li><li><b>Instant</b> delivery on WhatsApp</li><li><b>Local</b> JazzCash · Easypaisa · Bank</li></ul></div>
<div class="hero-art"><div class="ha-stack">{art_h}</div><p class="ha-note"><span>Start here</span><a href="products/automation-starter-kit.html">AI Automation Starter Kit — {E.money(cfg, by["automation-starter-kit"]["price"])} {ARROW}</a></p></div>
</div></section>

<section class="sec" id="inside"><div class="wrap">
<div class="sh-head rv"><p class="label">What's inside</p><h2>Four shelves.<br>Twenty-five tools.</h2></div>
<ol class="shelves">{shelves}</ol></div></section>

<section class="sec sec-tight" id="products"><div class="wrap">
<div class="pr-head"><div class="rv"><p class="label">The vault</p><h2>Every product</h2></div><div class="tabs rv" role="tablist" aria-label="Filter products">{tabs}</div></div>
<div class="grid" id="grid">{cards}</div></div></section>

<section class="dark" id="how"><div class="wrap">
<div class="how-head rv"><p class="label">How it works</p><h2>From file to running system<br>in an afternoon.</h2></div>
<ol class="how">
<li class="rv"><span>01</span><h3>Order on WhatsApp</h3><p>Pick a product, message us, pay by JazzCash, Easypaisa or bank transfer. Your download link arrives right away.</p></li>
<li class="rv"><span>02</span><h3>Follow the build</h3><p>Every file walks you through it: the tools, each step in Make, Zapier, n8n or Sheets, and the exact prompt to paste.</p></li>
<li class="rv"><span>03</span><h3>Check, then switch on</h3><p>Test with real examples using the checklist. A person stays in the loop wherever it matters.</p></li></ol>
<div class="every rv"><p>Inside every file</p><ul><li>Workflow map</li><li>Step-by-step build</li><li>Copy-paste AI prompt</li><li>Quality checklist</li><li>Troubleshooting</li></ul></div>
</div></section>

<section class="sec" id="full-vault"><div class="wrap fv">
<div class="fv-art" aria-hidden="true"><div class="fv-mosaic">{mosaic}</div></div>
<div class="fv-copy rv"><p class="label">The Full Vault</p><h2>All 25 products.<br>One price.</h2>
<p class="fv-price"><b>{E.money(cfg, cfg.BUNDLE["price"])}</b><span>instead of {E.money(cfg, total)} if bought one by one</span></p>
<ul class="ticks"><li>All 25 automations, agents, workflows and systems</li><li>3 Excel workbooks + 2 Word templates</li><li>The 60-prompt Business Prompt Vault</li><li>Free updates when tools change</li></ul>
<a class="btn btn-lg" href="{wa_bundle}" target="_blank" rel="noopener">{_wa_svg(E)} Order the Full Vault</a>
<p class="small">One-time payment. Files delivered on WhatsApp right after payment.</p></div></div></section>

<section class="sec promise"><div class="wrap"><ul class="pm">
<li class="rv"><h3>Human-checked AI</h3><p>Every workflow keeps a person in the loop before anything reaches a customer.</p></li>
<li class="rv"><h3>No fake promises</h3><p>No income claims, no "save 40 hours" headlines. Measure your own time with the ROI calculator.</p></li>
<li class="rv"><h3>Built for Pakistan</h3><p>WhatsApp-first, Roman Urdu where it helps, rupee pricing, local payment methods.</p></li>
<li class="rv"><h3>7-day file guarantee</h3><p>If a file doesn't open or isn't as described, message us within 7 days.</p></li></ul></div></section>

<section class="sec" id="faq"><div class="wrap faq-in">
<div class="faq-side rv"><p class="label">FAQ</p><h2>Questions,<br>answered.</h2><div class="ask"><p>Still unsure which one to start with?</p><a class="btn btn-ghost" href="{wa_hi}" target="_blank" rel="noopener">{_wa_svg(E)} Ask us on WhatsApp</a></div></div>
<div class="faq">{faq}</div></div></section>
</main>
{_footer(b)}
<a class="wa-fab" href="{wa_hi}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{_wa_svg(E)}</a>
<script src="assets/dv.js" defer></script></body></html>'''


def _pdp(E, cfg, p, img, hd):
    b, S = cfg.BRAND, cfg.SITE
    price = E.money(cfg, p["price"])
    wa = f'https://wa.me/{b["whatsapp"]}?text={quote(S["wa_text"].replace("{name}", p["name"]).replace("{price}", price))}'
    wa_hi = f'https://wa.me/{b["whatsapp"]}?text={quote("Hi Digital Vault! I have a question about " + p["name"] + ".")}'
    site = f"https://{b['domain']}"
    c = CAT_COLOR[p["cat"]]
    title = f"{p['name']} — {cfg.CATEGORIES[p['cat']]} | Digital Vault"
    meta = f"{p['tagline']} Tools, step-by-step build, copy-paste prompt and checks. {price}, instant delivery in Pakistan."
    fmt = E.FMT.get(p["fmt"], p["fmt"]) + (" + PDF blueprint" if p["fmt"] == "xlsx" else "")
    faq = [("Do I need coding?", "No. Every step uses no-code tools and is explained from zero."),
           ("What format is it?", fmt + "."),
           ("How do I receive it?", "Order on WhatsApp, pay by JazzCash, Easypaisa or bank transfer, and we send your download link right away."),
           ("What if it doesn't open?", "Message us within 7 days and we'll fix or replace the file.")]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Product", "name": p["name"], "description": meta, "image": f"{site}/{hd(p)}", "sku": f"DV-{p['id']:02d}", "brand": {"@type": "Brand", "name": "Digital Vault"},
         "offers": {"@type": "Offer", "price": p["price"], "priceCurrency": "PKR", "availability": "https://schema.org/InStock", "url": f"{site}/products/{p['slug']}.html"}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": site + "/"},
                                                         {"@type": "ListItem", "position": 2, "name": cfg.CATEGORIES[p["cat"]], "item": site + "/#products"},
                                                         {"@type": "ListItem", "position": 3, "name": p["name"]}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    NODE = {"trigger": "Trigger", "ai": "AI step", "action": "Action", "check": "You check"}
    flow = "".join(f'<li class="{"hot" if k == "ai" else ""}"><span>{j}</span><small>{NODE.get(k, k)}</small><b>{escape(t)}</b></li>' for j, (k, t) in enumerate(p["flow"], 1))
    open_steps = "".join(f'<li class="rv"><span>{i:02d}</span><p>{escape(s)}</p></li>' for i, s in enumerate(p["steps"][:3], 1))
    locked = "".join(f'<li class="lk"><span>{i:02d}</span><p>{escape(s)}</p></li>' for i, s in enumerate(p["steps"][3:], 4))
    rel = [x for x in cfg.PRODUCTS if x["cat"] == p["cat"] and x["slug"] != p["slug"]][:3]
    relh = "".join(_card(E, cfg, x, img, "../") for x in rel)
    faqh = "".join(f'<details class="rv"><summary>{escape(q)}<span aria-hidden="true"></span></summary><p>{escape(a)}</p></details>' for q, a in faq)
    pv = escape(p["prompt"][:150])
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(meta)}"><link rel="canonical" href="{site}/products/{p['slug']}.html">
<meta property="og:type" content="product"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(meta)}"><meta property="og:image" content="{site}/{hd(p)}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#F1EEE7"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
{E.fonts_link(b)}<link rel="stylesheet" href="../assets/dv.css"><script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body class="pdp" style="--c:{c}">
{_header(b, S, wa_hi, "../")}
<main><div class="wrap">
<nav class="crumb" aria-label="Breadcrumb"><a href="../index.html">Home</a><span>/</span><a href="../index.html#products" data-f="{p["cat"]}">{escape(cfg.CATEGORIES[p["cat"]])}</a><span>/</span><b>{escape(p["name"])}</b></nav>
<section class="pd">
<div class="pd-media"><figure class="pd-cover"><img src="../{hd(p)}" alt="{escape(p["name"])} — product cover" width="1280" height="720"></figure>
<div class="pd-flow"><p class="label">How it runs</p><ol>{flow}</ol></div></div>
<aside class="pd-buy" id="buy"><p class="cd-cat"><i></i>{escape(cfg.CATEGORIES[p["cat"]])}<span>DV-{p["id"]:02d}</span>{f'<em>{escape(p["badge"])}</em>' if p.get("badge") else ""}</p>
<h1>{escape(p["name"])}</h1><p class="pd-tag">{escape(p["tagline"])}</p>
<p class="pd-price">{price}<span>one-time payment</span></p>
<dl class="pd-facts"><div><dt>Format</dt><dd>{escape(fmt)}</dd></div><div><dt>Delivery</dt><dd>Instant, on WhatsApp</dd></div><div><dt>Coding</dt><dd>None needed</dd></div><div><dt>Payment</dt><dd>JazzCash · Easypaisa · Bank</dd></div></dl>
<a class="btn btn-lg btn-block" id="buy-btn" href="{wa}" target="_blank" rel="noopener">{_wa_svg(E)} Order on WhatsApp — {price}</a>
<a class="pd-up" href="../index.html#full-vault"><span>Or unlock all 25 products</span><b>{E.money(cfg, cfg.BUNDLE["price"])} {ARROW}</b></a>
<ul class="pd-trust"><li>7-day file guarantee</li><li>Free updates</li><li>Human-checked AI</li></ul></aside>
</section>

<section class="pd-sec pd-two"><div class="rv"><p class="label">What you get</p><h2>Outcomes</h2><ul class="ticks">{"".join(f"<li>{escape(o)}</li>" for o in p["outcomes"])}</ul></div>
<div class="rv"><p class="label">In the file</p><h2>Included</h2><ul class="ticks">{"".join(f"<li>{escape(o)}</li>" for o in p["includes"])}</ul></div></section>

<section class="pd-sec"><div class="rv"><p class="label">Build preview</p><h2>The first steps, in full.</h2></div>
<ol class="steps">{open_steps}{locked}</ol>
<div class="vault-lock rv"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="2.2" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M8.2 10.5V8a3.8 3.8 0 0 1 7.6 0v2.5" fill="none" stroke="currentColor" stroke-width="1.7"/></svg>
<p><b>{len(p["steps"]) - 3} more steps, the full prompt and the checklist</b> unlock with the file.</p><a class="tlink" href="#buy">Get it — {price}</a></div></section>

<section class="pd-sec pd-two"><div class="rv"><p class="label">Prompt preview</p><h2>The AI prompt</h2><div class="prompt"><code>{pv}…</code></div><p class="small">Full prompt, with every [bracket] explained, in the file.</p></div>
<div class="rv"><p class="label">Tools</p><h2>What you need</h2><ul class="ticks">{"".join(f"<li>{escape(t)}</li>" for t in p["tools"])}</ul></div></section>

<section class="pd-sec"><div class="checks rv"><p class="label">Quality checks</p><h2>Built-in human checks</h2><ol>{"".join(f"<li><span>{i}</span>{escape(x)}</li>" for i, x in enumerate(p["checks"], 1))}</ol></div></section>

<section class="pd-sec faq-in"><div class="faq-side rv"><p class="label">FAQ</p><h2>Good to know</h2></div><div class="faq">{faqh}</div></section>

<section class="pd-sec"><div class="rv rel-head"><p class="label">Related</p><h2>More from {escape(cfg.CATEGORIES[p["cat"]])}</h2></div><div class="grid">{relh}</div></section>
</div>
<section class="dark endcta"><div class="wrap"><h2>Unlock it today.</h2><p>{escape(p["tagline"])}</p><a class="btn btn-lg btn-light" href="{wa}" target="_blank" rel="noopener">{_wa_svg(E)} Order on WhatsApp — {price}</a></div></section>
</main>
{_footer(b, "../")}
<div class="sticky"><span><b>{escape(p["name"])}</b>{price}</span><a class="btn" href="{wa}" target="_blank" rel="noopener">{_wa_svg(E)} Order</a></div>
<script src="../assets/dv.js" defer></script></body></html>'''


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
    open(os.path.join(out, "assets", "dv.css"), "w").write(DV_CSS)
    open(os.path.join(out, "assets", "dv.js"), "w").write(DV_JS)
    for f in ("style.css", "app.js"):  # engine defaults are replaced by dv.css / dv.js
        try:
            os.remove(os.path.join(out, "assets", f))
        except OSError:
            pass
    open(os.path.join(out, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                                     + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(out, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {site}/sitemap.xml\n")


DV_CSS = r"""
:root{--paper:#F1EEE7;--paper2:#E7E2D6;--card:#FFFFFF;--ink:#111110;--ink2:#2A2926;--muted:#6A655C;--line:#D9D3C6;--acc:#F2542D;
--d:'Anton','Impact','Arial Narrow',sans-serif;--t:'Inter Tight','Inter',system-ui,sans-serif;--e:cubic-bezier(.2,.75,.15,1)}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}html,body{overflow-x:clip}
body{background:var(--paper);color:var(--ink);font-family:var(--t);font-size:17px;line-height:1.55;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}img{display:block;max-width:100%;height:auto}button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}
h1,h2,h3{font-weight:400}h2{font-family:var(--d);font-size:clamp(40px,5.4vw,76px);line-height:.98;letter-spacing:.003em}
.wrap{max-width:1240px;margin:0 auto;padding:0 24px}
.label{font-size:13px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);margin-bottom:16px}
.small{font-size:14px;color:var(--muted)}
.ar{width:18px;height:18px;flex:none;transition:transform .35s var(--e)}
.wa-i{width:18px;height:18px;fill:currentColor;flex:none}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;background:var(--ink);color:#fff;border-radius:999px;padding:14px 24px;font-weight:600;font-size:16px;transition:background .25s,transform .25s var(--e)}
.btn:hover{background:#000;transform:translateY(-1px)}.btn:hover .ar{transform:translateX(3px)}
.btn-lg{padding:18px 30px;font-size:17px}.btn-block{width:100%}.btn-ghost{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--ink)}.btn-ghost:hover{background:var(--ink);color:#fff}
.btn-light{background:#fff;color:var(--ink)}.btn-light:hover{background:var(--acc);color:#fff}
.tlink{font-weight:600;border-bottom:1.5px solid currentColor;padding-bottom:2px;transition:color .2s}.tlink:hover{color:var(--acc)}
/* header */
.hd{position:sticky;top:0;z-index:40;background:rgba(241,238,231,.86);backdrop-filter:saturate(1.4) blur(12px);-webkit-backdrop-filter:saturate(1.4) blur(12px);border-bottom:1px solid transparent;transition:border-color .3s}
.hd.on{border-color:var(--line)}.hd-in{height:72px;display:flex;align-items:center;gap:28px}
.wordmark{font-family:var(--d);font-size:28px;line-height:1;letter-spacing:.01em}
.hd-nav{display:flex;gap:26px;margin-left:auto;font-size:15px;font-weight:500;color:var(--ink2)}.hd-nav a{position:relative}.hd-nav a::after{content:"";position:absolute;left:0;right:0;bottom:-4px;height:1.5px;background:currentColor;transform:scaleX(0);transform-origin:left;transition:transform .3s var(--e)}
.hd-nav a:hover::after{transform:scaleX(1)}
.hd-cta{font-size:15px;font-weight:600;border:1.5px solid var(--ink);border-radius:999px;padding:8px 16px;transition:background .2s,color .2s}.hd-cta:hover{background:var(--ink);color:#fff}
/* hero */
.hero{padding:64px 0 88px;border-bottom:1px solid var(--line)}.hero-in{display:grid;grid-template-columns:1.08fr .92fr;gap:64px;align-items:center}
.kicker{display:flex;align-items:center;gap:10px;font-size:14px;font-weight:600;color:var(--ink2)}.kicker i{width:8px;height:8px;border-radius:50%;background:var(--acc)}
.hero h1{font-family:var(--d);font-size:clamp(58px,6.6vw,104px);line-height:.95;letter-spacing:.003em;margin:26px 0 28px}
.ln{display:block;overflow:hidden;padding-bottom:.04em}.ln>span{display:inline-block;transform:translateY(104%);animation:rise 1s var(--e) forwards}.ln+.ln>span{animation-delay:.12s}
@keyframes rise{to{transform:none}}
.hero h1 em{font-style:normal;position:relative;display:inline-block;color:var(--acc)}
.hero h1 em svg{position:absolute;left:0;right:0;bottom:-.06em;width:100%;height:.2em;overflow:visible}
.hero h1 em path{fill:none;stroke:var(--ink);stroke-width:5;stroke-linecap:round;stroke-dasharray:320;stroke-dashoffset:320;animation:draw 1s .95s var(--e) forwards}
@keyframes draw{to{stroke-dashoffset:0}}
.lede{font-size:20px;line-height:1.5;color:var(--ink2);max-width:540px}
.hero-cta{display:flex;align-items:center;gap:26px;flex-wrap:wrap;margin:34px 0 40px}
.facts{list-style:none;display:flex;border-top:1px solid var(--line)}.facts li{flex:1;padding:16px 16px 0 0;font-size:14px;color:var(--muted);line-height:1.35}.facts li+li{padding-left:16px;border-left:1px solid var(--line)}
.facts b{display:block;font-family:var(--d);font-weight:400;font-size:22px;color:var(--ink);letter-spacing:.01em}
.hero-copy>*:not(h1){opacity:0;animation:fade .9s var(--e) forwards}.hero-copy .kicker{animation-delay:.05s}.hero-copy .lede{animation-delay:.35s}.hero-copy .hero-cta{animation-delay:.5s}.hero-copy .facts{animation-delay:.65s}
@keyframes fade{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.hero-art{position:relative}.ha-stack{position:relative;aspect-ratio:1/1.2}
.ha{position:absolute;width:76%;border-radius:12px;overflow:hidden;box-shadow:0 1px 0 rgba(17,17,16,.05),0 40px 70px -36px rgba(60,45,20,.55);opacity:0;animation:deal 1.1s var(--e) forwards;transition:transform .5s var(--e),box-shadow .5s}
.ha0{left:0;top:0;--r:-4deg;z-index:3;animation-delay:.3s}.ha1{right:0;top:32%;--r:3deg;z-index:2;animation-delay:.45s}.ha2{left:4%;top:64%;--r:-1.5deg;z-index:1;animation-delay:.6s}
.ha{transform:rotate(var(--r))}.ha:hover{transform:rotate(0) translateY(-8px) scale(1.02);z-index:5;box-shadow:0 1px 0 rgba(17,17,16,.05),0 50px 80px -34px rgba(60,45,20,.6)}
@keyframes deal{from{opacity:0;transform:translate(60px,30px) rotate(calc(var(--r) + 6deg))}to{opacity:1;transform:rotate(var(--r))}}
.ha-note{margin-top:22px;display:flex;flex-direction:column;gap:4px;font-size:14px;opacity:0;animation:fade .9s 1.1s var(--e) forwards}
.ha-note span{font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}.ha-note a{display:inline-flex;align-items:center;gap:8px;font-weight:600}.ha-note a:hover .ar{transform:translateX(3px)}
/* sections */
.sec{padding:110px 0}.sec-tight{padding-top:40px}
.rv{opacity:0;transform:translateY(22px);transition:opacity .8s var(--e),transform .8s var(--e)}.rv.in{opacity:1;transform:none}
/* shelves */
.sh-head{display:flex;flex-direction:column;margin-bottom:44px}
.shelves{list-style:none;border-top:1.5px solid var(--ink)}
.sh{display:grid;grid-template-columns:70px 1fr 300px 150px;gap:26px;align-items:center;padding:30px 4px;border-bottom:1px solid var(--line);position:relative;transition:padding .45s var(--e)}
.sh::before{content:"";position:absolute;inset:0;background:var(--ink);transform:scaleY(0);transform-origin:bottom;transition:transform .5s var(--e);z-index:-1}
.shelves li{position:relative;z-index:0}
.sh:hover{color:#fff;padding-left:20px;padding-right:20px}.sh:hover::before{transform:scaleY(1)}
.sh-no{font-family:var(--d);font-size:26px;color:var(--muted);transition:color .3s}.sh:hover .sh-no{color:var(--c)}
.sh-name{display:flex;align-items:center;gap:12px;font-family:var(--d);font-size:clamp(30px,3.4vw,46px);line-height:1}.sh-name i{width:12px;height:12px;border-radius:50%;background:var(--c)}
.sh-desc{display:block;margin-top:8px;color:var(--muted);max-width:520px;transition:color .3s}.sh:hover .sh-desc{color:#BDB8AD}
.sh-thumbs{position:relative;height:96px}.sh-thumbs img{position:absolute;top:8px;width:150px;border-radius:6px;box-shadow:0 14px 26px -16px rgba(0,0,0,.5);transition:transform .5s var(--e)}
.sh-thumbs img:nth-child(1){left:0;transform:rotate(-5deg)}.sh-thumbs img:nth-child(2){left:70px;transform:rotate(2deg);z-index:1}.sh-thumbs img:nth-child(3){left:140px;transform:rotate(6deg)}
.sh:hover .sh-thumbs img:nth-child(1){transform:rotate(-8deg) translate(-12px,-6px)}.sh:hover .sh-thumbs img:nth-child(3){transform:rotate(9deg) translate(12px,-6px)}
.sh-count{display:flex;align-items:center;justify-content:flex-end;gap:8px;font-weight:600;font-size:15px}.sh:hover .ar{transform:translateX(4px)}
/* product grid */
.pr-head{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap;margin-bottom:36px;padding-top:70px;border-top:1px solid var(--line)}
.tabs{display:flex;gap:6px;flex-wrap:wrap;background:var(--paper2);border-radius:999px;padding:5px}
.tabs button{border-radius:999px;padding:9px 16px;font-size:15px;font-weight:600;color:var(--ink2);transition:background .25s,color .25s}.tabs button sup{font-size:11px;color:var(--muted);margin-left:2px}
.tabs button:hover{background:rgba(255,255,255,.6)}.tabs button.on{background:var(--ink);color:#fff}.tabs button.on sup{color:#BDB8AD}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:40px 28px}
.cd{display:flex;flex-direction:column;transition:opacity .35s,transform .35s var(--e)}.cd.hide{display:none}
.cd-img{position:relative;border-radius:10px;overflow:hidden;background:var(--paper2);box-shadow:0 1px 0 rgba(17,17,16,.05),0 20px 40px -30px rgba(60,45,20,.5);transition:transform .5s var(--e),box-shadow .5s}
.cd-img img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;transition:transform .8s var(--e)}
.cd:hover .cd-img{transform:translateY(-6px);box-shadow:0 1px 0 rgba(17,17,16,.05),0 34px 50px -30px rgba(60,45,20,.6)}.cd:hover .cd-img img{transform:scale(1.035)}
.cd-badge{position:absolute;left:12px;top:12px;z-index:1;background:var(--ink);color:#fff;font-size:12px;font-weight:600;border-radius:999px;padding:4px 10px}
.cd-body{padding:18px 2px 0;display:flex;flex-direction:column;flex:1}
.cd-cat{display:flex;align-items:center;gap:8px;font-size:12.5px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}.cd-cat i{width:8px;height:8px;border-radius:50%;background:var(--c)}
.cd-cat span{margin-left:auto;letter-spacing:.06em}.cd-cat em{font-style:normal;background:var(--ink);color:#fff;border-radius:999px;padding:3px 9px;letter-spacing:.04em;text-transform:none;font-size:12px}
.cd h3{font-family:var(--d);font-size:28px;line-height:1.04;margin:10px 0 8px}
.cd-tag{color:var(--muted);font-size:15.5px;line-height:1.45;flex:1}
.cd-foot{display:flex;align-items:center;justify-content:space-between;margin-top:16px;padding-top:14px;border-top:1px solid var(--line)}
.cd-foot b{font-family:var(--d);font-weight:400;font-size:24px;letter-spacing:.02em;white-space:nowrap}.cd-foot span{display:flex;align-items:center;gap:6px;font-weight:600;font-size:15px}.cd:hover .cd-foot .ar{transform:translateX(4px)}
/* dark band */
.dark{background:var(--ink);color:#EDEAE3;padding:110px 0}.dark .label{color:#A39E93}
.how-head{margin-bottom:60px}.how{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid #34322E}
.how li{padding:34px 34px 10px 0}.how li+li{padding-left:34px;border-left:1px solid #34322E}
.how span{font-family:var(--d);font-size:64px;line-height:1;color:var(--acc)}.how h3{font-family:var(--d);font-size:32px;margin:22px 0 10px;color:#fff}.how p{color:#BDB8AD}
.every{margin-top:64px;display:flex;align-items:center;gap:26px;flex-wrap:wrap;padding-top:26px;border-top:1px solid #34322E}.every p{font-size:13px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:#A39E93}
.every ul{list-style:none;display:flex;flex-wrap:wrap;gap:10px}.every li{border:1px solid #3B3934;border-radius:999px;padding:7px 15px;font-size:15px}
/* full vault */
.fv{display:grid;grid-template-columns:1fr 1fr;gap:64px;align-items:center}
.fv-art{position:relative;aspect-ratio:1/1;border-radius:22px;overflow:hidden;background:var(--paper2)}
.fv-mosaic{position:absolute;inset:-25%;display:grid;grid-template-columns:repeat(5,1fr);gap:12px;transform:rotate(-12deg);animation:drift 40s linear infinite alternate}
.fv-mosaic img{width:100%;border-radius:6px;box-shadow:0 10px 20px -14px rgba(0,0,0,.5)}
@keyframes drift{to{transform:rotate(-12deg) translateY(-12%)}}
.fv-price{display:flex;align-items:baseline;gap:16px;flex-wrap:wrap;margin:26px 0 22px}.fv-price b{font-family:var(--d);font-weight:400;font-size:clamp(56px,6vw,84px);line-height:1;white-space:nowrap}.fv-price span{color:var(--muted);max-width:220px;line-height:1.35}
.ticks{list-style:none;display:grid;gap:12px;margin-bottom:30px}.ticks li{position:relative;padding-left:30px}.ticks li::before{content:"";position:absolute;left:0;top:.5em;width:14px;height:8px;border-left:2px solid var(--acc);border-bottom:2px solid var(--acc);transform:rotate(-45deg)}
.fv-copy .small{margin-top:14px}
/* promise */
.promise{padding-top:0}.pm{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);border-top:1.5px solid var(--ink)}
.pm li{padding:26px 24px 0 0}.pm li+li{padding-left:24px;border-left:1px solid var(--line)}.pm h3{font-family:var(--d);font-size:26px;margin-bottom:8px}.pm p{color:var(--muted);font-size:15.5px}
/* faq */
.faq-in{display:grid;grid-template-columns:.8fr 1.2fr;gap:64px;align-items:start}
.faq-side{position:sticky;top:110px}.ask{margin-top:34px;padding-top:24px;border-top:1px solid var(--line)}.ask p{color:var(--muted);margin-bottom:14px}
.faq{border-top:1.5px solid var(--ink)}.faq details{border-bottom:1px solid var(--line)}
.faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:20px;padding:24px 0;font-size:19px;font-weight:600}.faq summary::-webkit-details-marker{display:none}
.faq summary span{position:relative;width:16px;height:16px;flex:none}.faq summary span::before,.faq summary span::after{content:"";position:absolute;left:0;top:7px;width:16px;height:2px;background:var(--ink);transition:transform .35s var(--e)}
.faq summary span::after{transform:rotate(90deg)}.faq details[open] summary span::after{transform:rotate(0)}
.faq details p{color:var(--ink2);padding:0 40px 24px 0;max-width:640px}
/* footer */
.ft{background:var(--ink);color:#EDEAE3;padding:80px 0 30px}.ft-grid{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:30px}
.ft-tag{font-size:20px;line-height:1.4}.ft h4{font-size:13px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:#A39E93;margin-bottom:14px}
.ft ul{list-style:none;display:grid;gap:8px;color:#D6D2C8}.ft ul a:hover{color:#fff}
.ft-word{font-family:var(--d);font-size:clamp(60px,15.2vw,218px);line-height:.9;letter-spacing:.005em;margin:70px 0 22px;white-space:nowrap;color:#EDEAE3}
.ft-base{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;font-size:14px;color:#A39E93;border-top:1px solid #34322E;padding-top:18px}
.wa-fab{position:fixed;right:22px;bottom:22px;z-index:45;width:56px;height:56px;border-radius:50%;background:var(--ink);color:#fff;display:grid;place-items:center;box-shadow:0 14px 30px -10px rgba(0,0,0,.45);
transform:translateY(120px);transition:transform .45s var(--e),background .2s}.wa-fab.on{transform:none}.wa-fab:hover{background:#25D366}.wa-fab .wa-i{width:26px;height:26px}
/* product page */
.crumb{display:flex;gap:10px;flex-wrap:wrap;font-size:14px;color:var(--muted);padding:26px 0 22px}.crumb a:hover{color:var(--ink)}.crumb b{color:var(--ink);font-weight:600}
.pd{display:grid;grid-template-columns:1.15fr .85fr;gap:48px;align-items:start;padding-bottom:40px}
.pd-media{display:grid;gap:22px}.pd-cover{border-radius:14px;overflow:hidden;box-shadow:0 1px 0 rgba(17,17,16,.05),0 40px 70px -40px rgba(60,45,20,.55);opacity:0;animation:fade 1s .1s var(--e) forwards}
.pd-flow{background:var(--card);border-radius:14px;padding:24px 26px}.pd-flow .label{margin-bottom:14px}
.pd-flow ol{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:0;counter-reset:x}
.pd-flow li{position:relative;padding:0 18px 0 0;opacity:0;animation:fade .8s var(--e) forwards}.pd-flow li:nth-child(1){animation-delay:.5s}.pd-flow li:nth-child(2){animation-delay:.7s}.pd-flow li:nth-child(3){animation-delay:.9s}
.pd-flow li+li{padding-left:18px;border-left:1px solid var(--line)}
.pd-flow li span{display:grid;place-items:center;width:30px;height:30px;border-radius:50%;border:1.5px solid var(--ink);font-family:var(--d);font-size:15px;margin-bottom:12px}
.pd-flow li.hot span{background:var(--c);border-color:var(--c);color:#fff}
.pd-flow small{display:block;font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}.pd-flow b{display:block;font-weight:600;line-height:1.35;margin-top:4px}
.pd-buy{position:sticky;top:96px;opacity:0;animation:fade 1s .25s var(--e) forwards}
.pd-buy h1{font-family:var(--d);font-size:clamp(42px,4.6vw,64px);line-height:.98;margin:16px 0 14px}
.pd-tag{font-size:19px;color:var(--ink2);line-height:1.45}
.pd-price{display:flex;align-items:baseline;gap:14px;font-family:var(--d);font-size:54px;line-height:1;margin:28px 0 24px;white-space:nowrap}.pd-price span{font-family:var(--t);font-size:15px;color:var(--muted)}
.pd-facts{border-top:1.5px solid var(--ink);margin-bottom:24px}.pd-facts div{display:flex;justify-content:space-between;gap:16px;padding:12px 0;border-bottom:1px solid var(--line);font-size:15.5px}
.pd-facts dt{color:var(--muted)}.pd-facts dd{font-weight:600;text-align:right}
.pd-up{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-top:12px;padding:16px 20px;border-radius:14px;background:var(--paper2);font-size:15px;transition:background .25s}
.pd-up b{display:flex;align-items:center;gap:6px;white-space:nowrap}.pd-up:hover{background:#DED7C7}.pd-up:hover .ar{transform:translateX(3px)}
.pd-trust{list-style:none;display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:18px;font-size:14px;color:var(--muted)}.pd-trust li::before{content:"—";margin-right:6px}
.pd-sec{padding:70px 0;border-top:1px solid var(--line)}.pd-sec h2{font-size:clamp(34px,4vw,56px);margin-bottom:26px}
.pd-two{display:grid;grid-template-columns:1fr 1fr;gap:56px}.pd-two .ticks{margin:0}
.steps{list-style:none;border-top:1.5px solid var(--ink)}.steps li{display:grid;grid-template-columns:80px 1fr;gap:20px;padding:22px 0;border-bottom:1px solid var(--line);font-size:18px}
.steps li span{font-family:var(--d);font-size:30px;line-height:1;color:var(--c)}
.steps li.lk p{filter:blur(5px);user-select:none;color:var(--muted)}.steps li.lk span{color:var(--line)}
.vault-lock{display:flex;align-items:center;gap:18px;flex-wrap:wrap;margin-top:26px;padding:20px 24px;border-radius:14px;background:var(--ink);color:#EDEAE3}
.vault-lock svg{width:28px;height:28px;color:var(--acc)}.vault-lock p{flex:1;min-width:220px}.vault-lock .tlink{color:#fff}
.prompt{background:var(--ink);color:#EDEAE3;border-radius:14px;padding:24px 26px;position:relative;overflow:hidden;margin-bottom:14px}
.prompt code{font-family:'Space Mono',ui-monospace,monospace;font-size:14.5px;line-height:1.7}
.prompt::after{content:"";position:absolute;left:0;right:0;bottom:0;height:46%;background:linear-gradient(transparent,var(--ink))}
.checks ol{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.checks li{background:var(--card);border-radius:14px;padding:22px;font-weight:600;line-height:1.4}
.checks li span{display:block;font-family:var(--d);font-size:30px;font-weight:400;color:var(--c);margin-bottom:12px}
.rel-head{margin-bottom:6px}
.endcta{text-align:center;padding:100px 0}.endcta h2{color:#fff}.endcta p{color:#BDB8AD;margin:14px auto 30px;max-width:560px;font-size:18px}
.sticky{position:fixed;left:12px;right:12px;bottom:12px;z-index:45;display:none;align-items:center;justify-content:space-between;gap:12px;background:var(--ink);color:#fff;border-radius:18px;padding:10px 10px 10px 18px;
transform:translateY(140%);transition:transform .45s var(--e)}.sticky.on{transform:none}
.sticky span{display:flex;flex-direction:column;min-width:0;font-family:var(--d);font-size:20px;line-height:1.15}.sticky b{font-family:var(--t);font-size:13.5px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:#BDB8AD}
.sticky .btn{background:#fff;color:var(--ink);padding:12px 20px}
/* responsive */
@media(max-width:1020px){.hd-nav{display:none}.hd-cta{margin-left:auto}.hero-in,.fv,.faq-in,.pd{grid-template-columns:1fr}.hero-art{max-width:560px;width:100%;margin:10px auto 0}
.sh{grid-template-columns:52px 1fr 140px}.sh-thumbs{display:none}.grid{grid-template-columns:repeat(2,1fr)}.pm{grid-template-columns:1fr 1fr;row-gap:30px}.pm li:nth-child(3){padding-left:0;border-left:0}
.faq-side{position:static}.pd-buy{position:static}.ft-grid{grid-template-columns:1fr 1fr}}
@media(max-width:720px){body{font-size:16px}.wrap{padding:0 18px}.hero{padding:34px 0 64px}.hero h1{margin:20px 0 22px}.lede{font-size:18px}.hero-cta{gap:18px;margin:26px 0 32px}
.facts{flex-direction:column}.facts li,.facts li+li{padding:12px 0;border-left:0;border-bottom:1px solid var(--line)}.facts b{display:inline;margin-right:6px;font-size:20px}
.sec{padding:80px 0}.sh{grid-template-columns:40px 1fr;gap:14px;padding:22px 0}.sh:hover{padding-left:12px;padding-right:12px}.sh-count{grid-column:2;justify-content:flex-start}
.grid{grid-template-columns:1fr;gap:36px}.tabs{border-radius:16px}.pr-head{padding-top:50px}
.dark{padding:80px 0}.how{grid-template-columns:1fr}.how li,.how li+li{padding:26px 0;border-left:0;border-bottom:1px solid #34322E}.how span{font-size:48px}
.pm{grid-template-columns:1fr}.pm li,.pm li+li{padding:22px 0;border-left:0;border-bottom:1px solid var(--line)}
.ft-grid{grid-template-columns:1fr}
.pd-flow ol{grid-template-columns:1fr;gap:16px}.pd-flow li,.pd-flow li+li{padding:0;border-left:0;display:grid;grid-template-columns:42px 1fr;column-gap:0}.pd-flow li span{grid-row:span 2;margin:0}
.pd-two{grid-template-columns:1fr;gap:50px}.checks ol{grid-template-columns:1fr}.steps li{grid-template-columns:52px 1fr;font-size:16.5px}
.sticky{display:flex}.pdp main{padding-bottom:40px}.pdp .ft{padding-bottom:96px}.wa-fab{display:none}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.ln>span,.rv,.ha,.hero-copy>*,.pd-cover,.pd-buy,.pd-flow li{opacity:1!important;transform:none}
.ha0{transform:rotate(-4deg)}.ha1{transform:rotate(3deg)}.ha2{transform:rotate(-1.5deg)}.hero h1 em path{stroke-dashoffset:0}}
"""

DV_JS = r"""
(function(){
  const hd = document.querySelector('.hd'), fab = document.querySelector('.wa-fab'), sticky = document.querySelector('.sticky'), buy = document.getElementById('buy-btn');
  const onScroll = () => { const y = scrollY; hd && hd.classList.toggle('on', y > 8); fab && fab.classList.toggle('on', y > innerHeight * .7);
    if (sticky && buy) sticky.classList.toggle('on', buy.getBoundingClientRect().bottom < 0); };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  // scroll reveals (staggered within a group)
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; e.target.classList.add('in'); io.unobserve(e.target); }), { threshold: .12, rootMargin: '0px 0px -40px 0px' }) : null;
  const rv = [...document.querySelectorAll('.rv')];
  rv.forEach(el => { const sib = [...el.parentElement.children].filter(x => x.classList.contains('rv')); const i = sib.indexOf(el); el.style.transitionDelay = Math.min(i % 6, 5) * 70 + 'ms'; io ? io.observe(el) : el.classList.add('in'); });
  // product filter
  const grid = document.getElementById('grid'), tabs = [...document.querySelectorAll('.tabs button')];
  const filter = f => { if (!grid) return; tabs.forEach(t => t.classList.toggle('on', t.dataset.f === f));
    grid.querySelectorAll('.cd').forEach(c => { const show = f === 'all' || c.dataset.cat === f; c.classList.toggle('hide', !show); if (show) { c.classList.remove('in'); requestAnimationFrame(() => requestAnimationFrame(() => c.classList.add('in'))); } }); };
  tabs.forEach(t => t.addEventListener('click', () => filter(t.dataset.f)));
  document.querySelectorAll('a[data-f]').forEach(a => a.addEventListener('click', e => { if (!grid) { try { sessionStorage.setItem('dvf', a.dataset.f); } catch (_) {} return; }
    e.preventDefault(); filter(a.dataset.f); document.getElementById('products').scrollIntoView({ behavior: 'smooth' }); }));
  try { const f = sessionStorage.getItem('dvf'); if (f && grid) { sessionStorage.removeItem('dvf'); filter(f); } } catch (_) {}
})();
"""


POSTS = [
    dict(slug="launch", kind="brand", tag="now open", head="Unlock your [[potential.]]", size=118, sub="25 AI automations, agents, content workflows and business systems. Karachi · instant delivery."),
    dict(slug="lead-flow", kind="flow", cat="auto", tag="automation", head="Every lead, [[followed up.]]", size=112,
         nodes=[("trigger", "New Facebook / website lead"), ("ai", "AI scores need + budget"), ("action", "Sheet row + WhatsApp alert to you")]),
    dict(slug="first-five", kind="list", dark=True, tag="start here", head="Automate [[these]] first", size=118,
         items=["Typing leads into a sheet", "Answering the same questions", "Sorting your inbox", "Writing captions", "Making monthly reports"]),
    dict(slug="whatsapp-bot", kind="compare", cat="agents", tag="ai agent", head="Your WhatsApp, [[answered.]]", size=112, left="Without", right="With the assistant",
         rows=[("Same questions all day", "Instant answers from your catalogue"), ("Late-night chats missed", "Replies 24/7, hands hot chats to you"), ("Prices typed by hand", "Prices from one doc, always correct")]),
    dict(slug="rule", kind="list", tag="the rule", head="AI drafts. [[You check.]]", size=118,
         items=["Facts match the real product", "Prices match your list", "No fake reviews or urgency", "Customer data stays private", "A person approves what's sent"]),
    dict(slug="full-vault", kind="offer", dark=True, tag="full vault", head="All 25. [[One price.]]", size=118, cta="Order"),
]
CAPTIONS = [
    "Digital Vault is open. 🔓\n25 ready-to-use AI automations, chatbot blueprints, content workflows and business systems — tools, steps, prompts and checks. Work smarter. Create faster.\nOrder on WhatsApp · instant delivery.\n#DigitalVault #AIautomation #Karachi #smallbusinesspk",
    "Every lead, followed up. Form submitted → AI scores need + budget → sheet row + WhatsApp alert to you. You call the hot ones first.\n#leadgeneration #automation #businesspakistan",
    "Not sure what to automate first? Start with the tasks you repeat every day. The ROI calculator in the vault ranks them in hours and rupees.\n#productivity #AItools",
    "Your WhatsApp, answered — from your own catalogue, with hot chats handed to you. Built on the official WhatsApp Business Platform.\n#whatsappbusiness #chatbot #ecommercepakistan",
    "Our one rule: AI drafts, you check. Real facts, real prices, no fake reviews.\n#responsibleAI #smallbusiness",
    "The Full Vault: all 25 products + 3 Excel workbooks + the 60-prompt Business Prompt Vault for Rs 7,999. DM or WhatsApp to order.\n#DigitalVault #unlockyourpotential",
]
POSTING_NOTE = "Posting plan: Instagram + Facebook (@digitalvaultofficial1). One post a day for 6 days, then 3 per week; reply to every comment and DM within working hours."

ADS = [
    dict(slug="full-vault", kind="offer", dark=True, tag="full vault", head="25 AI products. [[One price.]]", size=108, cta="Order"),
    dict(slug="lead-autopilot", kind="product", cat="auto", product="lead-capture-autopilot", tag="best seller", head="Never lose a lead [[again.]]", size=104, cta="Order"),
    dict(slug="whatsapp-assistant", kind="product", cat="agents", dark=True, product="whatsapp-ai-sales-assistant", tag="ai agent", head="Answer customers [[24/7.]]", size=104, cta="Order"),
]
AD_COPY = [
    ("All 25 AI automations, chatbot blueprints, content workflows and business systems — tools, steps, prompts and checks. Rs 7,999, instant delivery on WhatsApp.", "The Full Vault — Digital Vault", "Send WhatsApp message"),
    ("New lead → AI scores it → saved to your sheet + WhatsApp alert. Step-by-step for Make or Zapier, no coding.", "Lead Capture → CRM Autopilot", "Send WhatsApp message"),
    ("Answers product questions from your own catalogue and hands hot chats to you. Built on the official WhatsApp Business Platform.", "WhatsApp AI Sales Assistant", "Send WhatsApp message"),
]
AD_NOTE = ("Campaign: Messages (Click to WhatsApp). Pakistan (start with Karachi, Lahore, Islamabad), 20–45, interests: small business, e-commerce, digital marketing, freelancing, ChatGPT (or Advantage+). "
           "Rs 1,000–2,000/day; start with ads 01 and 02. No income or guaranteed time-saving claims.")

RESEARCH_SUMMARY = ("**Why this niche:** Pakistani sellers, clinics, agencies and freelancers run on WhatsApp, Sheets and repeated manual work. "
                    "No-code AI automations (trigger → AI step → action, with a human check) are now practical on free and low-cost plans. "
                    "25 products across automations, AI agents, content and business systems give every visitor a starting point and a clear upgrade to the Full Vault.")
LAUNCH_LOCAL = """1. **WhatsApp number** — the site uses 923147352474. To use another number, change `WHATSAPP` in `config.py` and rebuild, or find-and-replace the number in the website files.
2. **Website** — drag `02-Website` onto app.netlify.com/drop; connect your domain (the files assume digitalvault.pk — change `domain` in config if different). Product pages, sitemap.xml and robots.txt are included.
3. **Delivery** — upload `01-Products` to Google Drive; send the link after payment.
4. **Socials** — your original logo is in `03-Logo-and-Banners/logo`; Facebook cover and story banner are in `banners`. Post the 6 posts with the captions.
5. **Ads** — ads 01 and 02 (`Ad-Copy.pdf`), Click-to-WhatsApp, Rs 1,000–2,000/day."""
LAUNCH_INTL = ""
OPEN_ITEMS = ("- WhatsApp number set to 923147352474 — confirm it's the Digital Vault number.\n"
              "- Domain digitalvault.pk is assumed for canonical links/sitemap — confirm or change `domain`.\n"
              "- Brand name, logo and handles were supplied by the client (@digitalvaultofficial1).\n"
              "- Meta ad policies and AI/automation tool features change — re-check before running ads.")


# custom website video (cards open real product pages)
VIDEO_JS = r"""
const { chromium, devices } = require('playwright');
const OUT = process.argv[2], BASE = process.argv[3], LOGO = process.argv[4], NAME = process.argv[5], BG = process.argv[6];
const CUR = `(()=>{const a=()=>{if(document.getElementById('__c'))return;const c=document.createElement('div');c.id='__c';c.style.cssText='position:fixed;z-index:99999;width:22px;height:22px;border-radius:50%;background:rgba(17,17,16,.15);border:2.5px solid #111;box-shadow:0 0 0 1.5px rgba(255,255,255,.7);pointer-events:none;transform:translate(-50%,-50%)';document.body.appendChild(c);document.addEventListener('mousemove',e=>{c.style.left=e.clientX+'px';c.style.top=e.clientY+'px'})};document.body?a():document.addEventListener('DOMContentLoaded',a)})();`;
const intro = s => `<head><link href="https://fonts.googleapis.com/css2?family=Anton&family=Lexend:wght@400&display=swap" rel="stylesheet"></head><body style="margin:0;height:100vh;display:grid;place-items:center;background:#F1EEE7;color:#111110"><div style="text-align:center;animation:i 1.1s ease both"><div style="font-family:Anton;font-size:120px;line-height:1">Digital VAULT.</div><div style="font-family:Lexend;font-size:34px;margin-top:10px">Unlock Your Potential</div><div style="font-family:Lexend;font-size:20px;opacity:.6;margin-top:30px">${s}</div></div><style>@keyframes i{from{opacity:0;transform:translateY(20px)}}</style></body>`;
const w = (p, ms) => p.waitForTimeout(ms);
async function sc(p, t, d = 2000) { await p.evaluate(async ({ t, d }) => { const s = scrollY, e = typeof t === 'number' ? t : document.querySelector(t).getBoundingClientRect().top + scrollY - 80; const t0 = performance.now();
  await new Promise(r => { const f = n => { const k = Math.min(1, (n - t0) / d), q = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; scrollTo(0, s + (e - s) * q); k < 1 ? requestAnimationFrame(f) : r(); }; requestAnimationFrame(f); }); }, { t, d }); }
async function mv(p, s) { const b = await p.locator(s).first().boundingBox(); await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2, { steps: 22 }); }
async function ck(p, s) { await mv(p, s); await w(p, 300); await p.locator(s).first().click(); }
(async () => { const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 1440, height: 900 }, recordVideo: { dir: OUT, size: { width: 1440, height: 900 } } }); await c.addInitScript(CUR); const p = await c.newPage();
  await p.setContent(intro('25 AI automations & workflows · website preview'), { waitUntil: 'networkidle' }); await w(p, 2800);
  await p.goto(BASE, { waitUntil: 'networkidle' }); await p.mouse.move(1000, 420, { steps: 20 }); await w(p, 8000);
  await sc(p, '#inside'); await mv(p, '.sh >> nth=1'); await w(p, 1400); await mv(p, '.sh >> nth=2'); await w(p, 1400); await sc(p, '#products'); await w(p, 1500);
  await ck(p, '.tabs button >> nth=1'); await w(p, 1400); await ck(p, '.tabs button >> nth=2'); await w(p, 1400); await ck(p, '.tabs button >> nth=3'); await w(p, 1400); await ck(p, '.tabs button >> nth=0'); await w(p, 800);
  await sc(p, '#products', 600); await mv(p, '.cd >> nth=1'); await w(p, 900); await mv(p, '.cd >> nth=2'); await w(p, 900);
  await ck(p, '.cd >> nth=1'); await p.waitForLoadState('networkidle'); await w(p, 3400);
  for (const y of [800, 1500, 2300, 3100]) { await sc(p, y, 1500); await w(p, 1300); }
  await p.goBack({ waitUntil: 'networkidle' }); await w(p, 800);
  await sc(p, '#how', 2000); await w(p, 2600); await sc(p, '#full-vault', 1800); await w(p, 2600); await sc(p, '#faq', 1600); await ck(p, '.faq details >> nth=0'); await w(p, 2000);
  const dv = p.video(); await c.close();
  const m = await b.newContext({ ...devices['iPhone 13'], viewport: { width: 390, height: 844 }, recordVideo: { dir: OUT, size: { width: 390, height: 844 } } }); const mp = await m.newPage();
  await mp.goto(BASE, { waitUntil: 'networkidle' }); await w(mp, 2800); for (const y of [800, 1700, 2700]) { await sc(mp, y, 1400); await w(mp, 900); }
  await mp.tap('.cd >> nth=1'); await mp.waitForLoadState('networkidle'); await w(mp, 2400); for (const y of [900, 1900]) { await sc(mp, y, 1400); await w(mp, 900); }
  const mvid = mp.video(); await m.close(); await b.close();
  console.log(JSON.stringify({ d: await dv.path(), m: await mvid.path() })); })();
"""
