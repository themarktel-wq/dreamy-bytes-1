# Payment Due Reminder (C04): client reminders + overdue digest. Run: python3 build.py <outdir>
import sys, os, json
sys.path.insert(0, '..')
from g import *
import g
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
SH = lambda: {'googleSheetsOAuth2Api': {'id': '', 'name': 'Google Sheets account'}}
CFG = dict(businessName='Your Travel Agency', agentName='Your Name', agentEmail='you@yourdomain.com', emailFrom='you@yourdomain.com', sheetId='PASTE-YOUR-GOOGLE-SHEET-ID', reminderDays='7,3,0', currency='$',
  paymentInstructions='You can pay by [bank transfer / card link / other]. Please reply if you have already paid or need to change the date.', sendToClients='yes')
EVAL = r"""
const c = $('Config').first().json; const cur = String(c.currency || '$'); const DAY = 864e5;
const stages = String(c.reminderDays || '').split(',').map(s => Number(s.trim())).filter(n => Number.isInteger(n) && n >= 0).sort((a, b) => a - b);
const parse = s => { const m = String(s || '').trim().match(/^(\d{4})-(\d{2})-(\d{2})/); if (!m) return null; const t = Date.UTC(+m[1], +m[2] - 1, +m[3]); return isNaN(t) ? null : t; };
const now = new Date(); const today = Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate()); const todayStr = new Date(today).toISOString().slice(0, 10);
const money = x => cur + (Math.round(x * 100) / 100).toFixed(2);
const first = s => String(s || '').trim().split(/\s+/)[0] || 'there';
const out = []; const overdue = [];
for (const r of $input.all().map(i => i.json)) {
  if (!r || !r.payment_id) continue;
  if (/^(y|yes|paid|true|1)$/i.test(String(r.paid || '').trim())) continue;
  const due = parse(r.due_date), amt = Number(r.amount);
  if (due === null || !(amt > 0)) continue;
  const days = Math.round((due - today) / DAY);
  const email = String(r.email || '').trim(); const ok = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
  if (days < 0) { overdue.push({ days: -days, r, amt, email: ok ? email : '(no valid email)' }); continue; }
  if (String(c.sendToClients).toLowerCase() !== 'yes' || !ok) continue;
  const sent = String(r.reminders_sent || '').split(',').map(s => s.trim()).filter(s => s !== '');
  const cand = stages.filter(s => s >= days && !sent.includes(String(s)));
  if (!cand.length) continue;
  const stage = cand[0];
  const all = Array.from(new Set(sent.concat(stages.filter(s => s >= stage).map(String))));
  const when = days === 0 ? 'today' : (days === 1 ? 'tomorrow' : 'in ' + days + ' days (' + String(r.due_date).slice(0, 10) + ')');
  out.push({ json: { kind: 'client', payment_id: String(r.payment_id), to: email, stage, days, subject: 'Payment reminder: ' + (r.trip || 'your trip') + ' (' + (days === 0 ? 'due today' : 'due ' + String(r.due_date).slice(0, 10)) + ')',
    text: 'Hi ' + first(r.client) + ', a friendly reminder that your payment of ' + money(amt) + ' for ' + (r.trip || 'your trip') + ' is due ' + when + '.\n\n' + c.paymentInstructions + '\n\nThank you,\n' + c.agentName + ', ' + c.businessName, reminders_sent: all.join(','), today: todayStr } });
}
if (overdue.length) {
  overdue.sort((a, b) => b.days - a.days);
  const lines = overdue.map(o => '- ' + (o.r.client || '?') + ' | ' + (o.r.trip || '') + ' | ' + money(o.amt) + ' | due ' + String(o.r.due_date).slice(0, 10) + ' | ' + o.days + ' day' + (o.days === 1 ? '' : 's') + ' overdue | ' + o.email);
  const total = overdue.reduce((s, o) => s + o.amt, 0);
  out.push({ json: { kind: 'digest', count: overdue.length, total, to: c.agentEmail, subject: 'Overdue client payments: ' + overdue.length + ' (' + money(total) + ')', text: 'Overdue payments as of ' + todayStr + ' (' + overdue.length + ', total ' + money(total) + '):\n\n' + lines.join('\n') + '\n\nContact these clients yourself. Mark a payment as paid in the sheet (paid = yes) to remove it from this list.' } });
}
return out;
"""
READ = N('Read Payments', 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'read', 'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'}, 'sheetName': {'__rl': True, 'value': 'Payments', 'mode': 'name'}, 'options': {}}, SH())
MARK = N('Mark reminded', 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'update', 'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'}, 'sheetName': {'__rl': True, 'value': 'Payments', 'mode': 'name'},
  'columns': {'mappingMode': 'defineBelow', 'value': {'payment_id': "={{ $('Evaluate payments').item.json.payment_id }}", 'reminders_sent': "={{ $('Evaluate payments').item.json.reminders_sent }}", 'last_reminded': "={{ $('Evaluate payments').item.json.today }}"}, 'matchingColumns': ['payment_id'], 'schema': []}, 'options': {}}, SH())
SETUP = ['Create a Google Sheet with a tab named Payments using the header row in sample/payments-sample.csv (or import payments-sample.xlsx). Copy the sheet ID from its URL into the Config node (sheetId). Dates are YYYY-MM-DD (format the column as plain text). Mark a payment paid by typing yes in the paid column.',
  'Columns: payment_id (unique), client, email, phone, trip, amount, due_date, paid, reminders_sent and last_reminded (the last two are filled in by the workflow).',
  'In Config set your agency and agent name, agentEmail (where the overdue list goes), emailFrom, reminderDays (days before the due date, default 7,3,0), currency and paymentInstructions (the text clients see).',
  'Attach credentials on nodes with a warning icon: Google Sheets OAuth2 and your SMTP account.',
  'Set sendToClients to no while you test: you then receive only the overdue digest. Run once with Execute workflow, check the emails and only then activate. Clients must have agreed to receive payment reminders; rules vary by country. Reminders are not a legal demand for payment.']
A('01', 'paymentdue', 'Payment Due Reminder: client reminders and overdue chase list', 'Travel',
  'Runs every day at 08:00. Reads your Payments sheet, emails each client a reminder 7, 3 and 0 days before a payment is due (editable, never the same stage twice) and emails you one list of overdue payments. Writes the reminder stages back to the sheet.',
  ('cron', {'field': 'days', 'daysInterval': 1, 'triggerAtHour': 8, 'triggerAtMinute': 0}),
  [cfg(**CFG), READ, code('Evaluate payments', EVAL),
   iff("$json.kind === 'digest'", [mail('Email overdue list to agent', '$json.to', '$json.subject', '$json.text')],
     [mail('Email client reminder', '$json.to', '$json.subject', '$json.text'), MARK])], {}, SETUP)
os.makedirs(os.path.join(OUT, 'workflows'), exist_ok=True)
for a in g.AUTOS:
    wf = g.build(a)
    for n in wf['nodes']:
        if n['type'] == 'n8n-nodes-base.googleSheets' and n['parameters'].get('operation') == 'read': n['alwaysOutputData'] = True
    json.dump(wf, open(os.path.join(OUT, 'workflows', 'payment-due-reminder.json'), 'w'), indent=1, ensure_ascii=False)
print('built')
