# Builds the No-Show Shield workflows (5 files) + tests. Run: python3 build.py <outdir>
import sys, os, json, datetime
sys.path.insert(0, '..')
from g import *
import g
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
SH = lambda: {'googleSheetsOAuth2Api': {'id': '', 'name': 'Google Sheets account'}}
def sheet_update(name, tab, match, fields):
    return N(name, 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'update',
      'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'},
      'sheetName': {'__rl': True, 'value': tab, 'mode': 'name'},
      'columns': {'mappingMode': 'defineBelow', 'value': {k: '={{ ' + v + ' }}' for k, v in fields.items()}, 'matchingColumns': [match], 'schema': []}, 'options': {}}, SH())
def sheet_add(name, tab, fields):
    return N(name, 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'append',
      'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'},
      'sheetName': {'__rl': True, 'value': tab, 'mode': 'name'},
      'columns': {'mappingMode': 'defineBelow', 'value': {k: '={{ ' + v + ' }}' for k, v in fields.items()}, 'matchingColumns': [], 'schema': []}, 'options': {}}, SH())
def twilio(name, to_js, body_js):
    return N(name, 'n8n-nodes-base.httpRequest', 4.2, {'method': 'POST',
      'url': "={{ 'https://api.twilio.com/2010-04-01/Accounts/' + $('Config').first().json.twilioSid + '/Messages.json' }}",
      'authentication': 'genericCredentialType', 'genericAuthType': 'httpBasicAuth', 'sendBody': True, 'contentType': 'form-urlencoded', 'specifyBody': 'keypair',
      'bodyParameters': {'parameters': [{'name': 'To', 'value': '={{ ' + to_js + ' }}'}, {'name': 'From', 'value': "={{ $('Config').first().json.twilioFrom }}"}, {'name': 'Body', 'value': '={{ ' + body_js + ' }}'}]}, 'options': {}},
      {'httpBasicAuth': {'id': '', 'name': 'Twilio (Basic Auth: Account SID / Auth Token)'}})
def respond(name, html_js):
    return N(name, 'n8n-nodes-base.respondToWebhook', 1.1, {'respondWith': 'text', 'responseBody': '={{ ' + html_js + ' }}', 'options': {'responseHeaders': {'entries': [{'name': 'Content-Type', 'value': 'text/html; charset=utf-8'}]}}})
def owner_mail(name, subj_js, body_js): return mail(name, "$('Config').first().json.ownerEmail", subj_js, body_js)
def gmail_draft(name, to_js, subj_js, body_js):
    return N(name, 'n8n-nodes-base.gmail', 2.1, {'resource': 'draft', 'operation': 'create', 'subject': '={{ ' + subj_js + ' }}', 'message': '={{ ' + body_js + ' }}', 'options': {'sendTo': '={{ ' + to_js + ' }}'}}, {'gmailOAuth2': {'id': '', 'name': 'Gmail account'}})
CFG = dict(businessName='Your Studio', senderName='Your Name', ownerEmail='you@yourdomain.com', mode='draft', offsets='-3,0,7,14', currency='$', payInstructions='Payment details are on the invoice.', lateFeeText='', paidLink='')
SETUP = ['Create a Google Sheet with a tab named Invoices using the header row in sheet-templates/Invoices.csv; paste its ID into the Config node (sheetId).',
  'In Config set your name and business, owner email, currency, payment instructions and the reminder offsets (days relative to the due date; default -3,0,7,14).',
  'mode = draft (default) creates Gmail drafts for you to review and send; mode = send emails the client straight away through SMTP. Start with draft.',
  'lateFeeText is OPTIONAL and must match your contract: leave it blank unless your agreement allows a late fee. The flow never invents fees or interest.',
  'Attach credentials on nodes with a warning icon: Google Sheets OAuth2 and Gmail OAuth2 (draft mode) or SMTP (send mode). Dates are YYYY-MM-DD (plain text). Test with your own email first, then activate.']
DECIDE = r"""
const c = $('Config').first().json;
const todayD = new Date(); todayD.setUTCHours(0, 0, 0, 0); const today = todayD.toISOString().slice(0, 10);
const offs = String(c.offsets).split(/[,;\s]+/).filter(x => x !== '').map(Number).filter(x => !isNaN(x));
const days = s => { const t = Date.parse(String(s || '').slice(0, 10) + 'T00:00:00Z'); return isNaN(t) ? null : Math.floor((todayD.getTime() - t) / 864e5); };
const first = s => String(s || '').trim().split(/\s+/)[0] || 'there';
const out = [];
for (const r of $input.all().map(i => i.json)) {
  if (!r || !r.invoice_id) continue;
  if (String(r.status || 'unpaid').trim().toLowerCase() !== 'unpaid') continue;
  const d = days(r.due_date); const email = String(r.email || '').trim(); if (d === null || !email) continue;
  const stage = Number(r.reminder_stage) || 0; if (String(r.last_reminder || '') === today) continue;
  let idx = -1; for (let i = offs.length - 1; i >= stage; i--) { if (d >= offs[i]) { idx = i; break; } }
  if (idx < 0) continue;
  const amt = c.currency + Number(r.amount || 0).toFixed(2); const ref = r.invoice_ref || r.invoice_id; const due = String(r.due_date).slice(0, 10);
  const fee = c.lateFeeText ? ' ' + c.lateFeeText : ''; const sign = '\n\nThank you,\n' + c.senderName + '\n' + c.businessName;
  const tones = [
    { tone: 'heads-up', subject: 'Invoice ' + ref + ' is due on ' + due, text: 'Hi ' + first(r.client) + ',\n\nA friendly heads-up that invoice ' + ref + ' for ' + amt + ' is due on ' + due + '. ' + c.payInstructions + sign },
    { tone: 'due-today', subject: 'Invoice ' + ref + ' is due', text: 'Hi ' + first(r.client) + ',\n\nInvoice ' + ref + ' for ' + amt + ' is due (' + due + '). ' + c.payInstructions + ' If you have already paid, thank you and please ignore this note.' + sign },
    { tone: 'overdue', subject: 'Overdue: invoice ' + ref, text: 'Hi ' + first(r.client) + ',\n\nInvoice ' + ref + ' for ' + amt + ' was due on ' + due + ' and is now ' + d + ' days overdue. Could you let me know when I can expect payment? ' + c.payInstructions + fee + sign },
    { tone: 'final', subject: 'Final reminder: overdue invoice ' + ref, text: 'Hi ' + first(r.client) + ',\n\nThis is a final reminder that invoice ' + ref + ' for ' + amt + ' (due ' + due + ') is ' + d + ' days overdue. Please arrange payment this week or reply to tell me what is holding it up. ' + c.payInstructions + fee + sign }];
  const t = tones[Math.min(idx, tones.length - 1)];
  out.push({ json: { invoice_id: r.invoice_id, client: r.client, to_email: email, subject: t.subject, text: t.text, tone: t.tone, days_from_due: d, reminder_stage: idx + 1, last_reminder: today, reminder_log: (r.reminder_log ? r.reminder_log + ' | ' : '') + today + ' ' + t.tone } });
}
return out;
"""
MARK = lambda nm: sheet_update(nm, 'Invoices', 'invoice_id', {'invoice_id': "$('Decide').item.json.invoice_id", 'reminder_stage': "$('Decide').item.json.reminder_stage", 'last_reminder': "$('Decide').item.json.last_reminder", 'reminder_log': "$('Decide').item.json.reminder_log"})
A('01', 'daily-reminders', 'Invoice Chaser 1: reminder ladder for unpaid invoices', 'Finance', 'Runs every morning. For each unpaid invoice it sends (or drafts) a reminder that gets firmer as the invoice ages: heads-up before the due date, due-day note, overdue and final reminder. Paid invoices stop immediately. Every reminder is logged in the sheet.',
  cron(8, 30), [cfg(**CFG), sheet_read('Read Invoices', 'Invoices'), code('Decide', DECIDE),
   iff("$('Config').first().json.mode === 'send'", [mail('Send reminder', '$json.to_email', '$json.subject', '$json.text'), MARK('Mark sent')], [gmail_draft('Create Gmail draft', '$json.to_email', '$json.subject', '$json.text'), MARK('Mark drafted')])], {}, SETUP)
WEEK = r"""
const c = $('Config').first().json;
const todayD = new Date(); todayD.setUTCHours(0, 0, 0, 0);
const days = s => { const t = Date.parse(String(s || '').slice(0, 10) + 'T00:00:00Z'); return isNaN(t) ? null : Math.floor((todayD.getTime() - t) / 864e5); };
const open = $input.all().map(i => i.json).filter(r => r && r.invoice_id && String(r.status || 'unpaid').trim().toLowerCase() === 'unpaid' && days(r.due_date) !== null);
if (!open.length) return [];
const amt = r => Number(r.amount) || 0; const sum = a => a.reduce((s, r) => s + amt(r), 0); const m = v => c.currency + v.toFixed(2);
const notDue = open.filter(r => days(r.due_date) <= 0), b1 = open.filter(r => days(r.due_date) >= 1 && days(r.due_date) <= 14), b2 = open.filter(r => days(r.due_date) >= 15 && days(r.due_date) <= 30), b3 = open.filter(r => days(r.due_date) > 30);
const late = open.filter(r => days(r.due_date) > 0).sort((a, b) => amt(b) - amt(a)).slice(0, 5);
const L = ['Outstanding: ' + m(sum(open)) + ' across ' + open.length + ' invoice' + (open.length === 1 ? '' : 's'), 'Not yet due: ' + m(sum(notDue)) + ' (' + notDue.length + ')', 'Overdue 1-14 days: ' + m(sum(b1)) + ' (' + b1.length + ')', 'Overdue 15-30 days: ' + m(sum(b2)) + ' (' + b2.length + ')', 'Overdue 31+ days: ' + m(sum(b3)) + ' (' + b3.length + ')'];
if (late.length) { L.push(''); L.push('Largest overdue:'); late.forEach(r => L.push('- ' + r.client + ' ' + (r.invoice_ref || r.invoice_id) + ': ' + m(amt(r)) + ', ' + days(r.due_date) + ' days overdue')); }
return [{ json: { subject: 'Invoices outstanding: ' + m(sum(open)), text: L.join('\n'), total: sum(open), count: open.length } }];
"""
A('02', 'weekly-summary', 'Invoice Chaser 2: weekly outstanding summary', 'Reporting', 'Every Monday it emails you the total outstanding, how much is overdue by age and your five largest overdue invoices. Sends nothing when nothing is outstanding.',
  weekly(1, 8), [cfg(**CFG), sheet_read('Read Invoices', 'Invoices'), code('Summary', WEEK), owner_mail('Email summary', '$json.subject', '$json.text')], {}, SETUP)
os.makedirs(os.path.join(OUT, 'workflows'), exist_ok=True); names = {}
for a in g.AUTOS:
    wf = g.build(a)
    for n in wf['nodes']:
        if n['type'] == 'n8n-nodes-base.googleSheets' and n['parameters'].get('operation') == 'read': n['alwaysOutputData'] = True
    fn = 'invoice-chaser-%s-%s.json' % (a['num'], a['slug']); json.dump(wf, open(os.path.join(OUT, 'workflows', fn), 'w'), indent=1, ensure_ascii=False); names[a['slug']] = fn
json.dump(names, open('names.json', 'w')); print('built', len(names), 'workflows')
