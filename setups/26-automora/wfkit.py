"""Shared n8n helpers for the Automora setup (Settings/AI request/parse nodes, chat widget, sheet template)."""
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
           "Automora · automora.io", [-120, -520], 600, 460, 4)



WIDGET = """<!-- Automora chat widget. 1) Paste your n8n Production webhook URL below. 2) Paste this whole block before </body> on your site. -->
<script>window.AM_CHAT = { url: 'PASTE_YOUR_N8N_WEBHOOK_URL', title: '__TITLE__', greeting: '__GREETING__', accent: '#17171A' __ORDER__};</script>
<style>
#amc-btn{position:fixed;right:20px;bottom:20px;z-index:9999;width:56px;height:56px;border-radius:50%;border:0;background:var(--amc,#17171A);color:#fff;cursor:pointer;box-shadow:0 12px 30px -8px rgba(0,0,0,.35);font:600 22px system-ui}
#amc{position:fixed;right:20px;bottom:88px;z-index:9999;width:min(380px,calc(100vw - 40px));height:min(540px,calc(100vh - 120px));display:none;flex-direction:column;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 30px 70px -20px rgba(0,0,0,.4);font:14px/1.45 system-ui,sans-serif;color:#17171A}
#amc.on{display:flex}#amc header{background:var(--amc,#17171A);color:#fff;padding:14px 16px;font-weight:600}#amc header small{display:block;font-weight:400;opacity:.75}
#amc-log{flex:1;overflow:auto;padding:14px;display:flex;flex-direction:column;gap:8px;background:#F1EFEA}
.amc-m{max-width:82%;padding:9px 12px;border-radius:14px;white-space:pre-wrap}.amc-b{align-self:flex-start;background:#fff;border:1px solid #E3E8E3}.amc-u{align-self:flex-end;background:var(--amc,#17171A);color:#fff}
#amc form{display:flex;gap:8px;padding:10px;border-top:1px solid #E3E8E3}#amc input{flex:1;border:1px solid #D5DDD6;border-radius:10px;padding:10px;font:inherit}
#amc button[type=submit]{border:0;border-radius:10px;background:var(--amc,#17171A);color:#fff;padding:0 14px;font:inherit;cursor:pointer}
</style>
<button id="amc-btn" aria-label="Open chat">✦</button>
<div id="amc" role="dialog" aria-label="Chat"><header><span id="amc-t"></span><small>AI assistant · a person can take over</small></header><div id="amc-log" aria-live="polite"></div>
<form><input id="amc-in" placeholder="Type your message…" autocomplete="off" required><button type="submit">Send</button></form></div>
<script>
(function(){
  const C = window.AM_CHAT, box = document.getElementById('amc'), log = document.getElementById('amc-log'), input = document.getElementById('amc-in');
  document.documentElement.style.setProperty('--amc', C.accent); document.getElementById('amc-t').textContent = C.title;
  const sessionId = (crypto.randomUUID && crypto.randomUUID()) || String(Date.now()); const history = [];
  const add = (t, who) => { const m = document.createElement('div'); m.className = 'amc-m ' + (who === 'user' ? 'amc-u' : 'amc-b'); m.textContent = t; log.appendChild(m); log.scrollTop = log.scrollHeight; };
  document.getElementById('amc-btn').onclick = () => { box.classList.toggle('on'); if (!log.children.length) add(C.greeting, 'bot'); input.focus(); };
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


