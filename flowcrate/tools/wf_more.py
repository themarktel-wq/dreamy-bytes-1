"""15 additional Flowcrate AI workflows (international). Uses the helpers from wf_core."""
import os
import uuid

from wf_core import (WF, code, settings, openai, sheet_read, sheet_append, sheet_update, gmail_send, form, if_true, manual, schedule,
                     COMMON_NOTE, OUT)

TESTS = {}


def ai_req(system, user_js, temp=0.4):
    """JS snippet producing an OpenAI body. user_js is a JS template-literal body."""
    return (f"{{ model: cfg.model, response_format: {{ type: 'json_object' }}, temperature: {temp}, messages: ["
            f"{{ role: 'system', content: {system} }}, {{ role: 'user', content: `{user_js}` }}] }}")


def intro(w, title, text, needs, tabs=""):
    w.note(f"## {title}\n{text}\n\n**Needs:** {needs}." + (f"\n**Sheet tabs:** {tabs}." if tabs else "") + "\n\n" + COMMON_NOTE, [-80, -480], 600, 440, 4)


def build_more():
    files = {}

    # ---------- A: Inbox triage ----------
    w = WF("Flowcrate · AI Inbox Triage & Draft Replies")
    intro(w, "📥 AI Inbox Triage & Draft Replies", "Every new email is classified (Urgent, Customer, Sales lead, Billing, Newsletter, Promo, Other), summarised in one line and logged. "
          "Emails that need an answer get a **ready draft reply** in the same Gmail thread. Nothing is sent without you.", "OpenAI, Gmail, Google Sheets", "`Inbox Log`")
    w.add("New email", "gmailTrigger", 1.2, {"pollTimes": {"item": [{"mode": "everyMinute"}]}, "filters": {}}, [0, 0])
    settings(w, [240, 0], "  myName: 'Your Name',\n  myRole: 'Founder',\n  signature: 'Best,\\nYour Name',\n")
    code(w, "Build AI request", """const cfg = $('Settings').first().json.config;
return $input.all().map((item, i) => { const m = item.json;
  return { json: { id: m.id, threadId: m.threadId, from: m.From || '', subject: m.Subject || '', snippet: m.snippet || '',
    body: """ + "{ model: cfg.model, response_format: { type: 'json_object' }, temperature: 0.3, messages: [{ role: 'system', content: `You triage email for ${cfg.myName} (${cfg.myRole}) at ${cfg.businessName}. Be concise and professional.` }, { role: 'user', content: `From: ${m.From}\\nSubject: ${m.Subject}\\nText: ${m.snippet}\\n\\nReturn JSON {\"category\":\"Urgent|Customer|Sales lead|Billing|Newsletter|Promo|Other\",\"priority\":\"High|Medium|Low\",\"summary\":\"one line\",\"needs_reply\":boolean,\"draft_reply\":\"reply body under 120 words ending with: ${cfg.signature}\"}. Never invent facts, prices or commitments; use [PLACEHOLDER] where info is needed.` }] }" + """ }, pairedItem: { item: i } }; });""", [480, 0])
    openai(w, "AI triages", [720, 0])
    code(w, "Read triage", """return $input.all().map((item, i) => { const src = $('Build AI request').all()[i].json; let ai = {};
  try { ai = JSON.parse(item.json.choices[0].message.content); } catch (e) {}
  return { json: { ...src, ...ai, body: undefined }, pairedItem: { item: i } }; });""", [960, 0])
    code(w, "Log row", """return $input.all().map((it, i) => ({ json: { Time: new Date().toISOString().replace('T', ' ').slice(0, 16), From: it.json.from,
  Subject: it.json.subject, Category: it.json.category, Priority: it.json.priority, Summary: it.json.summary, 'Draft created': it.json.needs_reply ? 'YES' : '' }, pairedItem: { item: i } }));""", [1200, -120])
    sheet_append(w, "Save to Inbox Log", "Inbox Log", [1440, -120])
    if_true(w, "Needs a reply?", "={{ $json.needs_reply }}", [1200, 120])
    w.add("Create draft reply", "gmail", 2.1, {"resource": "draft", "subject": "=Re: {{ $json.subject }}", "message": "={{ $json.draft_reply }}",
                                               "options": {"threadId": "={{ $json.threadId }}", "sendTo": "={{ $json.from }}"}}, [1440, 120])
    w.chain("New email", "Settings", "Build AI request", "AI triages", "Read triage")
    w.link("Read triage", "Log row"); w.link("Log row", "Save to Inbox Log"); w.link("Read triage", "Needs a reply?"); w.link("Needs a reply?", "Create draft reply")
    files["inbox-triage"] = w
    TESTS["inbox-triage"] = {"trigger": [{"id": "m1", "threadId": "t1", "From": "Jane <jane@acme.com>", "Subject": "Order #1042 not delivered", "snippet": "Hi, my order hasn't arrived..."}],
                             "ai": {"category": "Customer", "priority": "High", "summary": "Order 1042 late", "needs_reply": True, "draft_reply": "Hi Jane, ..."}}

    # ---------- B: Support tickets ----------
    w = WF("Flowcrate · AI Support Ticket Classifier & Auto-Reply")
    intro(w, "🎧 AI Support Ticket Classifier & Auto-Reply", "A support form for your customers. Each ticket is categorised, prioritised and sentiment-scored, "
          "the customer instantly gets a helpful, on-brand acknowledgement, and urgent tickets alert you.", "OpenAI, Gmail, Google Sheets", "`Tickets`, `FAQ`")
    form(w, "Support form", "Contact support", "We usually reply within a few hours.",
         [("Name", None, {"requiredField": True}), ("Email", "email", {"requiredField": True}), ("Order number", None, {}), ("How can we help?", "textarea", {"requiredField": True})], [0, 0], "support")
    settings(w, [240, 0], "  supportHours: 'Mon–Fri, 9am–6pm',\n")
    sheet_read(w, "Load FAQ", "FAQ", [480, 0])
    code(w, "Build AI request", """const s = $('Settings').first().json; const cfg = s.config;
const faq = $('Load FAQ').all().map(i => i.json).filter(r => r.Question).map(r => `Q: ${r.Question} A: ${r.Answer}`).join('\\n');
return [{ json: { name: s.Name, email: s.Email, order: s['Order number'] || '', message: s['How can we help?'], body: """ + "{ model: cfg.model, response_format: { type: 'json_object' }, temperature: 0.3, messages: [{ role: 'system', content: `You are the support lead at ${cfg.businessName}. Support hours: ${cfg.supportHours}. Use only this FAQ for answers:\\n${faq}` }, { role: 'user', content: `Ticket from ${s.Name} (order ${s['Order number'] || 'n/a'}): ${s['How can we help?']}\\nReturn JSON {\"category\":\"Order|Billing|Technical|Refund|Product question|Other\",\"priority\":\"High|Medium|Low\",\"sentiment\":\"Positive|Neutral|Negative\",\"summary\":\"one line\",\"reply\":\"friendly acknowledgement under 110 words; answer from the FAQ if possible, otherwise say the team will follow up within support hours; never promise refunds\"}` }] }" + """ } }];""", [720, 0])
    openai(w, "AI classifies", [960, 0])
    code(w, "Read ticket", """let ai = {}; try { ai = JSON.parse($json.choices[0].message.content); } catch (e) {}
const t = $('Build AI request').first().json; const id = 'T-' + Date.now().toString(36).toUpperCase();
return [{ json: { id, name: t.name, email: t.email, ...ai, row: { 'Ticket ID': id, Time: new Date().toISOString().replace('T', ' ').slice(0, 16), Name: t.name, Email: t.email,
  'Order number': t.order, Message: t.message, Category: ai.category, Priority: ai.priority, Sentiment: ai.sentiment, Summary: ai.summary, Status: 'Open' } } }];""", [1200, 0])
    code(w, "Ticket row", "return [{ json: $json.row }];", [1440, -160])
    sheet_append(w, "Save ticket", "Tickets", [1680, -160])
    gmail_send(w, "Reply to customer", "={{ $json.email }}", "=We got your message ({{ $json.id }})", "={{ $json.reply }}", [1440, 0])
    w.add("Is it urgent?", "if", 2.2, {"conditions": {"options": {"caseSensitive": True, "leftValue": "", "typeValidation": "loose", "version": 2},
        "conditions": [{"id": str(uuid.uuid4()), "leftValue": "={{ $json.priority }}", "rightValue": "High", "operator": {"type": "string", "operation": "equals"}}],
        "combinator": "and"}, "options": {}}, [1440, 180])
    gmail_send(w, "Alert owner", "={{ $('Settings').first().json.config.ownerEmail }}", "=🚨 Urgent ticket {{ $json.id }}: {{ $json.summary }}",
               "={{ $json.name }} <{{ $json.email }}>\nCategory: {{ $json.category }} · Sentiment: {{ $json.sentiment }}\n\n{{ $json.row.Message }}", [1680, 180])
    w.chain("Support form", "Settings", "Load FAQ", "Build AI request", "AI classifies", "Read ticket")
    for t in ("Ticket row", "Reply to customer", "Is it urgent?"):
        w.link("Read ticket", t)
    w.link("Ticket row", "Save ticket"); w.link("Is it urgent?", "Alert owner")
    files["support-tickets"] = w
    TESTS["support-tickets"] = {"trigger": [{"Name": "Tom", "Email": "tom@x.com", "Order number": "1042", "How can we help?": "Charged twice!"}],
                                "rows": {"FAQ": [{"Question": "Refunds?", "Answer": "Within 14 days"}]},
                                "ai": {"category": "Billing", "priority": "High", "sentiment": "Negative", "summary": "Double charge", "reply": "Hi Tom, sorry..."}}

    # ---------- C: Lead qualifier ----------
    w = WF("Flowcrate · AI Lead Qualifier & Router")
    intro(w, "🎯 AI Lead Qualifier & Router", "Your enquiry form scores every lead 1–100 against your ideal customer, tags it Hot / Warm / Cold, sends a personal reply "
          "and alerts you instantly about hot leads. All leads land in your CRM sheet.", "OpenAI, Gmail, Google Sheets", "`Inbound Leads`")
    form(w, "Enquiry form", "Work with us", "Tell us about your project — we reply within one business day.",
         [("Name", None, {"requiredField": True}), ("Email", "email", {"requiredField": True}), ("Company", None, {}), ("Website", None, {}),
          ("Budget", "dropdown", {"fieldOptions": {"values": [{"option": "Under $1k"}, {"option": "$1k–5k"}, {"option": "$5k–20k"}, {"option": "$20k+"}]}}),
          ("What do you need?", "textarea", {"requiredField": True})], [0, 0], "enquiry")
    settings(w, [240, 0], "  idealCustomer: 'B2B SaaS and e-commerce brands, budget $5k+, need automation or AI agents',\n  bookingLink: 'https://cal.com/you/intro',\n")
    code(w, "Build AI request", """const s = $json; const cfg = s.config;
return { json: { lead: { name: s.Name, email: s.Email, company: s.Company, website: s.Website, budget: s.Budget, need: s['What do you need?'] }, body: """ + "{ model: cfg.model, response_format: { type: 'json_object' }, temperature: 0.3, messages: [{ role: 'system', content: `You qualify inbound leads for ${cfg.businessName}. Ideal customer: ${cfg.idealCustomer}.` }, { role: 'user', content: `Lead: ${JSON.stringify(s)}\\nReturn JSON {\"score\":0-100,\"tier\":\"Hot|Warm|Cold\",\"reason\":\"one line\",\"next_step\":\"\",\"reply\":\"personal reply under 100 words; Hot/Warm: invite to book a call at ${cfg.bookingLink}; Cold: helpful, polite, point to a free resource\"}` }] }" + """ } };""", [480, 0], each=True)
    openai(w, "AI scores lead", [720, 0])
    code(w, "Read score", """return $input.all().map((item, i) => { const l = $('Build AI request').all()[i].json.lead; let ai = {};
  try { ai = JSON.parse(item.json.choices[0].message.content); } catch (e) {}
  return { json: { ...l, ...ai, row: { Time: new Date().toISOString().replace('T', ' ').slice(0, 16), Name: l.name, Email: l.email, Company: l.company || '', Website: l.website || '',
    Budget: l.budget || '', Need: l.need, Score: ai.score, Tier: ai.tier, Reason: ai.reason, 'Next step': ai.next_step, Status: 'New' } }, pairedItem: { item: i } }; });""", [960, 0])
    code(w, "CRM row", "return $input.all().map((i, n) => ({ json: i.json.row, pairedItem: { item: n } }));", [1200, -160])
    sheet_append(w, "Save to CRM", "Inbound Leads", [1440, -160])
    gmail_send(w, "Reply to lead", "={{ $json.email }}", "=Thanks {{ $json.name }} — next steps", "={{ $json.reply }}", [1200, 0])
    w.add("Hot lead?", "if", 2.2, {"conditions": {"options": {"caseSensitive": True, "leftValue": "", "typeValidation": "loose", "version": 2},
        "conditions": [{"id": str(uuid.uuid4()), "leftValue": "={{ $json.score }}", "rightValue": 70, "operator": {"type": "number", "operation": "gte"}}],
        "combinator": "and"}, "options": {}}, [1200, 180])
    gmail_send(w, "Alert me: hot lead", "={{ $('Settings').first().json.config.ownerEmail }}", "=🔥 Hot lead ({{ $json.score }}): {{ $json.name }} · {{ $json.company }}",
               "={{ $json.reason }}\nBudget: {{ $json.budget }}\nNeed: {{ $json.need }}\nEmail: {{ $json.email }}\nNext step: {{ $json.next_step }}", [1440, 180])
    w.chain("Enquiry form", "Settings", "Build AI request", "AI scores lead", "Read score")
    for t in ("CRM row", "Reply to lead", "Hot lead?"):
        w.link("Read score", t)
    w.link("CRM row", "Save to CRM"); w.link("Hot lead?", "Alert me: hot lead")
    files["lead-qualifier"] = w
    TESTS["lead-qualifier"] = {"trigger": [{"Name": "Ana", "Email": "ana@shop.com", "Company": "ShopCo", "Website": "shop.com", "Budget": "$5k–20k", "What do you need?": "AI support agent"}],
                               "ai": {"score": 86, "tier": "Hot", "reason": "fits ICP", "next_step": "book call", "reply": "Hi Ana..."}}

    # ---------- D: Blog writer -> WordPress ----------
    w = WF("Flowcrate · AI Blog Post Writer → WordPress")
    intro(w, "✍️ AI Blog Post Writer → WordPress", "Add topics + target keywords to `Blog Topics` (Status **Ready**). Every morning the AI writes an SEO article (title, meta description, slug, HTML) "
          "and saves it to WordPress as a **draft** for you to review. The sheet gets the draft link.", "OpenAI, WordPress (Application Password), Google Sheets", "`Blog Topics`")
    schedule(w, "Every morning", 8, [0, -100]); manual(w, [0, 100])
    settings(w, [240, 0], "  audience: 'small business owners',\n  brandVoice: 'clear, friendly, practical, no fluff',\n  wordCount: 1200,\n  maxPerRun: 2,\n")
    sheet_read(w, "Read Blog Topics", "Blog Topics", [480, 0])
    code(w, "Pick Ready topics", """const cfg = $('Settings').first().json.config;
return $input.all().filter(i => String(i.json.Status || '').toLowerCase() === 'ready' && i.json.Topic).slice(0, cfg.maxPerRun).map(i => ({ json: { ID: i.json.ID, Topic: i.json.Topic, body: """ + "{ model: cfg.model, response_format: { type: 'json_object' }, temperature: 0.6, messages: [{ role: 'system', content: `You are an SEO content writer for ${cfg.businessName}. Audience: ${cfg.audience}. Voice: ${cfg.brandVoice}. No made-up statistics; write [SOURCE NEEDED] where a fact needs a citation.` }, { role: 'user', content: `Topic: ${i.json.Topic}. Primary keyword: ${i.json.Keyword || i.json.Topic}. About ${cfg.wordCount} words.\\nReturn JSON {\"title\":\"under 60 chars\",\"meta_description\":\"under 155 chars\",\"slug\":\"kebab-case\",\"html\":\"article body in clean HTML with <h2>/<h3>, short paragraphs, a FAQ section and a conclusion\"}` }] }" + """ } }));""", [720, 0])
    openai(w, "AI writes article", [960, 0])
    code(w, "Read article", """return $input.all().map((item, i) => { const src = $('Pick Ready topics').all()[i].json; let ai = {};
  try { ai = JSON.parse(item.json.choices[0].message.content); } catch (e) {}
  return { json: { ID: src.ID, ...ai }, pairedItem: { item: i } }; });""", [1200, 0])
    w.add("Create WordPress draft", "wordpress", 1, {"title": "={{ $json.title }}", "additionalFields": {"content": "={{ $json.html }}", "status": "draft", "slug": "={{ $json.slug }}"}}, [1440, 0])
    code(w, "Row update", """return $input.all().map((item, i) => { const a = $('Read article').all()[i].json;
  return { json: { ID: a.ID, Title: a.title, 'Meta description': a.meta_description, 'Draft link': item.json.link || item.json.id, Status: 'Drafted' }, pairedItem: { item: i } }; });""", [1680, 0])
    sheet_update(w, "Update Blog Topics", "Blog Topics", "ID", [1920, 0])
    w.link("Every morning", "Settings"); w.link("Run manually", "Settings")
    w.chain("Settings", "Read Blog Topics", "Pick Ready topics", "AI writes article", "Read article", "Create WordPress draft", "Row update", "Update Blog Topics")
    files["blog-writer"] = w
    TESTS["blog-writer"] = {"rows": {"Blog Topics": [{"ID": "B1", "Topic": "How to automate invoicing", "Keyword": "invoice automation", "Status": "Ready"}]},
                            "ai": {"title": "Automate Invoicing", "meta_description": "m", "slug": "automate-invoicing", "html": "<h2>Intro</h2>"}}

    # ---------- E: Content repurposer ----------
    w = WF("Flowcrate · AI Content Repurposer")
    intro(w, "♻️ AI Content Repurposer", "Paste one article or blog URL → get an X/Twitter thread, a LinkedIn post, an Instagram caption, a newsletter blurb and a 30-second video script, "
          "all in your brand voice, saved to the sheet and emailed to you.", "OpenAI, Google Sheets, Gmail", "`Repurposed`")
    form(w, "Repurpose form", "Repurpose an article", "Paste a public article URL.",
         [("Article URL", None, {"requiredField": True}), ("Brand voice", None, {"placeholder": "witty, expert, friendly"}), ("Call to action", None, {"placeholder": "Join our newsletter"})], [0, 0], "repurpose")
    settings(w, [240, 0])
    w.add("Fetch article", "httpRequest", 4.2, {"url": "={{ $json['Article URL'] }}", "options": {"response": {"response": {"responseFormat": "text"}}, "timeout": 20000}}, [480, 0],
          onError="continueRegularOutput")
    code(w, "Build AI request", """const s = $('Settings').first().json; const cfg = s.config;
const text = String($json.data || '').replace(/<script[\\s\\S]*?<\\/script>|<style[\\s\\S]*?<\\/style>/gi, ' ').replace(/<[^>]+>/g, ' ').replace(/\\s+/g, ' ').slice(0, 9000);
return [{ json: { url: s['Article URL'], body: """ + "{ model: cfg.model, response_format: { type: 'json_object' }, temperature: 0.7, messages: [{ role: 'system', content: `You are a content strategist. Voice: ${s['Brand voice'] || 'clear and friendly'}. Keep facts exactly as in the source.` }, { role: 'user', content: `Source article (${s['Article URL']}):\\n${text}\\nCTA: ${s['Call to action'] || 'Follow for more'}.\\nReturn JSON {\"x_thread\":[\"5-7 tweets under 270 chars\"],\"linkedin_post\":\"150-220 words, hook first line\",\"instagram_caption\":\"80-120 words + 5 hashtags\",\"newsletter_blurb\":\"60-90 words\",\"video_script\":\"30 seconds, hook + 3 points + CTA\"}` }] }" + """ } }];""", [720, 0])
    openai(w, "AI repurposes", [960, 0])
    code(w, "Read posts", """let ai = {}; try { ai = JSON.parse($json.choices[0].message.content); } catch (e) {}
const url = $('Build AI request').first().json.url;
return [{ json: { Date: new Date().toISOString().slice(0, 10), Source: url, 'X thread': (ai.x_thread || []).join('\\n\\n'), LinkedIn: ai.linkedin_post,
  Instagram: ai.instagram_caption, Newsletter: ai.newsletter_blurb, 'Video script': ai.video_script } }];""", [1200, 0])
    sheet_append(w, "Save to Repurposed", "Repurposed", [1440, -100])
    gmail_send(w, "Email me the posts", "={{ $('Settings').first().json.config.ownerEmail }}", "=♻️ Repurposed: {{ $json.Source }}",
               "=X THREAD\n{{ $json['X thread'] }}\n\nLINKEDIN\n{{ $json.LinkedIn }}\n\nINSTAGRAM\n{{ $json.Instagram }}\n\nNEWSLETTER\n{{ $json.Newsletter }}\n\nVIDEO SCRIPT\n{{ $json['Video script'] }}", [1440, 100])
    w.chain("Repurpose form", "Settings", "Fetch article", "Build AI request", "AI repurposes", "Read posts")
    w.link("Read posts", "Save to Repurposed"); w.link("Read posts", "Email me the posts")
    files["content-repurposer"] = w
    TESTS["content-repurposer"] = {"trigger": [{"Article URL": "https://blog.example.com/post", "Brand voice": "friendly", "Call to action": "Subscribe"}],
                                   "ai": {"x_thread": ["1/ hook", "2/ point"], "linkedin_post": "li", "instagram_caption": "ig", "newsletter_blurb": "nl", "video_script": "vs"}}

    # ---------- F: RSS newsletter digest ----------
    w = WF("Flowcrate · AI Newsletter Digest from RSS")
    intro(w, "📰 AI Newsletter Digest from RSS", "Every Monday the workflow reads your favourite RSS feeds, picks the most useful stories from the last 7 days and writes a "
          "**ready-to-send newsletter** (subject, intro, 5–8 summarised stories with links). Delivered to your inbox as a formatted email.", "OpenAI, Gmail")
    schedule(w, "Every Monday", 8, [0, -100]); manual(w, [0, 100])
    w.nodes[-2]["parameters"] = {"rule": {"interval": [{"field": "weeks", "triggerAtDay": [1], "triggerAtHour": 8}]}}
    settings(w, [240, 0], "  newsletterName: 'The Weekly Brief',\n  topic: 'AI and automation for small businesses',\n  feeds: ['https://hnrss.org/frontpage', 'https://www.theverge.com/rss/index.xml'],\n")
    code(w, "One item per feed", "return $('Settings').first().json.config.feeds.map(url => ({ json: { url } }));", [480, 0])
    w.add("Read RSS feed", "rssFeedRead", 1.1, {"url": "={{ $json.url }}", "options": {}}, [720, 0], onError="continueRegularOutput")
    code(w, "Build AI request", """const cfg = $('Settings').first().json.config; const week = Date.now() - 7 * 864e5;
const items = $input.all().map(i => i.json).filter(x => x.title && x.link && (!x.isoDate || new Date(x.isoDate).getTime() >= week)).slice(0, 40)
  .map(x => `- ${x.title} | ${x.link} | ${(x.contentSnippet || '').slice(0, 300)}`).join('\\n');
return [{ json: { body: """ + "{ model: cfg.model, response_format: { type: 'json_object' }, temperature: 0.5, messages: [{ role: 'system', content: `You write ${cfg.newsletterName}, a newsletter about ${cfg.topic}. Only use the stories provided.` }, { role: 'user', content: `Stories from the last 7 days:\\n${items}\\nPick the 5-8 most useful. Return JSON {\"subject\":\"\",\"intro\":\"2-3 sentences\",\"stories\":[{\"title\":\"\",\"summary\":\"2 sentences on why it matters\",\"link\":\"\"}],\"closing\":\"1-2 sentences\"}` }] }" + """ } }];""", [960, 0])
    openai(w, "AI writes digest", [1200, 0])
    code(w, "Format email", """const cfg = $('Settings').first().json.config; let d = {}; try { d = JSON.parse($json.choices[0].message.content); } catch (e) {}
const esc = s => String(s || '').replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
const html = `<div style="font-family:Arial,sans-serif;max-width:620px;margin:auto"><h1 style="font-size:22px">${esc(cfg.newsletterName)}</h1><p>${esc(d.intro)}</p>` +
  (d.stories || []).map(s => `<h3 style="margin-bottom:4px"><a href="${esc(s.link)}">${esc(s.title)}</a></h3><p style="margin-top:0">${esc(s.summary)}</p>`).join('') + `<p>${esc(d.closing)}</p></div>`;
return [{ json: { subject: d.subject || cfg.newsletterName, html } }];""", [1440, 0])
    gmail_send(w, "Send digest", "={{ $('Settings').first().json.config.ownerEmail }}", "={{ $json.subject }}", "={{ $json.html }}", [1680, 0], html=True)
    w.link("Every Monday", "Settings"); w.link("Run manually", "Settings")
    w.chain("Settings", "One item per feed", "Read RSS feed", "Build AI request", "AI writes digest", "Format email", "Send digest")
    w.note("Send to your audience: replace **Send digest** with your email platform node (Mailchimp, Brevo, ConvertKit…) or forward the draft.", [1600, 200], 380, 140, 6)
    files["rss-newsletter"] = w
    TESTS["rss-newsletter"] = {"rss": [{"title": "New AI model", "link": "https://x.com/a", "contentSnippet": "s", "isoDate": "2099-01-01T00:00:00Z"}],
                               "ai": {"subject": "This week in AI", "intro": "i", "stories": [{"title": "t", "summary": "s", "link": "https://x"}], "closing": "c"}}

    # ---------- G: Receipt extractor ----------
    w = WF("Flowcrate · AI Receipt & Invoice Data Extractor")
    intro(w, "🧾 AI Receipt & Invoice Data Extractor", "Drop a photo or screenshot of a receipt/invoice (JPG/PNG) into your Google Drive **Receipts** folder → AI vision reads vendor, date, total, tax, "
          "currency and category → a clean row is added to your `Expenses` sheet. Bookkeeping without typing.", "OpenAI (vision model), Google Drive, Google Sheets", "`Expenses`")
    w.add("New receipt in Drive", "googleDriveTrigger", 1, {"pollTimes": {"item": [{"mode": "everyMinute"}]}, "triggerOn": "specificFolder",
                                                            "folderToWatch": {"__rl": True, "mode": "list", "value": ""}, "event": "fileCreated", "options": {}}, [0, 0])
    settings(w, [240, 0], "  categories: ['Software', 'Travel', 'Meals', 'Office', 'Marketing', 'Contractors', 'Other'],\n")
    w.add("Download file", "googleDrive", 3, {"operation": "download", "fileId": {"__rl": True, "mode": "id", "value": "={{ $json.id }}"}, "options": {}}, [480, 0])
    code(w, "Build AI request", """const cfg = $('Settings').first().json.config; const out = [];
for (let i = 0; i < $input.all().length; i++) {
  const item = $input.all()[i]; const bin = (item.binary || {}).data || {};
  const buf = await this.helpers.getBinaryDataBuffer(i, 'data');
  const mime = bin.mimeType || 'image/jpeg';
  out.push({ json: { file: bin.fileName || $('New receipt in Drive').all()[i].json.name, link: $('New receipt in Drive').all()[i].json.webViewLink || '', body: """ + "{ model: cfg.model, response_format: { type: 'json_object' }, temperature: 0, messages: [{ role: 'system', content: 'You extract accounting data from receipts and invoices. If a value is not visible, use an empty string.' }, { role: 'user', content: [{ type: 'text', text: `Categories: ${cfg.categories.join(', ')}. Return JSON {\"vendor\":\"\",\"date\":\"YYYY-MM-DD\",\"invoice_number\":\"\",\"currency\":\"ISO code\",\"subtotal\":number,\"tax\":number,\"total\":number,\"category\":\"\",\"items\":\"short list\"}` }, { type: 'image_url', image_url: { url: `data:${mime};base64,${buf.toString('base64')}` } }] }] }" + """ }, pairedItem: { item: i } });
}
return out;""", [720, 0])
    openai(w, "AI reads receipt", [960, 0])
    code(w, "Expense row", """return $input.all().map((item, i) => { const src = $('Build AI request').all()[i].json; let r = {};
  try { r = JSON.parse(item.json.choices[0].message.content); } catch (e) {}
  return { json: { 'Added': new Date().toISOString().slice(0, 10), Date: r.date, Vendor: r.vendor, 'Invoice #': r.invoice_number, Currency: r.currency,
    Subtotal: r.subtotal, Tax: r.tax, Total: r.total, Category: r.category, Items: r.items, File: src.link || src.file }, pairedItem: { item: i } }; });""", [1200, 0])
    sheet_append(w, "Save to Expenses", "Expenses", [1440, 0])
    w.chain("New receipt in Drive", "Settings", "Download file", "Build AI request", "AI reads receipt", "Expense row", "Save to Expenses")
    files["receipt-extractor"] = w
    TESTS["receipt-extractor"] = {"trigger": [{"id": "F1", "name": "receipt.jpg", "webViewLink": "https://drive/F1"}],
                                  "ai": {"vendor": "Uber", "date": "2026-11-20", "invoice_number": "", "currency": "USD", "subtotal": 20, "tax": 2, "total": 22, "category": "Travel", "items": "ride"}}

    # ---------- H: CV screener ----------
    w = WF("Flowcrate · AI CV Screener")
    intro(w, "🧑‍💼 AI CV Screener", "Drop candidate CVs (PDF) into your Google Drive **CVs** folder → text is extracted → AI scores each candidate against your job description "
          "(must-haves, nice-to-haves, red flags, interview questions) → `Candidates` sheet ranked by score. Use as decision support; a human decides.", "OpenAI, Google Drive, Google Sheets", "`Candidates`")
    w.add("New CV in Drive", "googleDriveTrigger", 1, {"pollTimes": {"item": [{"mode": "everyMinute"}]}, "triggerOn": "specificFolder",
                                                       "folderToWatch": {"__rl": True, "mode": "list", "value": ""}, "event": "fileCreated", "options": {}}, [0, 0])
    settings(w, [240, 0], "  role: 'Customer Success Manager',\n  jobDescription: 'Paste the full job description here: responsibilities, must-have skills, nice-to-have skills, location/time zone.',\n")
    w.add("Download CV", "googleDrive", 3, {"operation": "download", "fileId": {"__rl": True, "mode": "id", "value": "={{ $json.id }}"}, "options": {}}, [480, 0])
    w.add("Extract PDF text", "extractFromFile", 1, {"operation": "pdf", "options": {}}, [720, 0])
    code(w, "Build AI request", """const cfg = $('Settings').first().json.config;
return $input.all().map((item, i) => ({ json: { file: $('New CV in Drive').all()[i].json.name, link: $('New CV in Drive').all()[i].json.webViewLink || '', body: """ + "{ model: cfg.model, response_format: { type: 'json_object' }, temperature: 0.2, messages: [{ role: 'system', content: 'You are a fair, evidence-based recruiter. Judge only job-relevant skills and experience. Ignore name, gender, age, nationality, photos and any protected characteristics.' }, { role: 'user', content: `Role: ${cfg.role}\\nJob description: ${cfg.jobDescription}\\n\\nCV:\\n${String(item.json.text || '').slice(0, 12000)}\\n\\nReturn JSON {\"candidate_name\":\"\",\"email\":\"\",\"score\":0-100,\"must_haves_met\":\"\",\"missing\":\"\",\"strengths\":\"\",\"red_flags\":\"\",\"interview_questions\":\"3 questions\",\"recommendation\":\"Interview|Maybe|Reject\"}` }] }" + """ }, pairedItem: { item: i } }));""", [960, 0])
    openai(w, "AI screens CV", [1200, 0])
    code(w, "Candidate row", """return $input.all().map((item, i) => { const src = $('Build AI request').all()[i].json; let r = {};
  try { r = JSON.parse(item.json.choices[0].message.content); } catch (e) {}
  return { json: { Date: new Date().toISOString().slice(0, 10), Role: $('Settings').first().json.config.role, Candidate: r.candidate_name, Email: r.email, Score: r.score,
    Recommendation: r.recommendation, 'Must-haves met': r.must_haves_met, Missing: r.missing, Strengths: r.strengths, 'Red flags': r.red_flags,
    'Interview questions': r.interview_questions, CV: src.link || src.file, Status: 'Screened' }, pairedItem: { item: i } }; });""", [1440, 0])
    sheet_append(w, "Save to Candidates", "Candidates", [1680, 0])
    w.chain("New CV in Drive", "Settings", "Download CV", "Extract PDF text", "Build AI request", "AI screens CV", "Candidate row", "Save to Candidates")
    files["cv-screener"] = w
    TESTS["cv-screener"] = {"trigger": [{"id": "C1", "name": "jane_cv.pdf"}],
                            "ai": {"candidate_name": "Jane Doe", "email": "jane@x.com", "score": 82, "must_haves_met": "yes", "missing": "", "strengths": "s", "red_flags": "", "interview_questions": "q", "recommendation": "Interview"}}

    # ---------- I: Resume tailor ----------
    w = WF("Flowcrate · AI Resume Tailor & Cover Letter")
    intro(w, "📄 AI Resume Tailor & Cover Letter", "Paste a job description and your resume → get an ATS match score, missing keywords, a rewritten summary, tailored bullet points and a "
          "ready cover letter by email in under a minute. Uses only facts from your resume.", "OpenAI, Gmail")
    form(w, "Job application form", "Tailor my application", "Paste the job description and your current resume (plain text).",
         [("Your email", "email", {"requiredField": True}), ("Job title & company", None, {"requiredField": True}), ("Job description", "textarea", {"requiredField": True}),
          ("Your resume", "textarea", {"requiredField": True})], [0, 0], "tailor")
    settings(w, [240, 0])
    code(w, "Build AI request", """const s = $json; const cfg = s.config;
return { json: { email: s['Your email'], job: s['Job title & company'], body: """ + "{ model: cfg.model, response_format: { type: 'json_object' }, temperature: 0.4, messages: [{ role: 'system', content: 'You are an expert career coach and ATS specialist. Use ONLY facts from the resume. Never invent employers, titles, numbers or skills.' }, { role: 'user', content: `Job: ${s['Job title & company']}\\nJob description:\\n${s['Job description']}\\n\\nResume:\\n${s['Your resume']}\\n\\nReturn JSON {\"match_score\":0-100,\"missing_keywords\":\"comma list\",\"summary\":\"3-line professional summary\",\"bullets\":[\"6 achievement bullets: action verb + what + result (only if in resume)\"],\"cover_letter\":\"under 250 words\",\"tips\":\"3 short tips\"}` }] }" + """ } };""", [480, 0], each=True)
    openai(w, "AI tailors", [720, 0])
    code(w, "Format email", """let a = {}; try { a = JSON.parse($json.choices[0].message.content); } catch (e) {}
const src = $('Build AI request').first().json;
return [{ json: { to: src.email, subject: `Your tailored application: ${src.job} (match ${a.match_score}/100)`,
  text: `MATCH SCORE: ${a.match_score}/100\\nMISSING KEYWORDS: ${a.missing_keywords}\\n\\nSUMMARY\\n${a.summary}\\n\\nTAILORED BULLETS\\n${(a.bullets || []).map(b => '• ' + b).join('\\n')}\\n\\nCOVER LETTER\\n${a.cover_letter}\\n\\nTIPS\\n${a.tips}` } }];""", [960, 0])
    gmail_send(w, "Email results", "={{ $json.to }}", "={{ $json.subject }}", "={{ $json.text }}", [1200, 0])
    w.chain("Job application form", "Settings", "Build AI request", "AI tailors", "Format email", "Email results")
    files["resume-tailor"] = w
    TESTS["resume-tailor"] = {"trigger": [{"Your email": "me@x.com", "Job title & company": "PM at Acme", "Job description": "jd", "Your resume": "cv"}],
                              "ai": {"match_score": 74, "missing_keywords": "SQL", "summary": "s", "bullets": ["b1", "b2"], "cover_letter": "cl", "tips": "t"}}

    # ---------- J: SEO brief ----------
    w = WF("Flowcrate · AI SEO Keyword Clusters & Content Briefs")
    intro(w, "🔎 AI SEO Keyword Clusters & Content Briefs", "Enter one seed keyword → AI builds 6 keyword clusters by search intent and a full content brief for each "
          "(title, angle, outline, FAQs, internal-link ideas) → one row per article in `SEO Briefs`. A month of SEO planning in a minute.", "OpenAI, Google Sheets", "`SEO Briefs`")
    form(w, "SEO form", "SEO content plan", "One seed keyword → 6 ready content briefs.",
         [("Seed keyword", None, {"requiredField": True}), ("Website / business", None, {"requiredField": True}), ("Target audience", None, {}), ("Country & language", None, {"placeholder": "United States, English"})], [0, 0], "seo-plan")
    settings(w, [240, 0])
    code(w, "Build AI request", """const s = $json; const cfg = s.config;
return { json: { seed: s['Seed keyword'], body: """ + "{ model: cfg.model, response_format: { type: 'json_object' }, temperature: 0.5, messages: [{ role: 'system', content: 'You are a senior SEO strategist. Keyword ideas are suggestions to validate in an SEO tool; do not invent search volumes.' }, { role: 'user', content: `Seed: ${s['Seed keyword']}. Site: ${s['Website / business']}. Audience: ${s['Target audience'] || 'general'}. Market: ${s['Country & language'] || 'US, English'}.\\nReturn JSON {\"clusters\":[{\"cluster\":\"\",\"intent\":\"Informational|Commercial|Transactional\",\"primary_keyword\":\"\",\"secondary_keywords\":\"comma list\",\"title\":\"\",\"angle\":\"\",\"outline\":\"H2s separated by |\",\"faqs\":\"3 questions separated by |\",\"internal_links\":\"\"}]} with 6 clusters.` }] }" + """ } };""", [480, 0], each=True)
    openai(w, "AI plans clusters", [720, 0])
    code(w, "One row per brief", """let c = []; try { c = JSON.parse($json.choices[0].message.content).clusters || []; } catch (e) {}
const seed = $('Build AI request').first().json.seed;
return c.map(x => ({ json: { Date: new Date().toISOString().slice(0, 10), Seed: seed, Cluster: x.cluster, Intent: x.intent, 'Primary keyword': x.primary_keyword,
  'Secondary keywords': x.secondary_keywords, Title: x.title, Angle: x.angle, Outline: x.outline, FAQs: x.faqs, 'Internal links': x.internal_links, Status: 'Brief' } }));""", [960, 0])
    sheet_append(w, "Save to SEO Briefs", "SEO Briefs", [1200, 0])
    w.chain("SEO form", "Settings", "Build AI request", "AI plans clusters", "One row per brief", "Save to SEO Briefs")
    files["seo-briefs"] = w
    TESTS["seo-briefs"] = {"trigger": [{"Seed keyword": "invoice automation", "Website / business": "SaaS", "Target audience": "SMBs", "Country & language": "US"}],
                           "ai": {"clusters": [{"cluster": "c", "intent": "Informational", "primary_keyword": "k", "secondary_keywords": "a,b", "title": "t", "angle": "a", "outline": "x|y", "faqs": "q", "internal_links": "l"}] * 6}}

    # ---------- K: Competitor monitor ----------
    w = WF("Flowcrate · AI Competitor Website Monitor")
    intro(w, "🕵️ AI Competitor Website Monitor", "Every morning the workflow checks the competitor pages in your `Competitors` tab (pricing, homepage, features…). If a page changed, "
          "AI explains **what changed and why it matters** and emails you a digest. The latest snapshot is saved for tomorrow's comparison.", "OpenAI, Google Sheets, Gmail", "`Competitors`")
    schedule(w, "Every morning", 7, [0, -100]); manual(w, [0, 100])
    settings(w, [240, 0], "  myProduct: 'Describe your product in one line',\n")
    sheet_read(w, "Read Competitors", "Competitors", [480, 0])
    code(w, "Only rows with URL", "return $input.all().filter(i => i.json.URL && i.json.ID).map(i => ({ json: i.json }));", [720, 0])
    w.add("Fetch page", "httpRequest", 4.2, {"url": "={{ $json.URL }}", "options": {"response": {"response": {"responseFormat": "text"}}, "timeout": 20000}}, [960, 0],
          onError="continueRegularOutput")
    code(w, "Compare with last snapshot", """const rows = $('Only rows with URL').all();
return $input.all().map((item, i) => {
  const r = rows[i].json; const html = String(item.json.data || '');
  const text = html.replace(/<script[\\s\\S]*?<\\/script>|<style[\\s\\S]*?<\\/style>/gi, ' ').replace(/<[^>]+>/g, ' ').replace(/\\s+/g, ' ').trim().slice(0, 4500);
  const old = String(r['Last snapshot'] || '');
  const changed = !!text && !!old && text !== old;
  return { json: { ID: r.ID, Name: r.Name || r.URL, URL: r.URL, oldText: old, newText: text, changed, first: !old && !!text }, pairedItem: { item: i } };
});""", [1200, 0])
    code(w, "Snapshot row", """return $input.all().filter(i => i.json.newText).map((i, n) => ({ json: { ID: i.json.ID, 'Last snapshot': i.json.newText,
  'Last checked': new Date().toISOString().slice(0, 10), 'Last change': i.json.changed ? new Date().toISOString().slice(0, 10) : undefined } }));""", [1440, -160])
    sheet_update(w, "Save snapshot", "Competitors", "ID", [1680, -160])
    if_true(w, "Changed?", "={{ $json.changed }}", [1440, 120])
    code(w, "Build AI request", """const cfg = $('Settings').first().json.config;
return { json: { Name: $json.Name, URL: $json.URL, body: """ + "{ model: cfg.model, response_format: { type: 'json_object' }, temperature: 0.2, messages: [{ role: 'system', content: `You are a competitive-intelligence analyst for: ${cfg.myProduct}.` }, { role: 'user', content: `Page: ${$json.URL}\\nBEFORE:\\n${$json.oldText}\\n\\nAFTER:\\n${$json.newText}\\n\\nReturn JSON {\"what_changed\":\"bullet-style, specific (prices, plans, features, messaging)\",\"why_it_matters\":\"1-2 sentences\",\"suggested_action\":\"one action\"}` }] }" + """ } };""", [1680, 120], each=True)
    openai(w, "AI explains change", [1920, 120])
    code(w, "Digest", """const parts = $input.all().map((item, i) => { const src = $('Build AI request').all()[i].json; let a = {};
  try { a = JSON.parse(item.json.choices[0].message.content); } catch (e) {}
  return `■ ${src.Name} (${src.URL})\\nWhat changed: ${a.what_changed}\\nWhy it matters: ${a.why_it_matters}\\nAction: ${a.suggested_action}`; });
return [{ json: { count: parts.length, text: parts.join('\\n\\n') } }];""", [2160, 120])
    gmail_send(w, "Email digest", "={{ $('Settings').first().json.config.ownerEmail }}", "=🕵️ {{ $json.count }} competitor page(s) changed", "={{ $json.text }}", [2400, 120])
    w.link("Every morning", "Settings"); w.link("Run manually", "Settings")
    w.chain("Settings", "Read Competitors", "Only rows with URL", "Fetch page", "Compare with last snapshot")
    w.link("Compare with last snapshot", "Snapshot row"); w.link("Snapshot row", "Save snapshot"); w.link("Compare with last snapshot", "Changed?")
    w.chain("Changed?", "Build AI request", "AI explains change", "Digest", "Email digest")
    files["competitor-monitor"] = w
    TESTS["competitor-monitor"] = {"rows": {"Competitors": [{"ID": "C1", "Name": "Rival", "URL": "https://rival.com/pricing", "Last snapshot": "Pro plan $29"}]},
                                   "http": "<html><body>Pro plan $39</body></html>", "ai": {"what_changed": "Pro $29→$39", "why_it_matters": "w", "suggested_action": "a"}}

    # ---------- L: Sales call prep ----------
    w = WF("Flowcrate · AI Sales Call Prep Brief")
    intro(w, "📞 AI Sales Call Prep Brief", "Before a sales call, enter the company and website → the workflow reads their site and emails you a one-page brief: what they do, likely pains, "
          "talking points, discovery questions, objection handling and an opening line.", "OpenAI, Gmail")
    form(w, "Call prep form", "Prep my sales call", "Brief arrives by email in about a minute.",
         [("Company", None, {"requiredField": True}), ("Website", None, {"requiredField": True}), ("Contact name & role", None, {}), ("Goal of the meeting", None, {"placeholder": "Book a pilot"})], [0, 0], "call-prep")
    settings(w, [240, 0], "  myOffer: 'What you sell, in one sentence',\n")
    w.add("Fetch website", "httpRequest", 4.2, {"url": "={{ $json.Website.startsWith('http') ? $json.Website : 'https://' + $json.Website }}",
                                                 "options": {"response": {"response": {"responseFormat": "text"}}, "timeout": 20000}}, [480, 0], onError="continueRegularOutput")
    code(w, "Build AI request", """const s = $('Settings').first().json; const cfg = s.config;
const text = String($json.data || '').replace(/<script[\\s\\S]*?<\\/script>|<style[\\s\\S]*?<\\/style>/gi, ' ').replace(/<[^>]+>/g, ' ').replace(/\\s+/g, ' ').slice(0, 7000);
return [{ json: { company: s.Company, body: """ + "{ model: cfg.model, response_format: { type: 'json_object' }, temperature: 0.4, messages: [{ role: 'system', content: `You prepare B2B sales calls. We sell: ${cfg.myOffer}. Base facts only on the website text; mark guesses as (assumption).` }, { role: 'user', content: `Company: ${s.Company} (${s.Website}). Contact: ${s['Contact name & role'] || 'n/a'}. Goal: ${s['Goal of the meeting'] || 'discovery'}.\\nWebsite text: ${text || '(unavailable)'}\\nReturn JSON {\"summary\":\"3 lines\",\"likely_pains\":[\"\"],\"talking_points\":[\"\"],\"questions\":[\"6 discovery questions\"],\"objections\":[{\"objection\":\"\",\"response\":\"\"}],\"opening_line\":\"\"}` }] }" + """ } }];""", [720, 0])
    openai(w, "AI writes brief", [960, 0])
    code(w, "Format brief", """let a = {}; try { a = JSON.parse($json.choices[0].message.content); } catch (e) {}
const L = (t, arr) => `${t}\\n` + (arr || []).map(x => '• ' + x).join('\\n');
const text = [`SUMMARY\\n${a.summary}`, L('LIKELY PAINS', a.likely_pains), L('TALKING POINTS', a.talking_points), L('QUESTIONS', a.questions),
  'OBJECTIONS\\n' + (a.objections || []).map(o => `• ${o.objection} → ${o.response}`).join('\\n'), `OPENING LINE\\n${a.opening_line}`].join('\\n\\n');
return [{ json: { company: $('Build AI request').first().json.company, text } }];""", [1200, 0])
    gmail_send(w, "Email me the brief", "={{ $('Settings').first().json.config.ownerEmail }}", "=📞 Call brief: {{ $json.company }}", "={{ $json.text }}", [1440, 0])
    w.chain("Call prep form", "Settings", "Fetch website", "Build AI request", "AI writes brief", "Format brief", "Email me the brief")
    files["call-prep"] = w
    TESTS["call-prep"] = {"trigger": [{"Company": "Acme", "Website": "acme.com", "Contact name & role": "Bob, CTO", "Goal of the meeting": "pilot"}],
                          "ai": {"summary": "s", "likely_pains": ["p"], "talking_points": ["t"], "questions": ["q"], "objections": [{"objection": "price", "response": "roi"}], "opening_line": "o"}}

    # ---------- M: Weekly KPI report ----------
    w = WF("Flowcrate · AI Weekly KPI Report")
    intro(w, "📊 AI Weekly KPI Report", "Keep one row per week in the `KPIs` tab (revenue, orders, ad spend, leads, visitors…). Every Monday the AI compares the last weeks and emails "
          "a short CEO-style report: headline, wins, concerns and 3 concrete actions.", "OpenAI, Google Sheets, Gmail", "`KPIs`")
    schedule(w, "Every Monday", 9, [0, -100]); manual(w, [0, 100])
    w.nodes[-2]["parameters"] = {"rule": {"interval": [{"field": "weeks", "triggerAtDay": [1], "triggerAtHour": 9}]}}
    settings(w, [240, 0])
    sheet_read(w, "Read KPIs", "KPIs", [480, 0])
    code(w, "Build AI request", """const cfg = $('Settings').first().json.config;
const rows = $input.all().map(i => i.json).filter(r => r.Week).slice(-8);
return [{ json: { body: """ + "{ model: cfg.model, response_format: { type: 'json_object' }, temperature: 0.3, messages: [{ role: 'system', content: `You are a sharp business analyst for ${cfg.businessName}. Use only the numbers given; compute week-over-week changes.` }, { role: 'user', content: `Last weeks (oldest→newest):\\n${JSON.stringify(rows)}\\nReturn JSON {\"headline\":\"one sentence\",\"wins\":[\"\"],\"concerns\":[\"\"],\"actions\":[\"3 specific actions\"],\"metrics\":[{\"name\":\"\",\"this_week\":\"\",\"change\":\"+x% vs last week\"}]}` }] }" + """, weeks: rows.length } }];""", [720, 0])
    openai(w, "AI analyses", [960, 0])
    code(w, "Format report", """let a = {}; try { a = JSON.parse($json.choices[0].message.content); } catch (e) {}
const esc = s => String(s ?? '').replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
const li = arr => '<ul>' + (arr || []).map(x => `<li>${esc(x)}</li>`).join('') + '</ul>';
const html = `<div style="font-family:Arial,sans-serif;max-width:620px"><h2>${esc(a.headline)}</h2>
<table style="border-collapse:collapse;width:100%">${(a.metrics || []).map(m => `<tr><td style="padding:6px;border-bottom:1px solid #eee">${esc(m.name)}</td><td style="padding:6px;border-bottom:1px solid #eee"><b>${esc(m.this_week)}</b></td><td style="padding:6px;border-bottom:1px solid #eee">${esc(m.change)}</td></tr>`).join('')}</table>
<h3>Wins</h3>${li(a.wins)}<h3>Concerns</h3>${li(a.concerns)}<h3>Actions this week</h3>${li(a.actions)}</div>`;
return [{ json: { subject: '📊 Weekly report: ' + (a.headline || ''), html } }];""", [1200, 0])
    gmail_send(w, "Email report", "={{ $('Settings').first().json.config.ownerEmail }}", "={{ $json.subject }}", "={{ $json.html }}", [1440, 0], html=True)
    w.link("Every Monday", "Settings"); w.link("Run manually", "Settings")
    w.chain("Settings", "Read KPIs", "Build AI request", "AI analyses", "Format report", "Email report")
    files["kpi-report"] = w
    TESTS["kpi-report"] = {"rows": {"KPIs": [{"Week": "2026-W46", "Revenue": 1000}, {"Week": "2026-W47", "Revenue": 1200}]},
                           "ai": {"headline": "Revenue up 20%", "wins": ["w"], "concerns": ["c"], "actions": ["a"], "metrics": [{"name": "Revenue", "this_week": "1200", "change": "+20%"}]}}

    # ---------- N: Review responder ----------
    w = WF("Flowcrate · AI Review Responder")
    intro(w, "⭐ AI Review Responder", "Paste or import customer reviews (Google, Trustpilot, Amazon, app stores) into `Reviews` with Status **New** → every hour the AI writes an on-brand reply, "
          "tags sentiment and the issue, and alerts you about negative reviews that need personal attention.", "OpenAI, Google Sheets, Gmail", "`Reviews`")
    schedule(w, "Every hour", 0, [0, -100], every_hours=1); manual(w, [0, 100])
    settings(w, [240, 0], "  signOff: 'The Team',\n  maxPerRun: 20,\n")
    sheet_read(w, "Read Reviews", "Reviews", [480, 0])
    code(w, "Pick new reviews", """const cfg = $('Settings').first().json.config;
return $input.all().filter(i => String(i.json.Status || '').toLowerCase() === 'new' && i.json.Review).slice(0, cfg.maxPerRun).map(i => ({ json: { ...i.json, body: """ + "{ model: cfg.model, response_format: { type: 'json_object' }, temperature: 0.5, messages: [{ role: 'system', content: `You reply to customer reviews for ${cfg.businessName}. Warm, specific, never defensive, no discounts or legal promises. Sign off: ${cfg.signOff}.` }, { role: 'user', content: `Platform: ${i.json.Platform}. Rating: ${i.json.Rating}/5. Customer: ${i.json.Customer}. Review: ${i.json.Review}\\nReturn JSON {\"sentiment\":\"Positive|Neutral|Negative\",\"issue_tag\":\"Shipping|Quality|Support|Price|Other|None\",\"reply\":\"under 80 words\",\"needs_attention\":boolean}` }] }" + """ } }));""", [720, 0])
    openai(w, "AI writes reply", [960, 0])
    code(w, "Read reply", """return $input.all().map((item, i) => { const r = $('Pick new reviews').all()[i].json; let a = {};
  try { a = JSON.parse(item.json.choices[0].message.content); } catch (e) {}
  return { json: { ID: r.ID, Customer: r.Customer, Rating: r.Rating, Review: r.Review, ...a }, pairedItem: { item: i } }; });""", [1200, 0])
    code(w, "Row update", """return $input.all().map((i, n) => ({ json: { ID: i.json.ID, Sentiment: i.json.sentiment, 'Issue tag': i.json.issue_tag, 'Suggested reply': i.json.reply,
  Status: 'Reply drafted' }, pairedItem: { item: n } }));""", [1440, -120])
    sheet_update(w, "Update Reviews", "Reviews", "ID", [1680, -120])
    if_true(w, "Needs attention?", "={{ $json.needs_attention }}", [1440, 120])
    gmail_send(w, "Alert me", "={{ $('Settings').first().json.config.ownerEmail }}", "=⚠️ {{ $json.Rating }}★ review from {{ $json.Customer }} needs you",
               "=Review: {{ $json.Review }}\nIssue: {{ $json.issue_tag }}\n\nSuggested reply:\n{{ $json.reply }}", [1680, 120])
    w.link("Every hour", "Settings"); w.link("Run manually", "Settings")
    w.chain("Settings", "Read Reviews", "Pick new reviews", "AI writes reply", "Read reply")
    w.link("Read reply", "Row update"); w.link("Row update", "Update Reviews"); w.link("Read reply", "Needs attention?"); w.link("Needs attention?", "Alert me")
    files["review-responder"] = w
    TESTS["review-responder"] = {"rows": {"Reviews": [{"ID": "V1", "Platform": "Google", "Rating": 2, "Customer": "Sam", "Review": "Late delivery", "Status": "New"}]},
                                 "ai": {"sentiment": "Negative", "issue_tag": "Shipping", "reply": "Sorry Sam...", "needs_attention": True}}

    # ---------- O: Translator ----------
    w = WF("Flowcrate · AI Multilingual Content Translator")
    intro(w, "🌍 AI Multilingual Content Translator", "Put product descriptions, emails, captions or UI strings in the `Translations` tab (Status **New**) → the AI translates each row into all your "
          "target languages, keeping tone, formatting and placeholders like {name} untouched → columns filled, Status **Done**.", "OpenAI, Google Sheets", "`Translations`")
    manual(w, [0, 0])
    settings(w, [240, 0], "  languages: ['Spanish', 'French', 'German', 'Portuguese', 'Arabic'],  // must match the column names in the sheet\n  tone: 'natural, friendly, marketing-ready',\n  maxPerRun: 30,\n")
    sheet_read(w, "Read Translations", "Translations", [480, 0])
    code(w, "Pick new rows", """const cfg = $('Settings').first().json.config;
return $input.all().filter(i => String(i.json.Status || '').toLowerCase() === 'new' && i.json['Source text']).slice(0, cfg.maxPerRun).map(i => ({ json: { ID: i.json.ID, body: """ + "{ model: cfg.model, response_format: { type: 'json_object' }, temperature: 0.2, messages: [{ role: 'system', content: `You are a professional translator. Tone: ${cfg.tone}. Keep HTML tags, line breaks, emojis and placeholders like {name} or {{order_id}} exactly as they are.` }, { role: 'user', content: `Context: ${i.json.Context || 'general'}\\nText: ${i.json['Source text']}\\nReturn JSON {\"translations\":{${cfg.languages.map(l => `\"${l}\":\"\"`).join(',')}}}` }] }" + """ } }));""", [720, 0])
    openai(w, "AI translates", [960, 0])
    code(w, "Row update", """const langs = $('Settings').first().json.config.languages;
return $input.all().map((item, i) => { const id = $('Pick new rows').all()[i].json.ID; let t = {};
  try { t = JSON.parse(item.json.choices[0].message.content).translations || {}; } catch (e) {}
  const row = { ID: id, Status: 'Done' }; for (const l of langs) row[l] = t[l] || ''; return { json: row, pairedItem: { item: i } }; });""", [1200, 0])
    sheet_update(w, "Update Translations", "Translations", "ID", [1440, 0])
    w.chain("Run manually", "Settings", "Read Translations", "Pick new rows", "AI translates", "Row update", "Update Translations")
    files["translator"] = w
    TESTS["translator"] = {"rows": {"Translations": [{"ID": "X1", "Source text": "Hello {name}!", "Status": "New"}]},
                           "ai": {"translations": {"Spanish": "¡Hola {name}!", "French": "Bonjour {name} !", "German": "Hallo {name}!", "Portuguese": "Olá {name}!", "Arabic": "مرحبا {name}!"}}}
    return files
