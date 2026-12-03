"""Setup 21 — Ironloop (Pakistan / local, English content): 25 ready-to-build AI workflows for small businesses,
sellers and freelancers. Concept: nodeflow. Site: hero slider, text + scroll animations, one SEO page per product."""
import json
import os
from html import escape
from urllib.parse import quote
import filegen

WHATSAPP = "92XXXXXXXXXX"  # TODO: owner will share the number — replace here and rebuild

BRAND = dict(
    name="Ironloop", wordmark="ironloop", domain="ironloop.co", market="local", concept="nodeflow",
    extra_fonts=["Manrope:wght@500;600;700;800", "Space Mono:wght@400;700"],
    tagline="Ready-to-build AI workflows for Pakistani businesses",
    promise="25 step-by-step AI workflow blueprints for WhatsApp sales, content, office operations and freelance services — each with the trigger, tools, prompts, build steps and checks.",
    name_story="'Iron' (strong, dependable) + 'loop' (a workflow that runs again and again) — automations built to last.",
    primary="#0B1020", accent="#5B7CFF", highlight="#C6FF3D", green="#25D366", ink="#0B1020", paper="#F5F7FB", soft="#E9EEFF",
    display_font="Manrope", jpeg=True, whatsapp=WHATSAPP, handle="@ironloop.pk",
    support="Questions? Message us on WhatsApp — we reply within working hours.",
    license_note="Personal/business licence: use the workflows in your own business or for your clients. Reselling or sharing the files is not allowed.",
    contact_line="WhatsApp orders · instant delivery",
    banner_line="Build it once. [[Let it run.]]",
    banner_sub="25 AI workflows for WhatsApp, content, office and freelance work",
    banners={"facebook-cover": (1640, 624), "og-image": (1200, 630)},
)

CATEGORIES = {"sales": "Sales & WhatsApp", "content": "Content", "ops": "Office & Ops", "freelance": "Freelance"}
CAT_STYLE = {"sales": ("#0B1020", "#FFFFFF", "#C6FF3D"), "content": ("#0B1020", "#FFFFFF", "#FF7A45"),
             "ops": ("#0B1020", "#FFFFFF", "#5B7CFF"), "freelance": ("#0B1020", "#FFFFFF", "#B48CFF")}

# ---------------------------------------------------------------- workflow data
# Each: slug, name, cat, price, mrp, tagline, flow(3), tools, steps(5), prompt, checks(3), badge?
W = [
    ("whatsapp-order-autopilot", "WhatsApp Order Autopilot", "sales", 2499, 4999, "Turn order messages into confirmed orders and a clean sheet.",
     [("trigger", "New WhatsApp order message"), ("ai", "AI extracts item, size, city"), ("action", "Order row + confirmation reply")],
     ["WhatsApp Business app (labels, quick replies)", "Google Sheets", "Any AI chat assistant", "Optional: Make or Zapier for the automated version"],
     ["Create labels in WhatsApp Business: New order, Confirmed, Dispatched, Delivered, Returned.",
      "Make an Orders sheet: date, name, phone, city, address, item, size/colour, qty, price, COD/advance, status.",
      "Copy each new order chat into the AI prompt below to extract a clean row; paste the row into the sheet.",
      "Send the generated confirmation (items, total, delivery time) and move the chat label to Confirmed.",
      "Once a day, filter the sheet by status to see what needs dispatch, calls or follow-up."],
     "Read this customer chat and return ONE line in this order, separated by | : name | phone | city | full address | item | size/colour | qty | price each | payment (COD/advance) | missing info. If something is missing write MISSING. Chat: [paste]",
     ["Every row has phone + full address before dispatch", "Price matches your current price list", "Customer confirmed in writing"], "Best seller"),
    ("cod-confirmation-flow", "COD Confirmation Flow", "sales", 1999, 3999, "Confirm cash-on-delivery orders before you ship.",
     [("trigger", "Order marked COD"), ("ai", "AI writes polite confirm message"), ("check", "Customer replies YES → dispatch")],
     ["WhatsApp Business", "Google Sheets", "AI chat assistant"],
     ["Add a 'Confirm status' column to your order sheet: Pending, Confirmed, No reply, Cancelled.",
      "Use the prompt to write a short confirmation in English and Roman Urdu with total, address and delivery window.",
      "Send it as a quick reply; ask the customer to reply YES to confirm.",
      "Dispatch only Confirmed orders; send one reminder after 12 hours to No reply orders.",
      "Track the confirmation rate weekly; fix the step where most orders drop."],
     "Write a short, polite WhatsApp message (max 60 words) in English and a Roman Urdu version confirming this COD order: [items], total [amount], address [address], delivery in [days]. Ask them to reply YES to confirm or NO to cancel.",
     ["No dispatch without written YES", "Address re-read back to the customer", "Cancelled orders marked the same day"], "Popular"),
    ("abandoned-chat-followup", "Abandoned Chat Follow-up", "sales", 1499, 2999, "Win back customers who asked the price and went quiet.",
     [("trigger", "Price asked, no order in 24h"), ("ai", "AI drafts helpful follow-up"), ("action", "One follow-up, then stop")],
     ["WhatsApp Business labels", "AI chat assistant", "Google Sheets (optional)"],
     ["Label every price-enquiry chat 'Enquiry'.", "Each evening, open Enquiry chats older than 24 hours.",
      "Use the prompt to write ONE helpful follow-up (answer a likely question: size, delivery time, COD).",
      "Send once. If no reply in 3 days, remove the label — no repeated messages.", "Record replies and orders to see which follow-up works."],
     "A customer asked about [product] at [price] yesterday and didn't reply. Write ONE friendly WhatsApp follow-up under 40 words that answers a likely question about [size/delivery/COD]. No pressure, no fake urgency.",
     ["Only one follow-up per enquiry", "No fake 'last pieces' claims", "Stop if the customer says no"], None),
    ("ai-product-description-engine", "AI Product Description Engine", "sales", 1999, 3999, "Daraz, Shopify and Instagram descriptions from one product sheet.",
     [("trigger", "New product row in sheet"), ("ai", "AI writes 3 platform versions"), ("check", "You verify facts → publish")],
     ["Google Sheets", "AI chat assistant", "Your store / marketplace"],
     ["Make a Products sheet: name, material, size, colours, care, price, what's in the box, who it's for.",
      "Run the prompt for each row to get a marketplace description, a store description and an Instagram caption.",
      "Check every fact against the real product — remove anything you can't confirm.",
      "Paste into each platform; keep the final text in the sheet.", "Reuse the sheet for price updates and seasonal edits."],
     "Using ONLY these facts: [paste row], write (1) a marketplace description with 5 bullet points, (2) a 120-word store description, (3) an Instagram caption with 5 hashtags. Do not invent features, materials or claims.",
     ["Every feature exists on the real product", "Sizes and colours match stock", "No medical or guaranteed-result claims"], None),
    ("customer-faq-bot-script", "Customer FAQ Reply Kit", "sales", 1499, 2999, "Quick replies for the 20 questions customers always ask.",
     [("trigger", "Repeated customer question"), ("ai", "AI writes clear answer set"), ("action", "Saved as WhatsApp quick replies")],
     ["WhatsApp Business quick replies", "AI chat assistant"],
     ["Scroll your last 100 chats and list the 20 questions you answer most.", "Run the prompt to get short answers in English + Roman Urdu.",
      "Edit for your real policies (delivery, exchange, COD, sizes).", "Save each as a quick reply with a /shortcut (e.g. /delivery).",
      "Review the list monthly and add new questions."],
     "Write short WhatsApp answers (max 45 words each) in English and Roman Urdu for these customer questions: [list]. Our policies: [delivery, exchange, payment]. Be friendly and clear; don't promise anything not in the policies.",
     ["Answers match your real policies", "Shortcuts are easy to remember", "No promises you can't keep"], None),
    ("review-request-flow", "Honest Review Request Flow", "sales", 1499, 2999, "Ask real customers for feedback at the right time.",
     [("trigger", "Order delivered + 3 days"), ("ai", "AI drafts a short ask"), ("action", "Feedback saved to sheet")],
     ["WhatsApp Business", "Google Sheets / Google Forms"],
     ["Add a 'Delivered on' date to your order sheet.", "Three days later, send the request message from the prompt.",
      "Collect answers in a simple Google Form (rating, comment, permission to share).",
      "Share only feedback where the customer gave permission — never edit or invent reviews.", "Use complaints to fix products and replies."],
     "Write a short WhatsApp message (max 50 words) asking a customer who received [product] 3 days ago for honest feedback via this form: [link]. Thank them; no incentives for positive reviews.",
     ["Only real customers, real words", "Permission before sharing", "No rewards for positive-only reviews"], None),
    ("lead-qualifier-sheet", "Lead Qualifier Workflow", "sales", 1999, 3999, "Score incoming leads and reply to the best ones first.",
     [("trigger", "New lead from ad / DM"), ("ai", "AI summarises need + budget"), ("action", "Score A/B/C → priority reply")],
     ["Google Sheets", "AI chat assistant", "Meta lead form / Instagram DMs"],
     ["Make a Leads sheet: date, name, source, need, budget, timeline, score, next step.",
      "Paste each lead's message into the prompt to fill need, budget and timeline.", "Score: A = clear need + budget, B = need only, C = browsing.",
      "Reply to A leads within the hour; B leads the same day; C leads with a helpful resource.", "Weekly: count A/B/C by source to see which ads bring real buyers."],
     "From this message, extract: need | budget (or 'unknown') | timeline | best next question to ask. Message: [paste]",
     ["Every lead gets a reply", "Scores based on what they said, not guesses", "Source recorded for each lead"], None),
    ("instagram-content-calendar", "Instagram Content Engine", "content", 2499, 4999, "A month of post ideas, captions and hooks in one sitting.",
     [("trigger", "Monthly planning day"), ("ai", "AI drafts 30 ideas + captions"), ("action", "Calendar sheet ready")],
     ["Google Sheets", "AI chat assistant", "Canva or any design tool"],
     ["Write your brand basics: what you sell, who buys, 3 content pillars, tone.", "Run the prompt to get 30 post ideas mixed across pillars and formats.",
      "Pick 12–16 you can actually make; add dates in the calendar sheet.", "Batch-create visuals in one afternoon; schedule posts.",
      "After 30 days, mark the top 5 posts by saves/shares and repeat their formats."],
     "Brand: [basics]. Pillars: [3]. Give 30 Instagram post ideas as a table: day | pillar | format (reel/carousel/static) | hook (max 10 words) | caption (max 60 words) | CTA. Avoid fake claims and income promises.",
     ["Posts match what you really sell", "Hooks are honest, not clickbait", "Plan fits your real time"], "Popular"),
    ("reel-script-generator", "Reel Script Workflow", "content", 1999, 3999, "Hook, scenes and on-screen text for 30-second reels.",
     [("trigger", "Product or topic idea"), ("ai", "AI writes 3 script options"), ("action", "Shot list + captions")],
     ["AI chat assistant", "Phone camera", "CapCut or similar editor"],
     ["Pick one product or one customer question.", "Run the prompt for 3 script options (hook, 4–5 scenes, on-screen text, CTA).",
      "Choose one; turn scenes into a shot list you can film in 20 minutes.", "Film, edit, add captions; post at your best time.",
      "Track 3-second views and completion; rewrite the hook if people drop early."],
     "Write 3 options for a 30-second reel about [topic/product] for [audience]. Each: hook (first 2 seconds), 5 scenes with what to film, on-screen text, voiceover line, CTA. Keep claims factual.",
     ["Hook appears in the first 2 seconds", "Every scene can be filmed with a phone", "Captions on for silent viewing"], None),
    ("blog-to-social-repurposer", "Blog-to-Social Repurposer", "content", 1499, 2999, "One article becomes 10 posts across platforms.",
     [("trigger", "New blog / long post"), ("ai", "AI cuts into 10 pieces"), ("action", "LinkedIn, X, IG, WhatsApp status")],
     ["AI chat assistant", "Google Docs"],
     ["Paste a long piece you wrote (blog, newsletter, talk notes).", "Run the prompt to get 10 platform-specific pieces.",
      "Edit each in your voice; check every number is from the original.", "Schedule across 2 weeks.", "Link back to the original where possible."],
     "Turn this article into: 3 LinkedIn posts, 3 X posts, 2 Instagram carousel outlines (6 slides), 2 WhatsApp status lines. Use only facts from the article. Article: [paste]",
     ["No new facts added", "Each piece stands alone", "Credit sources from the original"], None),
    ("ad-copy-variations", "Meta Ad Copy Lab", "content", 1999, 3999, "Ten honest ad angles to test — without policy trouble.",
     [("trigger", "Product + offer"), ("ai", "AI writes 10 angles"), ("check", "Policy + claims check")],
     ["AI chat assistant", "Meta Ads Manager"],
     ["Write the offer facts: product, price, delivery, who it's for, proof you really have.", "Run the prompt for 10 angles (problem, benefit, use-case, objection...).",
      "Remove anything you can't prove; check Meta's advertising standards.", "Test 3–4 angles with the same image and budget.", "Keep winners; write new angles from what worked."],
     "Product facts: [facts]. Write 10 Facebook/Instagram ad variations, each: angle name | primary text (max 125 chars) | headline (max 40 chars). No income claims, no before/after, no 'guaranteed', no personal attributes ('are you overweight?').",
     ["Every claim provable", "No personal-attribute targeting language", "One variable changed per test"], None),
    ("youtube-video-outline", "YouTube Video Planner", "content", 1499, 2999, "Title, outline, chapters and description for each video.",
     [("trigger", "Video topic"), ("ai", "AI drafts outline + chapters"), ("action", "Description + thumbnail text")],
     ["AI chat assistant", "YouTube Studio"],
     ["Pick a topic your audience searches for.", "Run the prompt for 5 titles, an outline, chapters and a description.",
      "Record from the outline; adjust chapters to real timestamps.", "Write thumbnail text (max 4 words) that matches the video honestly.",
      "Check retention after 7 days and fix the weakest section next time."],
     "Topic: [topic]. Audience: [audience]. Give 5 honest titles, an outline (intro, 4–6 sections, outro), chapter names, a 150-word description and 3 thumbnail text options (max 4 words).",
     ["Title matches the content", "Chapters match real timestamps", "No misleading thumbnails"], None),
    ("email-newsletter-builder", "Newsletter in 30 Minutes", "content", 1499, 2999, "Weekly customer email from your notes and updates.",
     [("trigger", "Weekly notes"), ("ai", "AI drafts newsletter"), ("action", "Send to opted-in list")],
     ["Any email tool (Mailchimp, Brevo, etc.)", "AI chat assistant"],
     ["Keep a running note of updates, tips, new stock and customer questions.", "Run the prompt to turn notes into a short newsletter.",
      "Edit, add one image and one clear link.", "Send only to people who opted in; include unsubscribe.", "Track clicks; keep the sections people click."],
     "Turn these notes into a short email newsletter (max 250 words): subject line, preview text, 3 short sections, one CTA. Notes: [paste]. Friendly and factual.",
     ["Only opted-in subscribers", "Unsubscribe link present", "One clear CTA"], None),
    ("invoice-and-receipt-flow", "Invoice & Receipt Flow", "ops", 1999, 3999, "Professional invoices from your order sheet in minutes.",
     [("trigger", "Order confirmed"), ("ai", "Template fills details"), ("action", "PDF invoice sent")],
     ["Google Sheets", "Google Docs template (or the included Excel)", "WhatsApp / email"],
     ["Use the included invoice workbook: fill client, items, qty and rates.", "Totals, tax line and invoice numbers calculate automatically.",
      "Export as PDF and send with a short message.", "Mark paid/unpaid; follow up on unpaid after due date.", "Monthly: total invoiced vs received."],
     "Write a polite payment reminder (max 50 words) for invoice [number] of [amount] due on [date]. Friendly, clear, include payment details: [details].",
     ["Invoice numbers never repeat", "Totals checked before sending", "Payment status updated"], None),
    ("meeting-notes-to-tasks", "Meeting Notes → Tasks", "ops", 1499, 2999, "Turn messy notes or voice memos into owners and deadlines.",
     [("trigger", "Meeting ends"), ("ai", "AI extracts decisions + tasks"), ("action", "Task list shared")],
     ["AI chat assistant", "Phone voice recorder / transcript", "Google Sheets or Trello"],
     ["Record (with permission) or write quick notes during the meeting.", "Paste notes or transcript into the prompt.",
      "Review the extracted decisions and tasks; fix owners and dates.", "Share the list in your team group within the hour.", "Review open tasks at the next meeting."],
     "From these meeting notes, list: decisions made | tasks (task, owner, deadline) | open questions. If an owner or deadline isn't stated, write 'TBD'. Notes: [paste]",
     ["Everyone agreed to recording", "TBD items assigned before sharing", "Tasks have one owner each"], None),
    ("hiring-screening-workflow", "Hiring Screening Workflow", "ops", 1999, 3999, "Job post, screening questions and a fair shortlist sheet.",
     [("trigger", "Open role"), ("ai", "AI drafts post + questions"), ("check", "Human shortlist with scores")],
     ["AI chat assistant", "Google Forms + Sheets"],
     ["Write the real job: tasks, hours, pay range, location.", "Run the prompt for a clear job post and 6 screening questions.",
      "Collect applications through a Google Form.", "Score answers with the same rubric for everyone — a person decides, not the AI.",
      "Reply to every applicant, including a polite no."],
     "Write a job post for [role] (tasks, hours, pay range, location) and 6 practical screening questions with what a good answer includes. Avoid questions about age, religion, marital status or other personal attributes.",
     ["Same rubric for all applicants", "A person makes every decision", "No personal-attribute questions"], None),
    ("inventory-reorder-alerts", "Inventory Reorder Alerts", "ops", 1999, 3999, "Know what to reorder before you run out.",
     [("trigger", "Daily stock update"), ("ai", "Sheet formula checks levels"), ("action", "Reorder list")],
     ["The included Excel / Google Sheets workbook"],
     ["List every item: SKU, name, stock, average daily sales, supplier lead time.", "Reorder point calculates: daily sales × lead days + safety stock.",
      "Items below their reorder point turn red with 'REORDER'.", "Each morning, update stock and send the reorder list to your supplier.",
      "Monthly: adjust daily sales from real numbers."],
     "Write a short supplier WhatsApp message listing these items to reorder with quantities: [list]. Ask for confirmation and delivery date.",
     ["Stock updated daily", "Lead times are real", "Safety stock reviewed monthly"], "Excel"),
    ("expense-tracker-ai", "Expense Tracker + AI Summary", "ops", 1499, 2999, "Track spending and get a plain-English monthly summary.",
     [("trigger", "Receipt / payment"), ("ai", "Sheet totals by category"), ("action", "AI monthly summary")],
     ["The included workbook", "AI chat assistant"],
     ["Log each expense: date, category, amount, method, note.", "Category totals and month totals update automatically.",
      "At month end, paste the summary table into the prompt.", "Read the summary; pick one cost to cut.", "Compare month to month."],
     "Here is my monthly expense summary by category: [paste]. In plain English: top 3 costs, anything unusual vs last month [paste], and 3 practical ways to reduce spending. Don't invent numbers.",
     ["Every expense logged", "Categories consistent", "Summary uses only real numbers"], "Excel"),
    ("sop-writer-workflow", "SOP Writer Workflow", "ops", 1499, 2999, "Turn 'how we do it' into clear step-by-step SOPs.",
     [("trigger", "Recorded walkthrough"), ("ai", "AI drafts SOP"), ("check", "Team tests + approves")],
     ["Phone voice note / screen recording", "AI chat assistant", "Included Word SOP template"],
     ["Record yourself explaining a task while doing it.", "Paste the transcript into the prompt.",
      "Put the result into the SOP template; add screenshots.", "Ask a team member to follow it once and note where they got stuck.", "Fix and mark the SOP approved with a date."],
     "Turn this walkthrough into an SOP: purpose, when to use, tools, numbered steps (one action each), checks, common mistakes. Transcript: [paste]",
     ["One action per step", "Tested by someone else", "Owner + review date written"], None),
    ("ai-workflow-audit", "AI Workflow Audit Sheet", "ops", 1999, 3999, "Find the 5 tasks worth automating first.",
     [("trigger", "List weekly tasks"), ("ai", "Sheet scores time × repeat"), ("action", "Top-5 automation plan")],
     ["The included workbook"],
     ["List every repeated task: minutes each time, times per week, error-prone (Yes/No).", "Hours per month and priority score calculate automatically.",
      "Sort by score; pick the top 5.", "Match each to a workflow in this kit.", "Re-measure after 30 days."],
     "For this task: [task], suggest a simple workflow: trigger, AI step, action, check. Use free or low-cost tools. Be realistic about what still needs a person.",
     ["Real minutes, not guesses", "A person checks AI output", "Re-measure after 30 days"], "Excel"),
    ("freelance-proposal-writer", "Freelance Proposal Writer", "freelance", 1999, 3999, "Tailored proposals for Upwork and Fiverr jobs — fast.",
     [("trigger", "New job post"), ("ai", "AI drafts tailored proposal"), ("check", "You personalise + send")],
     ["AI chat assistant", "Your portfolio links"],
     ["Keep a profile block: skills, 3 best projects, process, availability.", "Paste the job post + profile block into the prompt.",
      "Edit the draft: add one detail only you would know about the job.", "Send with one relevant sample.", "Track proposals sent vs replies in the sheet."],
     "Job post: [paste]. My profile: [block]. Write a proposal under 150 words: first line about their specific need, how I'd do it (3 steps), one relevant project, a question. No fake experience or reviews.",
     ["Only real experience mentioned", "First line about THEIR job", "One question to start a conversation"], "Popular"),
    ("client-onboarding-flow", "Client Onboarding Flow", "freelance", 1499, 2999, "Welcome message, brief form and kickoff checklist.",
     [("trigger", "Client pays deposit"), ("ai", "AI drafts welcome + brief"), ("action", "Kickoff checklist")],
     ["Google Forms", "AI chat assistant", "Google Drive folder"],
     ["Create a project folder per client.", "Send the welcome message (from the prompt) with the brief form.",
      "Review answers; ask missing questions in one message.", "Share timeline, milestones and how revisions work.", "Book the kickoff call."],
     "Write a welcome message for a new [service] client: thanks, what happens next (3 steps), link to brief form [link], timeline, how to reach me. Max 120 words.",
     ["Deposit received before work", "Brief complete before start", "Revisions explained in writing"], None),
    ("client-reporting-automation", "Client Report Builder", "freelance", 1499, 2999, "Monthly client reports written from your numbers.",
     [("trigger", "Month end"), ("ai", "AI writes report from metrics"), ("action", "PDF report sent")],
     ["Google Sheets", "AI chat assistant", "Google Docs"],
     ["Collect the month's real numbers in a sheet (posts, reach, leads, tasks done).", "Paste the table and notes into the prompt.",
      "Check every number in the draft against the sheet.", "Add next month's plan and send as PDF.", "Keep reports in the client folder."],
     "Write a monthly client report from these numbers: [table] and notes: [notes]. Sections: summary, what we did, results (only these numbers), what we learned, next month's plan. Plain English.",
     ["Numbers copied, not invented", "Bad months reported honestly", "Clear next steps"], None),
    ("service-pricing-calculator", "Service Pricing Calculator", "freelance", 1999, 3999, "Price AI and automation services by real hours and costs.",
     [("trigger", "New quote request"), ("ai", "Sheet calculates margin"), ("action", "RAISE / OK / HEALTHY verdict")],
     ["The included workbook"],
     ["Enter the package: price, build hours, monthly support hours, tool costs.", "Cost, margin and margin % calculate automatically.",
      "Verdict compares margin to your minimum and target.", "Adjust scope or price until OK or HEALTHY.", "Keep each quote for reference."],
     "Write a clear one-page quote for [service] at [price]: scope, what's not included, timeline, payment terms (50% upfront), support period.",
     ["Hourly value set honestly", "Tool costs included", "Scope written before price"], "Excel"),
    ("automation-agency-starter", "AI Automation Service Starter", "freelance", 2999, 5999, "Package, pitch and deliver AI workflows for local businesses.",
     [("trigger", "Pick a niche"), ("ai", "Package 3 workflows"), ("action", "Demo → paid build")],
     ["This kit's workflows", "WhatsApp Business", "Google Workspace / free tools"],
     ["Choose one niche (e.g. clothing stores, clinics, tutors) and list their top 3 repeated tasks.",
      "Package 3 workflows from this kit as a starter offer with a fixed price.", "Build a free demo on your own example data — never on a client's private data without permission.",
      "Pitch with the demo; quote with the pricing calculator.", "Deliver with an SOP and a handover call; offer monthly support."],
     "Write a short WhatsApp pitch to a [niche] owner offering to set up [workflow] for [price]. Explain the benefit in one line, include a demo link, and ask one question. No income or time-saving guarantees.",
     ["Demos use your own data", "No guaranteed-results claims", "Handover SOP for every build"], "Start here"),
]

STEP_NOTE = "> Results depend on your business, data and how consistently you use the workflow. A person should always check AI output before it reaches a customer."


def blueprint(w):
    slug, name, cat, price, mrp, tag, flow, tools, steps, prompt, checks = w[:11]
    nodes = " → ".join(f"**{k.upper()}**: {t}" for k, t in flow)
    return (f"# {name}\n{tag}\n\n## The workflow\n{nodes}\n\n{STEP_NOTE}\n\n## Tools you need\n" + "\n".join(f"- {t}" for t in tools)
            + "\n\n## Build it — step by step\n" + "\n".join(f"{i}. {s}" for i, s in enumerate(steps, 1))
            + f"\n\n## The prompt\nCopy, replace the [brackets], paste into your AI assistant.\n\n> {prompt}\n\n## Quality checks\n" + "\n".join(f"- [ ] {c}" for c in checks)
            + "\n\n## Make it automatic (optional)\nWhen the manual version works for 2 weeks, connect the same steps in an automation tool (Make, Zapier or n8n): the **trigger** becomes a new sheet row, form or message; "
              "the **AI step** becomes an AI module with the prompt above; the **action** writes back to the sheet or sends a draft for you to approve. Keep the human check.\n\n"
              "## Track it\n| Week | Times run | Minutes saved (your estimate) | Errors caught | Notes |\n|---|---|---|---|---|\n| 1 | | | | |\n| 2 | | | | |\n| 3 | | | | |\n| 4 | | | | |\n")


def x_inventory(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Inventory Reorder Alerts", [
        dict(name="Stock", intro="Update 'In stock' daily. Reorder point = daily sales × lead days + safety stock. Example rows are fictional.",
             headers=["SKU", "Item", "In stock", "Avg daily sales", "Lead time (days)", "Safety stock", "Reorder point", "Status", "Suggested order"],
             rows=[["LN-01", "Example: Lawn suit (M)", 14, 2, 5, 4, None, None, None], ["KT-07", "Example: Kurta (L)", 40, 1.5, 7, 5, None, None, None],
                   ["SC-03", "Example: Scarf", 6, 1, 4, 3, None, None, None]], fill_rows=97, widths=[9, 26, 10, 12, 12, 12, 12, 11, 14],
             formulas={"G": '=IF(A{r}="","",ROUNDUP(D{r}*E{r}+F{r},0))', "H": '=IF(A{r}="","",IF(C{r}<=G{r},"REORDER","OK"))',
                       "I": '=IF(A{r}="","",IF(C{r}<=G{r},ROUNDUP(D{r}*30-C{r}+F{r},0),0))'},
             highlight_rules={"H": ("equal", '"REORDER"', "F8D7DA")}),
    ])


def x_expense(path, p, cfg):
    cats = ["Stock", "Delivery", "Ads", "Packaging", "Tools/Subscriptions", "Salaries", "Rent/Utilities", "Other"]
    filegen.xlsx(path, cfg.BRAND, "Expense Tracker", [
        dict(name="Expenses", intro="One row per expense. Example rows are fictional — delete them.", headers=["Date", "Category", "Amount (Rs)", "Method", "Note"],
             rows=[["2026-12-01", "Stock", 45000, "Bank", "Example"], ["2026-12-02", "Ads", 8000, "Card", "Example"], ["2026-12-03", "Delivery", 3200, "Cash", "Example"]],
             fill_rows=297, widths=[12, 20, 14, 10, 30], date_cols=["A"], dropdowns={"B": cats, "D": ["Cash", "Bank", "Card", "JazzCash", "Easypaisa"]},
             money_cols=["C"], money_fmt='"Rs "#,##0'),
        dict(name="Summary", intro="Totals by category (all rows).", headers=["Category", "Total (Rs)", "Share"],
             rows=[[c, f'=SUMIF(Expenses!B:B,"{c}",Expenses!C:C)', None] for c in cats], widths=[20, 14, 10],
             formulas={"C": '=IFERROR(B{r}/SUM($B$5:$B$12),0)'}, pct_cols=["C"], money_cols=["B"], money_fmt='"Rs "#,##0', totals={"B": "sum"}),
    ])


def x_audit(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "AI Workflow Audit", [
        dict(name="Tasks", intro="List repeated tasks. Score = hours per month × (2 if error-prone). Automate the highest scores first. Example rows are fictional.",
             headers=["Task", "Minutes each", "Times per week", "Error-prone?", "Hours / month", "Score", "Matching workflow", "Priority"],
             rows=[["Example: Typing orders from WhatsApp", 4, 60, "Yes", None, None, "WhatsApp Order Autopilot", None],
                   ["Example: Writing product descriptions", 20, 5, "No", None, None, "AI Product Description Engine", None],
                   ["Example: Making invoices", 10, 12, "Yes", None, None, "Invoice & Receipt Flow", None]],
             fill_rows=37, widths=[36, 11, 12, 11, 12, 9, 30, 10], dropdowns={"D": ["Yes", "No"]},
             formulas={"E": '=IF(A{r}="","",ROUND(B{r}*C{r}*4.33/60,1))', "F": '=IF(A{r}="","",ROUND(E{r}*IF(D{r}="Yes",2,1),1))',
                       "H": '=IF(A{r}="","",IF(F{r}>=20,"HIGH",IF(F{r}>=8,"MEDIUM","LOW")))'},
             highlight_rules={"H": ("equal", '"HIGH"', "E6F9C7")}),
    ])


def x_pricing(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Service Pricing Calculator", [
        dict(name="Quotes", intro="One row per package. Example rows are fictional. Verdict compares margin with Settings.",
             headers=["Package", "Price (Rs)", "Build hours", "Support hours / mo", "Months of support", "Hourly value (Rs)", "Tool costs (Rs)", "Total hours", "Cost", "Margin", "Margin %", "Verdict"],
             rows=[["Example: Order autopilot setup", 25000, 8, 1, 1, 1500, 2000] + [None] * 5,
                   ["Example: 3-workflow starter", 60000, 18, 2, 2, 1500, 4000] + [None] * 5,
                   ["Example: Underpriced build", 15000, 12, 2, 1, 1500, 1000] + [None] * 5],
             fill_rows=17, widths=[30, 12, 10, 12, 10, 12, 12, 10, 12, 12, 9, 13],
             formulas={"H": '=IF(A{r}="","",C{r}+D{r}*E{r})', "I": '=IF(A{r}="","",H{r}*F{r}+G{r})', "J": '=IF(A{r}="","",B{r}-I{r})',
                       "K": '=IF(A{r}="","",IFERROR(J{r}/B{r},""))', "L": '=IF(A{r}="","",IF(K{r}<Settings!$B$5,"RAISE PRICE",IF(K{r}<Settings!$B$6,"OK","HEALTHY")))'},
             pct_cols=["K"], money_cols=["B", "F", "G", "I", "J"], money_fmt='"Rs "#,##0', highlight_rules={"L": ("equal", '"RAISE PRICE"', "F8D7DA")}),
        dict(name="Settings", intro="Minimum and target margin.", headers=["Setting", "Value"], rows=[["Minimum margin", 0.2], ["Target margin", 0.4]], widths=[22, 10], pct_cols=["B"]),
    ])


def x_invoice(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Invoice Workbook", [
        dict(name="Invoice", intro="Fill client in Settings and items below. Line totals and the grand total calculate. Export as PDF to send.",
             headers=["#", "Item / service", "Qty", "Rate (Rs)", "Line total (Rs)"],
             rows=[[1, "Example: Lawn suit (M)", 2, 3500, None], [2, "Example: Delivery", 1, 250, None]], fill_rows=13, widths=[5, 40, 8, 12, 15],
             formulas={"E": '=IF(B{r}="","",C{r}*D{r})'}, money_cols=["D", "E"], money_fmt='"Rs "#,##0', totals={"E": "sum"}),
        dict(name="Log", intro="One row per invoice. Status turns red when unpaid past due date.", headers=["Invoice no.", "Client", "Date", "Due", "Amount (Rs)", "Paid?", "Status"],
             rows=[["INV-0001", "Example client", "2026-12-01", "2026-12-08", 7250, "No", None]], fill_rows=49, widths=[12, 24, 12, 12, 13, 8, 12],
             date_cols=["C", "D"], dropdowns={"F": ["Yes", "No"]}, money_cols=["E"], money_fmt='"Rs "#,##0',
             formulas={"G": '=IF(A{r}="","",IF(F{r}="Yes","PAID",IF(TODAY()>D{r},"OVERDUE","OPEN")))'}, highlight_rules={"G": ("equal", '"OVERDUE"', "F8D7DA")}),
    ])


SOP_DOC = """
# SOP template
Fill one per process. Keep steps to one action each.

## Process name
____________________

## Purpose
Why this process exists and what "done" looks like.

## When to use
Trigger: ____________________

## Tools
- ____________________

## Steps
1. ____________________
2. ____________________
3. ____________________
4. ____________________
5. ____________________

## Checks before finishing
- ____________________

## Common mistakes
- ____________________

## Owner and review
Owner: __________ Last tested by: __________ Review date: __________
"""

XL = {"inventory-reorder-alerts": x_inventory, "expense-tracker-ai": x_expense, "ai-workflow-audit": x_audit,
      "service-pricing-calculator": x_pricing, "invoice-and-receipt-flow": x_invoice}

PRODUCTS = []
for i, w in enumerate(W, 1):
    slug, name, cat, price, mrp, tag, flow, tools, steps, prompt, checks, badge = w
    p = dict(id=i, slug=slug, name=name, cat=cat, fmt="pdf", price=price, mrp=mrp, tagline=tag, flow=flow, tools=tools, steps=steps, prompt=prompt, checks=checks,
             desc=f"{tag} A step-by-step blueprint: trigger, AI step and action, the tools you need, a copy-paste prompt, quality checks and how to automate it later.",
             outcomes=[f"{flow[0][1]} handled the same way every time", f"{flow[1][1]} with a human check", f"{flow[2][1]}"],
             includes=["Workflow map", f"{len(steps)} build steps", "Copy-paste prompt", "Quality checklist", "Automation upgrade notes"], content=blueprint(w))
    if badge:
        p["badge"] = badge
    if slug in XL:
        p["fmt"] = "xlsx"
        p["includes"] = ["Ready workbook", "Auto formulas", "Example rows", "Blueprint notes inside the workbook"]
        p["content"] = XL[slug]
    if slug == "sop-writer-workflow":
        p["fmt"] = "docx"
        p["includes"] = ["Workflow + prompt", "Editable SOP template", "Testing checklist"]
        p["content"] = (lambda w: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, "SOP Writer Workflow", blueprint(w) + SOP_DOC))(w)
    PRODUCTS.append(p)

# xlsx products also get their blueprint as an extra sheet note via a companion PDF
def EXTRA_PRODUCT_FILES(out, cfg):
    import pdfgen
    for p in cfg.PRODUCTS:
        if p["fmt"] == "xlsx":
            w = next(x for x in W if x[0] == p["slug"])
            pdfgen.build_pdf(os.path.join(out, f"{p['id']:02d}-{p['slug']}-blueprint.pdf"), dict(p, cat=cfg.CATEGORIES[p["cat"]], style=cfg.CAT_STYLE[p["cat"]]), blueprint(w))


BUNDLE = dict(name="Ironloop All-Access", tagline="All 25 AI workflows — sales, content, office and freelance.", price=9999, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="All 25 workflows for [[Rs 9,999]]",
    kicker="25 AI workflows",
    h1=("Build it once.", "Let it run."),
    lead="Step-by-step AI workflow blueprints for WhatsApp orders, content, office work and freelance services — with tools, prompts and checks. [[Order on WhatsApp, get files instantly.]]",
    trust=["25 blueprints", "Free & low-cost tools", "Human-checked AI"],
    hero_covers=["whatsapp-order-autopilot", "instagram-content-calendar", "freelance-proposal-writer"],
    hero_slides=["whatsapp-order-autopilot", "instagram-content-calendar", "inventory-reorder-alerts", "freelance-proposal-writer", "automation-agency-starter"],
    slides=[("Sales & WhatsApp", [("trigger", "New WhatsApp order"), ("ai", "AI extracts order details"), ("action", "Sheet row + confirmation")]),
            ("Content", [("trigger", "Monthly planning day"), ("ai", "AI drafts 30 post ideas"), ("action", "Calendar ready to schedule")]),
            ("Office & Ops", [("trigger", "Meeting ends"), ("ai", "AI pulls tasks + owners"), ("action", "List shared with team")]),
            ("Freelance", [("trigger", "New job post"), ("ai", "AI drafts tailored proposal"), ("check", "You personalise + send")])],
    how_title="Trigger. AI. Action.",
    steps=[("Pick a workflow", "Start with the task that eats most of your week — the audit sheet helps."),
           ("Build it in an hour", "Follow the steps with tools you already have: WhatsApp Business, Google Sheets, an AI assistant."),
           ("Check, then automate", "Run it by hand for two weeks with human checks, then connect it in Make, Zapier or n8n.")],
    products_title="25 workflows. One loop.",
    products_sub="Sales, content, office and freelance — open any workflow for full details.",
    bundle_points=["All 25 workflow blueprints", "5 Excel workbooks + SOP template", "Copy-paste prompts for every workflow", "Free updates"],
    faq_title="Questions",
    faq=[("Do I need coding?", "No. Every workflow works by hand first with WhatsApp Business, Google Sheets and an AI assistant. Automation tools are optional."),
         ("Which AI tool do I need?", "Any mainstream AI chat assistant works. The prompts are tool-agnostic."),
         ("How do I get the files?", "Order on WhatsApp, pay by bank transfer, JazzCash or Easypaisa, and we send the download link."),
         ("Will it save me X hours?", "No promises — it depends on your volume. The audit sheet helps you measure your own time before and after."),
         ("Can I set these up for clients?", "Yes — the service starter and pricing calculator are made for that."),
         ("Refunds?", "If a file doesn't open or isn't as described, message us within 7 days.")],
    labels=dict(all="All", view="Details", includes="What's inside", buy="Order on WhatsApp", bundle_link="See All-Access", nav_products="Workflows",
                nav_how="How it works", nav_bundle="All-Access", cta1="Browse workflows", save="Save", one_time="One-time payment · instant delivery",
                buy_bundle="Order All-Access on WhatsApp"),
    wa_text="Hi! I'd like to order Ironloop's \"{name}\" ({price}). Please send payment details.",
    og_banner="og-image",
)


# ---------------------------------------------------------------- per-product SEO pages
def SITE_EXTRA(E, cfg, out, img):
    b, S = cfg.BRAND, cfg.SITE
    os.makedirs(os.path.join(out, "products"), exist_ok=True)
    wa = lambda name, price: f'https://wa.me/{b["whatsapp"]}?text={quote(S["wa_text"].replace("{name}", name).replace("{price}", price))}'
    site = f"https://{b['domain']}"
    urls = [site + "/"]
    for p in cfg.PRODUCTS:
        price = E.money(cfg, p["price"])
        title = f"{p['name']} — AI Workflow Blueprint | {b['name']}"
        meta = f"{p['tagline']} Tools, step-by-step build, copy-paste prompt and checks. {price}, instant delivery in Pakistan."
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "Product", "name": p["name"], "description": meta, "image": f"{site}/{img(p)}", "sku": f"WF-{p['id']:02d}", "brand": {"@type": "Brand", "name": b["name"]},
             "offers": {"@type": "Offer", "price": p["price"], "priceCurrency": "PKR", "availability": "https://schema.org/InStock", "url": f"{site}/products/{p['slug']}.html"}},
            {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": site + "/"},
                                                             {"@type": "ListItem", "position": 2, "name": cfg.CATEGORIES[p["cat"]], "item": site + "/#products"},
                                                             {"@type": "ListItem", "position": 3, "name": p["name"]}]}]}
        flow = "".join((f'<div class="pp-wire"></div>' if j else "") + f'<div class="nf-node reveal"><i class="k-{k}"></i><small class="k-{k}">{k}</small><b>{escape(t)}</b></div>' for j, (k, t) in enumerate(p["flow"]))
        rel = [x for x in cfg.PRODUCTS if x["cat"] == p["cat"] and x["slug"] != p["slug"]][:3]
        relh = "".join(f'<a class="pp-rel reveal" href="{x["slug"]}.html"><img src="../{img(x)}" alt="{escape(x["name"])}" loading="lazy" width="640" height="360"><b>{escape(x["name"])}</b><span>{E.money(cfg, x["price"])}</span></a>' for x in rel)
        faq = [("Do I need coding?", "No. You can run this workflow by hand with the listed tools; automation is optional."),
               ("What format is it?", f"{E.FMT.get(p['fmt'], p['fmt'])}" + (" plus a PDF blueprint." if p["fmt"] == "xlsx" else ".")),
               ("How do I receive it?", "Order on WhatsApp, pay, and we send your download link.")]
        faqh = "".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in faq)
        html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(meta)}"><link rel="canonical" href="{site}/products/{p['slug']}.html">
<meta property="og:type" content="product"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(meta)}"><meta property="og:image" content="../{img(p)}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="{b["ink"]}"><link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
{E.fonts_link(b)}<link rel="stylesheet" href="../assets/style.css"><link rel="stylesheet" href="../assets/product.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body>
<header class="nav"><div class="wrap nav-in"><a class="logo" href="../index.html">{E.mark_svg(b)}<span>{escape(b["wordmark"])}</span></a>
<nav><a href="../index.html#products">Workflows</a><a href="../index.html#bundle">All-Access</a><a href="../index.html#faq">FAQ</a></nav>
<a class="btn" href="../index.html#products">All workflows</a></div></header>
<main><section class="pp-hero"><div class="wrap pp-in"><div>
<nav class="pp-crumb" aria-label="Breadcrumb"><a href="../index.html">Home</a> / <a href="../index.html#products">{escape(cfg.CATEGORIES[p["cat"]])}</a> / <span>{escape(p["name"])}</span></nav>
<span class="pill fade"><b>WF-{p["id"]:02d}</b> {escape(cfg.CATEGORIES[p["cat"]])} · {escape(E.FMT.get(p["fmt"], p["fmt"]))}</span>
<h1 class="nf-split">{escape(p["name"])}</h1><p class="lead fade d2">{escape(p["tagline"])}</p>
<div class="pp-price fade d3"><span class="price">{price}</span><s>{E.money(cfg, p["mrp"])}</s></div>
<div class="cta fade d3"><a class="btn btn-lg wa" href="{wa(p["name"], price)}" target="_blank" rel="noopener">{escape(S["labels"]["buy"])}</a><a class="btn btn-lg ghost" href="../index.html#bundle">All 25 · {E.money(cfg, cfg.BUNDLE["price"])}</a></div>
<div class="trust fade d4"><span>✓ Instant delivery</span><span>✓ Free updates</span><span>✓ Human-checked AI</span></div></div>
<div class="fade d3"><img class="pp-cover" src="../{img(p)}" alt="{escape(p["name"])} workflow cover" width="640" height="360"></div></div></section>
<section class="wrap sec"><div class="head reveal"><span class="eyebrow">The workflow</span><h2>Trigger, AI step, action.</h2></div><div class="pp-flow">{flow}</div></section>
<section class="wrap sec pp-two"><div class="reveal"><span class="eyebrow">What you get</span><h2>Outcomes</h2><ul class="pp-list">{"".join(f"<li>{escape(o)}</li>" for o in p["outcomes"])}</ul>
<h3>Included</h3><ul class="pp-list">{"".join(f"<li>{escape(o)}</li>" for o in p["includes"])}</ul></div>
<div class="reveal"><span class="eyebrow">Tools</span><h2>What you need</h2><ul class="pp-list">{"".join(f"<li>{escape(t)}</li>" for t in p["tools"])}</ul>
<h3>Build steps (preview)</h3><ol class="pp-steps">{"".join(f"<li>{escape(s)}</li>" for s in p["steps"][:3])}<li class="pp-more">+ {len(p["steps"]) - 3} more steps, the full prompt and the checklist in the file</li></ol></div></section>
<section class="wrap sec"><div class="pp-checks reveal"><span class="eyebrow">Quality checks</span><h2>Built-in human checks</h2><ul>{"".join(f"<li>✓ {escape(c)}</li>" for c in p["checks"])}</ul></div></section>
<section class="wrap sec"><div class="head reveal"><span class="eyebrow">FAQ</span><h2>Good to know</h2></div><div class="faq">{faqh}</div></section>
<section class="wrap sec"><div class="head reveal"><span class="eyebrow">Related</span><h2>More {escape(cfg.CATEGORIES[p["cat"]])} workflows</h2></div><div class="pp-rels">{relh}</div></section></main>
<div class="pp-sticky"><span><b>{escape(p["name"])}</b> {price}</span><a class="btn wa" href="{wa(p["name"], price)}" target="_blank" rel="noopener">Order</a></div>
<footer><div class="wrap foot"><a class="logo" href="../index.html">{E.mark_svg(b)}<span>{escape(b["wordmark"])}</span></a><p>{escape(b["tagline"])}</p></div></footer>
<script src="../assets/product.js" defer></script></body></html>'''
        open(os.path.join(out, "products", f"{p['slug']}.html"), "w", encoding="utf-8").write(html)
        urls.append(f"{site}/products/{p['slug']}.html")
    open(os.path.join(out, "assets", "product.css"), "w").write("""
.pp-hero{background:#0B1020;color:#fff;background-image:radial-gradient(rgba(255,255,255,.09) 1.4px,transparent 1.4px);background-size:28px 28px;padding:56px 0 64px}
.pp-in{display:grid;grid-template-columns:1.1fr 1fr;gap:44px;align-items:center}.pp-hero h1{font-size:clamp(34px,5vw,58px);line-height:1.04;margin:14px 0}
.pp-hero .lead,.pp-hero .trust{color:#B6BED8}.pp-hero .pill{background:rgba(255,255,255,.06);border-color:#2A3350;color:#fff}.pp-hero .btn.ghost{color:#fff;border-color:#3A4466;background:transparent}
.pp-crumb{font-size:13px;color:#9AA3C0;margin-bottom:14px}.pp-crumb a{color:#C6FF3D;text-decoration:none}
.pp-price{display:flex;align-items:baseline;gap:12px;margin:8px 0 18px}.pp-price .price{font-family:Manrope,sans-serif;font-weight:800;font-size:40px;color:#C6FF3D}.pp-price s{color:#6E7796}
.pp-cover{width:100%;height:auto;border-radius:20px;border:2px solid #2A3350;box-shadow:0 40px 90px -40px rgba(0,0,0,.9)}
.pp-flow{display:flex;align-items:center;gap:0;flex-wrap:wrap;justify-content:center;background:#0B1020;border-radius:24px;padding:34px}
.pp-flow .nf-node{width:260px}.pp-wire{width:48px;height:3px;background:linear-gradient(90deg,#C6FF3D,#5B7CFF);box-shadow:0 0 8px #C6FF3D}
.k-trigger{color:#FF7A45;background:#FF7A45}.k-ai{color:#C6FF3D;background:#C6FF3D}.k-action{color:#5B7CFF;background:#5B7CFF}.k-check{color:#B48CFF;background:#B48CFF}small.k-trigger,small.k-ai,small.k-action,small.k-check{background:none}
.pp-two{display:grid;grid-template-columns:1fr 1fr;gap:28px}.pp-two>div{background:#fff;border:2px solid #E4E8F2;border-radius:22px;padding:28px}
.pp-list{padding-left:20px;line-height:1.7}.pp-steps{padding-left:22px;line-height:1.6}.pp-steps li{margin:6px 0}.pp-more{list-style:none;margin-left:-22px!important;color:#3C5BE0;font-weight:700}
.pp-checks{background:#0B1020;color:#fff;border-radius:24px;padding:34px}.pp-checks ul{list-style:none;padding:0;display:grid;gap:10px;font-size:18px}.pp-checks h2{color:#fff}
.pp-rels{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.pp-rel{display:flex;flex-direction:column;gap:6px;background:#fff;border:2px solid #E4E8F2;border-radius:18px;padding:10px;text-decoration:none;color:#0B1020;transition:transform .3s}
.pp-rel:hover{transform:translateY(-5px)}.pp-rel img{width:100%;height:auto;border-radius:12px}.pp-rel span{color:#3C5BE0;font-weight:700}
.pp-sticky{position:fixed;left:12px;right:12px;bottom:12px;display:none;align-items:center;justify-content:space-between;gap:10px;background:#0B1020;color:#fff;border-radius:16px;padding:10px 10px 10px 16px;z-index:50;font-size:14px}
@media(max-width:800px){.pp-in,.pp-two{grid-template-columns:1fr}.pp-rels{grid-template-columns:1fr}.pp-flow{flex-direction:column}.pp-wire{width:3px;height:26px}.pp-sticky{display:flex}body{padding-bottom:70px}}
""")
    open(os.path.join(out, "assets", "product.js"), "w").write(r"""
(function(){
  const bar = document.createElement('div'); bar.className = 'nf-progress'; document.body.appendChild(bar);
  addEventListener('scroll', () => { const h = document.documentElement; bar.style.transform = 'scaleX(' + (h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight)) + ')'; }, { passive: true });
  document.querySelectorAll('.nf-split, .sec h2').forEach(el => { el.innerHTML = el.textContent.trim().split(/\s+/).map((w, i) => '<span class="w" style="transition-delay:' + i * 70 + 'ms">' + w.replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c])) + '</span>').join(' '); });
  const show = el => { el.classList.add('in'); el.querySelectorAll('.w').forEach(w => w.classList.add('in')); };
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { show(e.target); io.unobserve(e.target); } }), { threshold: .15 }) : null;
  document.querySelectorAll('.reveal, .nf-split, .sec h2').forEach((el, i) => { if (el.classList.contains('nf-node')) el.style.transitionDelay = (i % 3) * 140 + 'ms'; io ? io.observe(el) : show(el); });
})();
""")
    open(os.path.join(out, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                                     + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(out, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {site}/sitemap.xml\n")


POSTS = [
    dict(slug="launch", kind="flow", tag="launch", head="Build it once. [[Let it run.]]", size=96, sub="25 AI workflows for Pakistani businesses.",
         nodes=[("trigger", "New WhatsApp order", "customer sends size + city"), ("ai", "AI extracts the details", "name · phone · address · item"), ("action", "Sheet + confirmation", "you check, then send")]),
    dict(slug="audit", kind="list", tag="start here", head="Automate [[these]] first", size=96,
         items=["Typing orders from chats", "Answering the same 20 questions", "Writing product descriptions", "Making invoices", "Planning content"]),
    dict(slug="cod", kind="flow", tag="sales", head="Confirm COD [[before]] you ship", size=88,
         nodes=[("trigger", "Order marked COD", ""), ("ai", "AI writes confirmation", "English + Roman Urdu"), ("check", "Customer replies YES", "only then dispatch")]),
    dict(slug="content", kind="flow", tag="content", head="30 days of content, [[one afternoon]]", size=82,
         nodes=[("trigger", "Monthly planning day", ""), ("ai", "AI drafts 30 ideas", "hooks · captions · CTAs"), ("action", "Calendar sheet", "batch-create + schedule")]),
    dict(slug="rule", kind="list", tag="the rule", head="AI drafts. [[You check.]]", size=104,
         items=["Facts match the real product", "Prices match your list", "No fake reviews or urgency", "Customer data stays private", "A person approves what's sent"]),
    dict(slug="pass", kind="offer", tag="all-access", head="All 25 workflows. [[Rs 9,999]]", size=88, cta="Order"),
]
CAPTIONS = [
    "Build it once. Let it run. ⚙️\nIronloop: 25 AI workflow blueprints for WhatsApp orders, content, office work and freelance services — tools, steps, prompts and checks. Order on WhatsApp.\n#AIworkflows #smallbusinesspk #automation",
    "Not sure what to automate first? Start with the tasks you repeat every day: typing orders, answering the same questions, descriptions, invoices, content planning.\n#productivity #ecommercepakistan",
    "COD returns hurt. Confirm before you ship: AI writes the message, the customer replies YES, then you dispatch.\n#codorders #onlinebusinesspk",
    "A month of content in one afternoon: AI drafts 30 ideas, you pick the best and batch-create.\n#contentcreation #instagramtips",
    "Our one rule: AI drafts, you check. Real facts, real prices, no fake reviews.\n#responsibleAI #smallbusiness",
    "All-Access: all 25 workflows + 5 Excel workbooks for Rs 9,999. Order on WhatsApp.\n#ironloop",
]
POSTING_NOTE = "Posting plan: Instagram + Facebook first, then LinkedIn. One post a day for 6 days; reply to every comment and DM."

ADS = [
    dict(slug="all-access", kind="offer", tag="all-access", head="25 AI workflows. [[Rs 9,999]]", size=92, cta="Order"),
    dict(slug="order-autopilot", kind="product", product="whatsapp-order-autopilot", tag="best seller", head="Stop typing orders [[by hand]]", size=86, cta="Order"),
    dict(slug="agency", kind="product", product="automation-agency-starter", tag="freelance", head="Sell AI workflows to [[local businesses]]", size=78, cta="Order"),
]
AD_COPY = [
    ("All 25 AI workflow blueprints — WhatsApp sales, content, office and freelance — with tools, steps, prompts and checks. Rs 9,999, instant delivery.", "Ironloop All-Access", "Send WhatsApp message"),
    ("New WhatsApp order → AI pulls name, phone, address and item → clean sheet row + confirmation. You check before sending.", "WhatsApp Order Autopilot", "Send WhatsApp message"),
    ("Package, pitch and deliver AI workflows for local businesses — demo on your own data, price with the calculator. No income promises.", "AI Automation Service Starter", "Send WhatsApp message"),
]
AD_NOTE = ("Campaign: Messages (Click to WhatsApp). Pakistan, 20–45, interests: online business, e-commerce, small business, freelancing, ChatGPT (or Advantage+). "
           "Rs 1,000–2,000/day; start with ads 01 and 02. No income or guaranteed time-saving claims.")

RESEARCH_SUMMARY = ("**Why this niche:** Pakistani sellers and service businesses run on WhatsApp and spreadsheets and repeat the same tasks daily. "
                    "AI workflows (trigger → AI step → action, with a human check) are practical with free and low-cost tools. 25 blueprints cover sales, content, operations and freelance services.")
LAUNCH_LOCAL = """1. **WhatsApp number** — put your number in `config.py` (WHATSAPP) and rebuild, or replace `92XXXXXXXXXX` in the website files.
2. **Website** — drag `02-Website` onto app.netlify.com/drop; connect the ironloop.co domain (or your own) — product pages and sitemap.xml are included.
3. **Delivery** — upload `01-Products` to Google Drive; send the link after payment.
4. **Socials** — logo + banner from `03-Logo-and-Banners`; post the 6 posts with captions.
5. **Ads** — ads 01 and 02 (`Ad-Copy.pdf`), Click-to-WhatsApp, Rs 1,000–2,000/day."""
LAUNCH_INTL = ""
OPEN_ITEMS = ("- WhatsApp number is a placeholder (92XXXXXXXXXX) — replace before going live.\n"
              "- Name check: web search found no company named 'Ironloop' (3 Dec 2026); do a trademark check and buy the domain/handles.\n"
              "- Meta ad policies and tool features change — re-check before running ads.")


# custom website video: cards open real product pages, so the walkthrough visits one instead of a popup
VIDEO_JS = r"""
const { chromium, devices } = require('playwright');
const OUT = process.argv[2], BASE = process.argv[3], LOGO = process.argv[4], NAME = process.argv[5], BG = process.argv[6];
const CUR = `(()=>{const a=()=>{if(document.getElementById('__c'))return;const c=document.createElement('div');c.id='__c';c.style.cssText='position:fixed;z-index:99999;width:22px;height:22px;border-radius:50%;background:rgba(0,0,0,.18);border:2.5px solid #fff;box-shadow:0 0 0 1.5px rgba(0,0,0,.4);pointer-events:none;transform:translate(-50%,-50%)';document.body.appendChild(c);document.addEventListener('mousemove',e=>{c.style.left=e.clientX+'px';c.style.top=e.clientY+'px'})};document.body?a():document.addEventListener('DOMContentLoaded',a)})();`;
const intro = s => `<body style="margin:0;height:100vh;display:grid;place-items:center;background:${BG};font-family:sans-serif;color:#fff"><div style="text-align:center;animation:i 1s ease both"><div style="width:110px;margin:0 auto 18px">${LOGO}</div><div style="font-size:64px;font-weight:800;letter-spacing:-2px">${NAME}</div><div style="font-size:24px;opacity:.75;margin-top:8px">${s}</div></div><style>@keyframes i{from{opacity:0;transform:translateY(20px)}}</style></body>`;
const w = (p, ms) => p.waitForTimeout(ms);
async function sc(p, t, d = 2000) { await p.evaluate(async ({ t, d }) => { const s = scrollY, e = typeof t === 'number' ? t : document.querySelector(t).getBoundingClientRect().top + scrollY - 80; const t0 = performance.now();
  await new Promise(r => { const f = n => { const k = Math.min(1, (n - t0) / d), q = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; scrollTo(0, s + (e - s) * q); k < 1 ? requestAnimationFrame(f) : r(); }; requestAnimationFrame(f); }); }, { t, d }); }
async function mv(p, s) { const b = await p.locator(s).first().boundingBox(); await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2, { steps: 22 }); }
async function ck(p, s) { await mv(p, s); await w(p, 300); await p.locator(s).first().click(); }
(async () => { const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 1440, height: 900 }, recordVideo: { dir: OUT, size: { width: 1440, height: 900 } } }); await c.addInitScript(CUR); const p = await c.newPage();
  await p.setContent(intro('25 AI workflows · website preview'), { waitUntil: 'networkidle' }); await w(p, 2400);
  await p.goto(BASE, { waitUntil: 'networkidle' }); await p.mouse.move(1000, 420, { steps: 20 }); await w(p, 7500);
  await sc(p, '#how'); await w(p, 2000); await sc(p, '#products'); await w(p, 1500);
  await ck(p, '.chip >> nth=1'); await w(p, 1400); await ck(p, '.chip >> nth=2'); await w(p, 1400); await ck(p, '.chip >> nth=3'); await w(p, 1400); await ck(p, '.chip >> nth=0'); await w(p, 800);
  await sc(p, '#products', 600); await mv(p, '.card >> nth=1'); await w(p, 900); await mv(p, '.card >> nth=2'); await w(p, 900);
  await ck(p, '.card >> nth=0'); await p.waitForLoadState('networkidle'); await w(p, 3200);
  for (const y of [800, 1500, 2300, 3100]) { await sc(p, y, 1500); await w(p, 1300); }
  await p.goBack({ waitUntil: 'networkidle' }); await w(p, 800);
  await sc(p, '#bundle', 2000); await w(p, 2600); await sc(p, '#faq', 1600); await ck(p, '.faq details >> nth=0'); await w(p, 2000);
  const dv = p.video(); await c.close();
  const m = await b.newContext({ ...devices['iPhone 13'], viewport: { width: 390, height: 844 }, recordVideo: { dir: OUT, size: { width: 390, height: 844 } } }); const mp = await m.newPage();
  await mp.goto(BASE, { waitUntil: 'networkidle' }); await w(mp, 2600); for (const y of [800, 1700, 2700]) { await sc(mp, y, 1400); await w(mp, 900); }
  await mp.tap('.card >> nth=1'); await mp.waitForLoadState('networkidle'); await w(mp, 2400); for (const y of [900, 1900]) { await sc(mp, y, 1400); await w(mp, 900); }
  const mvid = mp.video(); await m.close(); await b.close();
  console.log(JSON.stringify({ d: await dv.path(), m: await mvid.path() })); })();
"""
