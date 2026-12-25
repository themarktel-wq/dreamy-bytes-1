"""Shared n8n helpers + workflow builders for the Digi Vault setup (Settings/AI request/parse nodes, chat widget, sheet template)."""
import os
import sys
import uuid

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, "tools"))
import n8n_workflows as N  # noqa: E402

SAMPLE_ROWS = {}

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
           "Digi Vault · digivault.io", [-120, -520], 600, 460, 4)



WIDGET = """<!-- Digi Vault chat widget. 1) Paste your n8n Production webhook URL below. 2) Paste this whole block before </body> on your site. -->
<script>window.DV_CHAT = { url: 'PASTE_YOUR_N8N_WEBHOOK_URL', title: '__TITLE__', greeting: '__GREETING__', accent: '#111113' __ORDER__};</script>
<style>
#anc-btn{position:fixed;right:20px;bottom:20px;z-index:9999;width:56px;height:56px;border-radius:50%;border:0;background:var(--anc,#111113);color:#fff;cursor:pointer;box-shadow:0 12px 30px -8px rgba(0,0,0,.35);font:600 22px system-ui}
#anc{position:fixed;right:20px;bottom:88px;z-index:9999;width:min(380px,calc(100vw - 40px));height:min(540px,calc(100vh - 120px));display:none;flex-direction:column;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 30px 70px -20px rgba(0,0,0,.4);font:14px/1.45 system-ui,sans-serif;color:#111113}
#anc.on{display:flex}#anc header{background:var(--anc,#111113);color:#fff;padding:14px 16px;font-weight:600}#anc header small{display:block;font-weight:400;opacity:.75}
#anc-log{flex:1;overflow:auto;padding:14px;display:flex;flex-direction:column;gap:8px;background:#F1EFEA}
.anc-m{max-width:82%;padding:9px 12px;border-radius:14px;white-space:pre-wrap}.anc-b{align-self:flex-start;background:#fff;border:1px solid #E3E8E3}.anc-u{align-self:flex-end;background:var(--anc,#111113);color:#fff}
#anc form{display:flex;gap:8px;padding:10px;border-top:1px solid #E3E8E3}#anc input{flex:1;border:1px solid #D5DDD6;border-radius:10px;padding:10px;font:inherit}
#anc button[type=submit]{border:0;border-radius:10px;background:var(--anc,#111113);color:#fff;padding:0 14px;font:inherit;cursor:pointer}
</style>
<button id="anc-btn" aria-label="Open chat">✦</button>
<div id="anc" role="dialog" aria-label="Chat"><header><span id="anc-t"></span><small>AI assistant · a person can take over</small></header><div id="anc-log" aria-live="polite"></div>
<form><input id="anc-in" placeholder="Type your message…" autocomplete="off" required><button type="submit">Send</button></form></div>
<script>
(function(){
  const C = window.DV_CHAT, box = document.getElementById('anc'), log = document.getElementById('anc-log'), input = document.getElementById('anc-in');
  document.documentElement.style.setProperty('--anc', C.accent); document.getElementById('anc-t').textContent = C.title;
  const sessionId = (crypto.randomUUID && crypto.randomUUID()) || String(Date.now()); const history = [];
  const add = (t, who) => { const m = document.createElement('div'); m.className = 'anc-m ' + (who === 'user' ? 'anc-u' : 'anc-b'); m.textContent = t; log.appendChild(m); log.scrollTop = log.scrollHeight; };
  document.getElementById('anc-btn').onclick = () => { box.classList.toggle('on'); if (!log.children.length) add(C.greeting, 'bot'); input.focus(); };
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
            c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="17171A")
        for i, name in enumerate(h, 1):
            ws.column_dimensions[ws.cell(1, i).column_letter].width = max(12, min(40, len(name) + 10))
        ws.freeze_panes = "A2"
    wb.save(path)




NEEDS_GMAIL = "OpenAI key, Google Sheets, Gmail"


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
    if s.get("draft"):
        to, sub, msg = s["draft"]
        w.add("Create Gmail draft", "gmail", 2.1, {"resource": "draft", "subject": sub, "message": msg, "options": {"sendTo": to}}, [1200, 460])
        w.link("Shape row", "Create Gmail draft")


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
    w = N.WF(f"Digi Vault · {p['name']}")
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


