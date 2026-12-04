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
    extra_fonts=["Anton", "Lexend:wght@400;500", "Space Mono:wght@400;700"],
    tagline="AI tools, templates & digital products",
    promise="25 AI automation and AI workflow products for Pakistani businesses, creators and freelancers — blueprints, prompts, Excel workbooks and templates. Order on WhatsApp, instant delivery.",
    name_story="The client's own brand — Digital Vault, Karachi: 'Unlock Your Potential'. A vault of ready-to-use AI systems.",
    primary="#0C0F14", accent="#8D96A5", highlight="#D9DEE5", green="#25D366", ink="#0C0F14", paper="#F4F6F8", soft="#E9ECF0",
    muted="#6A7282", line="#DDE1E7",
    display_font="Inter", jpeg=True, whatsapp=WHATSAPP, handle="@digitalvaultofficial1",
    support="Questions? Message Digital Vault on WhatsApp — we reply within working hours.",
    license_note="Personal/business licence: use these files in your own business or for your clients. Reselling or sharing the files is not allowed.",
    contact_line="Karachi · WhatsApp orders · instant delivery",
    banner_line="Work smarter. [[Create faster.]]",
    banner_sub="25 AI automations, agents & workflows — instant delivery",
    banners={"facebook-cover": (1640, 624), "og-image": (1200, 630), "instagram-story": (1080, 1920)},
)

CATEGORIES = {"auto": "AI Automations", "agents": "AI Agents & Chatbots", "content": "AI Content Studio", "biz": "Business Systems"}
CAT_STYLE = {k: ("#0C0F14", "#FFFFFF", c) for k, c in {"auto": "#7CC4FF", "agents": "#6FE3B4", "content": "#FFB27C", "biz": "#C4B5FF"}.items()}

# ---------------------------------------------------------------- client brand: wordmark logo, not a letter mark
E = sys.modules.get("__main__")
if E is not None and hasattr(E, "mark_svg"):
    def _mark(b, size=None, fill=None):
        s = f' width="{size}" height="{size}"' if size else ""
        return (f'<svg viewBox="0 0 64 64"{s} xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect width="64" height="64" rx="14" fill="{fill or "#0C0F14"}"/>'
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


# ---------------------------------------------------------------- per-product SEO + conversion pages
def SITE_EXTRA(E, cfg, out, img):
    b, S = cfg.BRAND, cfg.SITE
    os.makedirs(os.path.join(out, "products"), exist_ok=True)
    wa = lambda name, price: f'https://wa.me/{b["whatsapp"]}?text={quote(S["wa_text"].replace("{name}", name).replace("{price}", price))}'
    site = f"https://{b['domain']}"
    urls = [site + "/"]
    ACC = {"auto": "#7CC4FF", "agents": "#6FE3B4", "content": "#FFB27C", "biz": "#C4B5FF"}
    NODE = {"trigger": "Trigger", "ai": "AI step", "action": "Action", "check": "You check"}
    for p in cfg.PRODUCTS:
        price, mrp = E.money(cfg, p["price"]), E.money(cfg, p["mrp"])
        save = round(100 * (1 - p["price"] / p["mrp"]))
        title = f"{p['name']} — {cfg.CATEGORIES[p['cat']]} | Digital Vault Pakistan"
        meta = f"{p['tagline']} Tools, step-by-step build, copy-paste prompt and checks. {price}, instant delivery in Pakistan."
        faq = [("Do I need coding?", "No. Every step uses no-code tools and is explained from zero."),
               ("What format is it?", f"{E.FMT.get(p['fmt'], p['fmt'])}" + (" plus a PDF blueprint." if p["fmt"] == "xlsx" else ".")),
               ("How do I receive it?", "Order on WhatsApp, pay by bank transfer, JazzCash or Easypaisa, and we send your download link."),
               ("What if it doesn't open?", "Message us within 7 days and we'll fix or replace the file.")]
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "Product", "name": p["name"], "description": meta, "image": f"{site}/{img(p)}", "sku": f"DV-{p['id']:02d}", "brand": {"@type": "Brand", "name": "Digital Vault"},
             "offers": {"@type": "Offer", "price": p["price"], "priceCurrency": "PKR", "availability": "https://schema.org/InStock", "url": f"{site}/products/{p['slug']}.html"}},
            {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": site + "/"},
                                                             {"@type": "ListItem", "position": 2, "name": cfg.CATEGORIES[p["cat"]], "item": site + "/#products"},
                                                             {"@type": "ListItem", "position": 3, "name": p["name"]}]},
            {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
        flow = "".join((f'<div class="pv-wire" aria-hidden="true"></div>' if j else "") + f'<div class="pv-node{" hot" if k == "ai" else ""}"><small>{NODE.get(k, k)}</small><b>{escape(t)}</b></div>' for j, (k, t) in enumerate(p["flow"]))
        rel = [x for x in cfg.PRODUCTS if x["cat"] == p["cat"] and x["slug"] != p["slug"]][:3]
        relh = "".join(f'<a class="pv-rel reveal" href="{x["slug"]}.html"><img src="../{img(x)}" alt="{escape(x["name"])}" loading="lazy" width="640" height="360"><b>{escape(x["name"])}</b><span>{E.money(cfg, x["price"])}</span></a>' for x in rel)
        faqh = "".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in faq)
        logo = f'<a class="logo" href="../index.html"><span>{escape(b["wordmark"])}</span></a>'
        html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(meta)}"><link rel="canonical" href="{site}/products/{p['slug']}.html">
<meta property="og:type" content="product"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(meta)}"><meta property="og:image" content="{site}/{img(p)}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0C0F14"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
{E.fonts_link(b)}<link rel="stylesheet" href="../assets/style.css"><link rel="stylesheet" href="../assets/product.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body style="--acc:{ACC[p["cat"]]}">
<header class="nav"><div class="wrap nav-in">{logo}
<nav><a href="../index.html#products">Products</a><a href="../index.html#bundle">Full Vault</a><a href="../index.html#faq">FAQ</a></nav>
<a class="btn wa" href="{wa(p["name"], price)}" target="_blank" rel="noopener">Order · {price}</a></div></header>
<main><section class="pv-hero"><div class="wrap">
<nav class="pv-crumb" aria-label="Breadcrumb"><a href="../index.html">Home</a><span>/</span><a href="../index.html#products">{escape(cfg.CATEGORIES[p["cat"]])}</a><span>/</span><b>{escape(p["name"])}</b></nav>
<div class="pv-top"><div class="pv-media fade"><img class="pv-cover" src="../{img(p)}" alt="{escape(p["name"])} — product cover" width="640" height="360">
<div class="pv-flow"><span class="pv-label">How it runs</span><div class="pv-nodes">{flow}</div></div></div>
<aside class="pv-buy fade d2"><span class="pv-cat"><i></i>{escape(cfg.CATEGORIES[p["cat"]])} · DV-{p["id"]:02d}</span>{f'<span class="pv-badge">{escape(p["badge"])}</span>' if p.get("badge") else ""}
<h1 class="pv-split">{escape(p["name"])}</h1><p class="pv-lead">{escape(p["tagline"])}</p>
<div class="pv-price"><b>{price}</b><s>{mrp}</s><em>Save {save}%</em></div>
<ul class="pv-facts"><li><small>Format</small>{escape(E.FMT.get(p["fmt"], p["fmt"]))}</li><li><small>Delivery</small>Instant, on WhatsApp</li><li><small>Coding</small>None needed</li><li><small>Payment</small>JazzCash · Easypaisa · Bank</li></ul>
<a class="btn btn-lg wa pv-cta" href="{wa(p["name"], price)}" target="_blank" rel="noopener">Order on WhatsApp · {price}</a>
<a class="pv-up" href="../index.html#bundle"><b>Or unlock all 25 for {E.money(cfg, cfg.BUNDLE["price"])}</b><span>The Full Vault — save {E.money(cfg, cfg.BUNDLE["mrp"] - cfg.BUNDLE["price"])}</span></a>
<ul class="pv-trust"><li>✓ 7-day file guarantee</li><li>✓ Free updates</li><li>✓ Human-checked AI, no fake claims</li></ul></aside></div></div></section>
<section class="wrap sec pv-two"><div class="pv-box reveal"><span class="eyebrow">What you get</span><h2>Outcomes</h2><ul class="pv-list">{"".join(f"<li>{escape(o)}</li>" for o in p["outcomes"])}</ul>
<h3>Included</h3><ul class="pv-list">{"".join(f"<li>{escape(o)}</li>" for o in p["includes"])}</ul></div>
<div class="pv-box reveal"><span class="eyebrow">Tools</span><h2>What you need</h2><ul class="pv-list">{"".join(f"<li>{escape(t)}</li>" for t in p["tools"])}</ul>
<h3>Build steps (preview)</h3><ol class="pv-steps">{"".join(f"<li>{escape(s)}</li>" for s in p["steps"][:3])}<li class="pv-more">+ {len(p["steps"]) - 3} more steps, the full prompt and the checklist in the file</li></ol></div></section>
<section class="wrap sec"><div class="pv-checks reveal"><span class="eyebrow">Quality checks</span><h2>Built-in human checks</h2><ul>{"".join(f"<li>{escape(c)}</li>" for c in p["checks"])}</ul></div></section>
<section class="wrap sec"><div class="head reveal"><span class="eyebrow">FAQ</span><h2>Good to know</h2></div><div class="faq">{faqh}</div></section>
<section class="wrap sec"><div class="head reveal"><span class="eyebrow">Related</span><h2>More from {escape(cfg.CATEGORIES[p["cat"]])}</h2></div><div class="pv-rels">{relh}</div></section>
<section class="wrap sec"><div class="pv-final reveal"><h2>Unlock it today.</h2><p>{escape(p["tagline"])}</p><a class="btn btn-lg wa" href="{wa(p["name"], price)}" target="_blank" rel="noopener">Order on WhatsApp · {price}</a></div></section></main>
<div class="pv-sticky"><span><b>{escape(p["name"])}</b>{price}</span><a class="btn wa" href="{wa(p["name"], price)}" target="_blank" rel="noopener">Order</a></div>
<footer><div class="wrap foot">{logo}<p>{escape(b["tagline"])} · {escape(b["contact_line"])}</p></div></footer>
<script src="../assets/product.js" defer></script></body></html>'''
        open(os.path.join(out, "products", f"{p['slug']}.html"), "w", encoding="utf-8").write(html)
        urls.append(f"{site}/products/{p['slug']}.html")
    open(os.path.join(out, "assets", "product.css"), "w").write(PDP_CSS)
    open(os.path.join(out, "assets", "product.js"), "w").write(PDP_JS)
    open(os.path.join(out, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                                     + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(out, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {site}/sitemap.xml\n")


PDP_CSS = """
html,body{overflow-x:clip}body{padding-bottom:0}
.pv-hero{padding:26px 0 40px;background-color:#0C0F14;background-image:linear-gradient(rgba(255,255,255,.03) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.03) 1px,transparent 1px);background-size:64px 64px;position:relative}
.pv-hero::before{content:"";position:absolute;right:-10%;top:-30%;width:60%;height:100%;background:radial-gradient(circle,rgba(255,255,255,.08),transparent 60%);pointer-events:none}
.pv-crumb{display:flex;gap:8px;flex-wrap:wrap;font-size:13px;color:#8D96A5;margin-bottom:18px}.pv-crumb a:hover{color:#fff}.pv-crumb b{color:#fff;font-weight:600}
.pv-top{display:grid;grid-template-columns:1.12fr 1fr;gap:32px;align-items:start;position:relative}
.pv-media{display:grid;gap:14px}.pv-cover{width:100%;height:auto;border-radius:18px;border:1px solid #262E3A;display:block;box-shadow:0 50px 100px -40px rgba(0,0,0,.95);transition:transform .6s cubic-bezier(.2,.8,.2,1)}
.pv-flow{background:#141921;border:1px solid #262E3A;border-radius:18px;padding:18px}.pv-label{font-family:'Space Mono',monospace;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#8D96A5}
.pv-nodes{display:flex;align-items:stretch;margin-top:12px}.pv-node{flex:1;background:#1B212B;border:1px solid #262E3A;border-radius:12px;padding:12px 14px;opacity:0;transform:translateY(10px);transition:opacity .6s,transform .6s cubic-bezier(.2,.8,.2,1)}
.pv-node.in{opacity:1;transform:none}.pv-node small{display:block;font-family:'Space Mono',monospace;font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--acc)}.pv-node b{display:block;color:#fff;font-size:14.5px;margin-top:4px;line-height:1.3}
.pv-node.hot{background:#fff;border-color:#fff}.pv-node.hot small{color:#0C0F14}.pv-node.hot b{color:#0C0F14}
.pv-wire{flex:none;width:22px;align-self:center;height:2px;background:linear-gradient(90deg,#fff,#262E3A);position:relative;overflow:hidden}
.pv-wire::after{content:"";position:absolute;top:0;left:-8px;width:8px;height:2px;background:var(--acc);animation:pvw 1.8s linear infinite}@keyframes pvw{to{left:22px}}
.pv-buy{background:#141921;border:1px solid #262E3A;border-radius:22px;padding:26px;position:sticky;top:84px}
.pv-cat{display:inline-flex;align-items:center;gap:8px;font-size:13px;color:#C9CFD8;border:1px solid #262E3A;border-radius:999px;padding:5px 12px}.pv-cat i{width:8px;height:8px;border-radius:50%;background:var(--acc);box-shadow:0 0 10px var(--acc)}
.pv-badge{display:inline-block;margin-left:8px;background:#fff;color:#0C0F14;border-radius:999px;padding:4px 11px;font-size:12.5px;font-weight:700}
.pv-buy h1{font-size:clamp(36px,4.4vw,54px);margin:16px 0 10px;color:#fff}.pv-lead{color:#C9CFD8;font-size:17.5px}
.pv-price{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 12px;margin:20px 0 16px}.pv-price>*{white-space:nowrap}.pv-price b{font-family:Anton,Impact,sans-serif;font-weight:400;font-size:46px;color:#fff;letter-spacing:.02em}.pv-price s{color:#5E6776}
.pv-price em{font-style:normal;font-size:13px;font-weight:700;background:#fff;color:#0C0F14;border-radius:999px;padding:3px 10px}
.pv-facts{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:18px}.pv-facts li{background:#1B212B;border:1px solid #262E3A;border-radius:12px;padding:10px 12px;font-size:14px;color:#fff}
.pv-facts small{display:block;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#8D96A5;margin-bottom:2px}
.pv-cta{width:100%}.pv-up{display:block;margin-top:12px;border:1px dashed #3A4350;border-radius:14px;padding:12px 14px;transition:border-color .3s,background .3s}.pv-up:hover{border-color:#fff;background:#1B212B}
.pv-up b{display:block;color:#fff;font-size:15px}.pv-up span{font-size:13px;color:#8D96A5}
.pv-trust{list-style:none;margin-top:14px;display:grid;gap:5px;color:#C9CFD8;font-size:14px}
.pv-two{display:grid;grid-template-columns:1fr 1fr;gap:20px}.pv-box{background:#141921;border:1px solid #262E3A;border-radius:22px;padding:28px}.pv-box h2{font-size:34px;margin-bottom:12px}.pv-box h3{font-size:22px;margin:20px 0 8px}
.pv-list{padding-left:20px;line-height:1.75;color:#C9CFD8}.pv-steps{padding-left:22px;line-height:1.6;color:#C9CFD8}.pv-steps li{margin:6px 0}.pv-more{list-style:none;margin-left:-22px!important;color:#fff;font-weight:700}
.pv-checks{background:#fff;color:#0C0F14;border-radius:24px;padding:34px}.pv-checks .eyebrow{color:#5E6776}.pv-checks h2{color:#0C0F14;font-size:clamp(30px,4vw,46px)}
.pv-checks ul{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:18px}.pv-checks li{border:1px solid #DDE1E7;border-radius:14px;padding:16px;font-weight:600}.pv-checks li::before{content:"✓";display:block;font-family:Anton,sans-serif;font-size:24px;margin-bottom:6px}
.pv-rels{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.pv-rel{display:flex;flex-direction:column;gap:6px;background:#141921;border:1px solid #262E3A;border-radius:18px;padding:10px 10px 14px;transition:transform .45s cubic-bezier(.2,.8,.2,1),border-color .45s}
.pv-rel:hover{transform:translateY(-6px);border-color:#465060}.pv-rel img{width:100%;height:auto;border-radius:12px}.pv-rel b{color:#fff;padding:0 4px}.pv-rel span{font-family:Anton,sans-serif;color:#C9CFD8;padding:0 4px;letter-spacing:.03em}
.pv-final{text-align:center;background:#141921;border:1px solid #262E3A;border-radius:26px;padding:56px 24px;position:relative;overflow:hidden}.pv-final h2{font-size:clamp(40px,6vw,72px)}.pv-final p{color:#C9CFD8;margin:10px auto 22px;max-width:560px}
.pv-final::before{content:"";position:absolute;left:50%;top:50%;width:620px;height:620px;margin:-310px 0 0 -310px;border-radius:50%;border:1px dashed rgba(255,255,255,.12);animation:spin 90s linear infinite;pointer-events:none}
.pv-sticky{position:fixed;left:10px;right:10px;bottom:10px;display:none;align-items:center;justify-content:space-between;gap:10px;background:rgba(20,25,33,.96);backdrop-filter:blur(10px);border:1px solid #262E3A;color:#fff;border-radius:16px;padding:10px 10px 10px 16px;z-index:50;font-size:14px;transform:translateY(130%);transition:transform .4s cubic-bezier(.2,.8,.2,1)}
.pv-sticky.show{transform:none}.pv-sticky span{display:flex;flex-direction:column;line-height:1.25;min-width:0}.pv-sticky b{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:62vw}
.w{display:inline-block;opacity:0;transform:translateY(.5em);transition:opacity .6s,transform .6s cubic-bezier(.2,.8,.2,1)}.w.in{opacity:1;transform:none}
@media(max-width:900px){.pv-top,.pv-two{grid-template-columns:1fr}.pv-media{display:contents}.pv-cover{order:1}.pv-buy{order:2;position:static}.pv-flow{order:3}
.pv-nodes{flex-direction:column}.pv-wire{width:2px;height:16px;margin:0 auto;background:linear-gradient(#fff,#262E3A)}.pv-wire::after{display:none}
.pv-checks ul,.pv-rels{grid-template-columns:1fr}.pv-sticky{display:flex}body{padding-bottom:78px}.nav .btn{display:none}}
@media (prefers-reduced-motion:reduce){.pv-node,.w{opacity:1;transform:none;transition:none}.pv-wire::after,.pv-final::before{animation:none}}
"""

PDP_JS = r"""
(function(){
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const bar = document.createElement('div'); bar.className = 'dv-progress'; document.body.appendChild(bar);
  const st = document.querySelector('.pv-sticky'), buy = document.querySelector('.pv-cta');
  const onS = () => { const h = document.documentElement; bar.style.transform = 'scaleX(' + (h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight)) + ')';
    if (st && buy) st.classList.toggle('show', buy.getBoundingClientRect().bottom < 0); };
  addEventListener('scroll', onS, { passive: true }); onS();
  document.querySelectorAll('.pv-split, .sec h2').forEach(el => { el.innerHTML = el.textContent.trim().split(/\s+/).map((w, i) => '<span class="w" style="transition-delay:' + i * 60 + 'ms">' + w.replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c])) + '</span>').join(' '); });
  const show = el => { el.classList.add('in'); el.querySelectorAll('.w').forEach(w => w.classList.add('in')); };
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { show(e.target); io.unobserve(e.target); } }), { threshold: .15 }) : null;
  document.querySelectorAll('.reveal, .pv-split, .sec h2').forEach(el => io ? io.observe(el) : show(el));
  document.querySelectorAll('.pv-node').forEach((n, i) => setTimeout(() => n.classList.add('in'), RM ? 0 : 500 + i * 220));
})();
"""

POSTS = [
    dict(slug="launch", kind="brand", tag="now open", head="Unlock your [[potential.]]", size=104, sub="25 AI automations, agents & workflows. Karachi · instant delivery."),
    dict(slug="lead-flow", kind="flow", cat="auto", tag="automation", head="Every lead, [[followed up.]]", size=100,
         nodes=[("trigger", "New Facebook / website lead"), ("ai", "AI scores need + budget"), ("action", "Sheet row + WhatsApp alert to you")]),
    dict(slug="first-five", kind="list", tag="start here", head="Automate [[these]] first", size=104,
         items=["Typing leads into a sheet", "Answering the same questions", "Sorting your inbox", "Writing captions", "Making monthly reports"]),
    dict(slug="whatsapp-bot", kind="compare", tag="ai agent", head="Your WhatsApp, [[answered.]]", size=100, left="Without", right="With the assistant",
         rows=[("Same questions all day", "Instant answers from your catalogue"), ("Late-night chats missed", "Replies 24/7, hands hot chats to you"), ("Prices typed by hand", "Prices from one doc, always correct")]),
    dict(slug="rule", kind="list", tag="the rule", head="AI drafts. [[You check.]]", size=104,
         items=["Facts match the real product", "Prices match your list", "No fake reviews or urgency", "Customer data stays private", "A person approves what's sent"]),
    dict(slug="full-vault", kind="offer", tag="full vault", head="All 25. [[Rs\u00a07,999.]]", size=110, cta="Order"),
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
    dict(slug="full-vault", kind="offer", tag="full vault", head="25 AI products. [[Rs\u00a07,999.]]", size=100, cta="Order"),
    dict(slug="lead-autopilot", kind="product", product="lead-capture-autopilot", tag="best seller", head="Never lose a lead [[again]]", size=96, cta="Order"),
    dict(slug="whatsapp-assistant", kind="product", product="whatsapp-ai-sales-assistant", tag="ai agent", head="Answer customers [[24/7]]", size=100, cta="Order"),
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
const CUR = `(()=>{const a=()=>{if(document.getElementById('__c'))return;const c=document.createElement('div');c.id='__c';c.style.cssText='position:fixed;z-index:99999;width:22px;height:22px;border-radius:50%;background:rgba(255,255,255,.18);border:2.5px solid #fff;box-shadow:0 0 0 1.5px rgba(0,0,0,.5);pointer-events:none;transform:translate(-50%,-50%)';document.body.appendChild(c);document.addEventListener('mousemove',e=>{c.style.left=e.clientX+'px';c.style.top=e.clientY+'px'})};document.body?a():document.addEventListener('DOMContentLoaded',a)})();`;
const intro = s => `<head><link href="https://fonts.googleapis.com/css2?family=Anton&family=Lexend:wght@400&display=swap" rel="stylesheet"></head><body style="margin:0;height:100vh;display:grid;place-items:center;background:#0C0F14;color:#fff"><div style="text-align:center;animation:i 1.1s ease both"><div style="font-family:Anton;font-size:120px;line-height:1">Digital VAULT.</div><div style="font-family:Lexend;font-size:34px;margin-top:10px">Unlock Your Potential</div><div style="font-family:Lexend;font-size:20px;opacity:.6;margin-top:30px">${s}</div></div><style>@keyframes i{from{opacity:0;transform:translateY(20px)}}</style></body>`;
const w = (p, ms) => p.waitForTimeout(ms);
async function sc(p, t, d = 2000) { await p.evaluate(async ({ t, d }) => { const s = scrollY, e = typeof t === 'number' ? t : document.querySelector(t).getBoundingClientRect().top + scrollY - 80; const t0 = performance.now();
  await new Promise(r => { const f = n => { const k = Math.min(1, (n - t0) / d), q = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; scrollTo(0, s + (e - s) * q); k < 1 ? requestAnimationFrame(f) : r(); }; requestAnimationFrame(f); }); }, { t, d }); }
async function mv(p, s) { const b = await p.locator(s).first().boundingBox(); await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2, { steps: 22 }); }
async function ck(p, s) { await mv(p, s); await w(p, 300); await p.locator(s).first().click(); }
(async () => { const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 1440, height: 900 }, recordVideo: { dir: OUT, size: { width: 1440, height: 900 } } }); await c.addInitScript(CUR); const p = await c.newPage();
  await p.setContent(intro('25 AI automations & workflows · website preview'), { waitUntil: 'networkidle' }); await w(p, 2800);
  await p.goto(BASE, { waitUntil: 'networkidle' }); await p.mouse.move(1000, 420, { steps: 20 }); await w(p, 8000);
  await sc(p, '#how'); await w(p, 2600); await sc(p, '#products'); await w(p, 1500);
  await ck(p, '.chip >> nth=1'); await w(p, 1400); await ck(p, '.chip >> nth=2'); await w(p, 1400); await ck(p, '.chip >> nth=3'); await w(p, 1400); await ck(p, '.chip >> nth=0'); await w(p, 800);
  await sc(p, '#products', 600); await mv(p, '.card >> nth=1'); await w(p, 900); await mv(p, '.card >> nth=2'); await w(p, 900);
  await ck(p, '.card >> nth=1'); await p.waitForLoadState('networkidle'); await w(p, 3400);
  for (const y of [800, 1500, 2300, 3100]) { await sc(p, y, 1500); await w(p, 1300); }
  await p.goBack({ waitUntil: 'networkidle' }); await w(p, 800);
  await sc(p, '#bundle', 2000); await w(p, 2600); await sc(p, '#faq', 1600); await ck(p, '.faq details >> nth=0'); await w(p, 2000);
  const dv = p.video(); await c.close();
  const m = await b.newContext({ ...devices['iPhone 13'], viewport: { width: 390, height: 844 }, recordVideo: { dir: OUT, size: { width: 390, height: 844 } } }); const mp = await m.newPage();
  await mp.goto(BASE, { waitUntil: 'networkidle' }); await w(mp, 2800); for (const y of [800, 1700, 2700]) { await sc(mp, y, 1400); await w(mp, 900); }
  await mp.tap('.card >> nth=1'); await mp.waitForLoadState('networkidle'); await w(mp, 2400); for (const y of [900, 1900]) { await sc(mp, y, 1400); await w(mp, 900); }
  const mvid = mp.video(); await m.close(); await b.close();
  console.log(JSON.stringify({ d: await dv.path(), m: await mvid.path() })); })();
"""
