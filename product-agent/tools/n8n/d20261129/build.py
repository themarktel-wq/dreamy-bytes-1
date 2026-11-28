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
CFG = dict(businessName='Your Repair Shop', ownerEmail='you@yourdomain.com', channel='email', reminderDays='1,3,7,14', finalDay='30', abandonedDay='60', digestLeadDays='14',
  storageFeeText='', shopPhone='555-0100', twilioSid='ACXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX', twilioFrom='+15550000000')
SETUP = ['Create a Google Sheet with a tab named Tickets using the header row in sheet-templates/Tickets.csv; paste its ID into the Config node (sheetId).',
  'In Config set your shop name and phone, owner email, channel (email default or sms), the reminder days, the day of the final notice (finalDay) and the day you treat an item as reviewable for abandonment (abandonedDay).',
  'storageFeeText is YOUR wording about storage fees or disposal (leave blank if you have none). The flow never invents a fee or a legal rule: abandoned-property rules vary by state and country, so check yours.',
  'Attach credentials on nodes with a warning icon: Google Sheets OAuth2, SMTP, and Twilio (HTTP Basic Auth) only for SMS. Dates are YYYY-MM-DD (plain text). Test with your own contact details first, then activate.']
DECIDE = r"""
const c = $('Config').first().json;
const todayD = new Date(); todayD.setUTCHours(0, 0, 0, 0); const today = todayD.toISOString().slice(0, 10);
const days = String(c.reminderDays).split(/[,;\s]+/).map(Number).filter(x => x > 0).sort((a, b) => a - b);
const FINAL = Number(c.finalDay), AB = Number(c.abandonedDay);
const dd = s => { const t = Date.parse(String(s || '').slice(0, 10) + 'T00:00:00Z'); return isNaN(t) ? null : Math.floor((todayD.getTime() - t) / 864e5); };
const addDays = (s, n) => new Date(Date.parse(String(s).slice(0, 10) + 'T00:00:00Z') + n * 864e5).toISOString().slice(0, 10);
const first = s => String(s || '').trim().split(/\s+/)[0] || 'there';
const out = [];
for (const r of $input.all().map(i => i.json)) {
  if (!r || !r.ticket_id) continue;
  const status = String(r.status || '').trim().toLowerCase();
  if (!['ready', 'final-notice-sent'].includes(status)) continue;
  const age = dd(r.ready_date); if (age === null) continue;
  const count = Number(r.reminders_sent) || 0; const log = String(r.contact_log || '');
  const email = String(r.email || '').trim(), phone = String(r.phone || '').trim();
  const channel = (c.channel === 'sms' && phone) ? 'sms' : (email ? 'email' : (phone ? 'sms' : 'none'));
  const base = { ticket_id: r.ticket_id, customer: r.customer, to_email: email, to_phone: phone, channel, status, reminders_sent: count, last_reminder: String(r.last_reminder || ''), contact_log: log };
  const addLog = (act) => (log ? log + ' | ' : '') + today + ' ' + act + ' via ' + channel;
  let item = null;
  if (status === 'final-notice-sent') {
    if (age >= AB) item = { ...base, action: 'abandon', channel: 'owner', status: 'abandoned-review', contact_log: (log ? log + ' | ' : '') + today + ' reached abandoned date: owner review', subject: 'Review: ' + r.device + ' (' + r.ticket_id + ') reached your abandoned date', text: r.customer + "'s " + r.device + ' (ticket ' + r.ticket_id + ') has been ready ' + age + ' days and a final notice was sent. It has reached your ' + AB + '-day date. Decide what to do under your own policy and local rules; this flow does not dispose of anything.' };
  } else if (channel !== 'none' && base.last_reminder !== today) {
    const abDate = addDays(r.ready_date, AB);
    if (age >= FINAL) item = { ...base, action: 'final', status: 'final-notice-sent', reminders_sent: count, last_reminder: today, contact_log: addLog('final notice'), subject: 'Final notice: your ' + r.device + ' is ready for collection',
      text: 'Hi ' + first(r.customer) + ', your ' + r.device + ' has been ready for collection at ' + c.businessName + ' since ' + String(r.ready_date).slice(0, 10) + '. Please collect it by ' + abDate + '. ' + (c.storageFeeText ? c.storageFeeText + ' ' : '') + 'If you cannot come in, call us on ' + c.shopPhone + '.' };
    else if (count < days.length && age >= days[count]) item = { ...base, action: 'reminder', reminders_sent: count + 1, last_reminder: today, contact_log: addLog('reminder ' + (count + 1)), subject: 'Your ' + r.device + ' is ready',
      text: 'Hi ' + first(r.customer) + ', good news: your ' + r.device + ' is ready for collection at ' + c.businessName + '. Please pick it up when you can, or call us on ' + c.shopPhone + ' if you need a different time.' };
  }
  if (item) out.push({ json: item });
}
return out;
"""
MARK = lambda nm: sheet_update(nm, 'Tickets', 'ticket_id', {'ticket_id': "$('Decide').item.json.ticket_id", 'status': "$('Decide').item.json.status", 'reminders_sent': "$('Decide').item.json.reminders_sent", 'last_reminder': "$('Decide').item.json.last_reminder", 'contact_log': "$('Decide').item.json.contact_log"})
A('01', 'daily-reminders', 'Pickup Nudge 1: ready-device reminders, final notice and abandoned-date flag', 'Operations', 'Runs every morning. Reads your Tickets sheet, sends reminders at the days you define, a final notice with your own storage wording, and flags tickets that reach your abandoned date for YOUR review. Every contact is logged to the sheet.',
  cron(9, 0), [cfg(**CFG), sheet_read('Read Tickets', 'Tickets'), code('Decide', DECIDE),
   iff("$json.action === 'abandon'", [owner_mail('Alert owner', '$json.subject', '$json.text'), MARK('Mark abandoned-review')],
     [iff("$json.channel === 'sms'", [twilio('Send SMS', '$json.to_phone', '$json.text'), MARK('Mark sent (sms)')], [mail('Send email', '$json.to_email', '$json.subject', '$json.text'), MARK('Mark sent (email)')])])], {}, SETUP)
DIGEST = r"""
const c = $('Config').first().json;
const todayD = new Date(); todayD.setUTCHours(0, 0, 0, 0);
const dd = s => { const t = Date.parse(String(s || '').slice(0, 10) + 'T00:00:00Z'); return isNaN(t) ? null : Math.floor((todayD.getTime() - t) / 864e5); };
const AB = Number(c.abandonedDay), LEAD = Number(c.digestLeadDays);
const rows = $input.all().map(i => i.json).filter(r => r && r.ticket_id);
const open = rows.filter(r => ['ready', 'final-notice-sent'].includes(String(r.status || '').trim().toLowerCase()) && dd(r.ready_date) !== null);
const near = open.filter(r => dd(r.ready_date) >= AB - LEAD).sort((a, b) => dd(b.ready_date) - dd(a.ready_date));
const review = rows.filter(r => String(r.status || '').trim().toLowerCase() === 'abandoned-review');
if (!near.length && !review.length) return [];
const L = ['Devices waiting for collection: ' + open.length];
if (near.length) { L.push(''); L.push('Within ' + LEAD + ' days of your ' + AB + '-day date (or past it):'); near.forEach(r => L.push('- ' + r.customer + ', ' + r.device + ' (ticket ' + r.ticket_id + '): ' + dd(r.ready_date) + ' days waiting, ' + (Number(r.reminders_sent) || 0) + ' reminders, status ' + r.status)); }
if (review.length) { L.push(''); L.push('Marked for your abandoned-device review:'); review.forEach(r => L.push('- ' + r.customer + ', ' + r.device + ' (ticket ' + r.ticket_id + ')')); }
return [{ json: { subject: 'Uncollected devices: ' + near.length + ' near your date, ' + review.length + ' to review', text: L.join('\n'), near: near.length, review: review.length } }];
"""
A('02', 'weekly-digest', 'Pickup Nudge 2: weekly digest of uncollected devices', 'Reporting', 'Every Monday it emails you the devices still waiting, those near or past your abandoned date and those flagged for review. Sends nothing when nothing needs attention.',
  weekly(1, 8), [cfg(**CFG), sheet_read('Read Tickets', 'Tickets'), code('Digest', DIGEST), owner_mail('Email digest', '$json.subject', '$json.text')], {}, SETUP)
os.makedirs(os.path.join(OUT, 'workflows'), exist_ok=True); names = {}
for a in g.AUTOS:
    wf = g.build(a)
    for n in wf['nodes']:
        if n['type'] == 'n8n-nodes-base.googleSheets' and n['parameters'].get('operation') == 'read': n['alwaysOutputData'] = True
    fn = 'pickup-nudge-%s-%s.json' % (a['num'], a['slug']); json.dump(wf, open(os.path.join(OUT, 'workflows', fn), 'w'), indent=1, ensure_ascii=False); names[a['slug']] = fn
json.dump(names, open('names.json', 'w')); print('built', len(names), 'workflows')
