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
CFG = dict(businessName='Your Recruiting Desk', recruiterName='Your Name', ownerEmail='you@yourdomain.com', tzOffset='+00:00', channel='email', replyUrl='https://YOUR-N8N-HOST/webhook/candidate-reply', noReplyHours='24', checkinAfterHours='24',
  twilioSid='ACXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX', twilioFrom='+15550000000', prepNote='Please arrive or log in 5 minutes early and have your CV to hand.')
SETUP = ['Create a Google Sheet with a tab named Interviews using the header row in sheet-templates/Interviews.csv; paste its ID into the Config node (sheetId).',
  'In Config set your name and business, recruiter email (where alerts go), your time zone offset (tzOffset, for example -05:00), channel (email default or sms), the no-reply window and your prepNote.',
  'Dates are YYYY-MM-DD and times are 24-hour HH:MM (format the columns as plain text).',
  'Attach credentials on nodes with a warning icon: Google Sheets OAuth2, SMTP, and Twilio (HTTP Basic Auth) only for SMS. Candidates must have agreed to be contacted: messaging and consent rules vary by region.',
  'Set replyUrl to the Production URL of workflow 2 (the confirm / cannot-attend link). Test with your own details before activating.']
NORM3 = "const raw=String(b.Body||b.body||'').trim().toUpperCase();const from=String(b.From||b.from||'').replace(/\\D/g,'').slice(-10);const intent=/^(Y|YES|CONFIRM|CONFIRMED|OK|OKAY)\\b/.test(raw)?'yes':(/^(N|NO|CANT|CAN'T|CANNOT|CANCEL)\\b/.test(raw)?'no':'other');return [{json:{from,raw:String(b.Body||b.body||'').trim(),intent}}];"
DECIDE = r"""
const c = $('Config').first().json; const now = Date.now();
const NR = Number(c.noReplyHours), CK = Number(c.checkinAfterHours);
const first = s => String(s || '').trim().split(/\s+/)[0] || 'there';
const out = [];
for (const r of $input.all().map(i => i.json)) {
  if (!r || !r.interview_id) continue;
  const status = String(r.status || '').trim().toLowerCase(); if (!['scheduled', 'confirmed'].includes(status)) continue;
  const start = new Date(String(r.date).slice(0, 10) + 'T' + String(r.time || '09:00').padStart(5, '0') + ':00' + c.tzOffset).getTime(); if (isNaN(start)) continue;
  const h = (start - now) / 36e5;
  const email = String(r.email || '').trim(), phone = String(r.phone || '').trim();
  const channel = (c.channel === 'sms' && phone) ? 'sms' : (email ? 'email' : (phone ? 'sms' : 'none'));
  const f = { confirm48_sent: String(r.confirm48_sent || ''), confirm4_sent: String(r.confirm4_sent || ''), checkin_sent: String(r.checkin_sent || ''), noreply_flag: String(r.noreply_flag || '') };
  const base = { interview_id: r.interview_id, candidate: r.candidate, to_email: email, to_phone: phone, channel, status, ...f };
  const when = String(r.date).slice(0, 10) + ' at ' + String(r.time || '').trim();
  const yes = c.replyUrl + '?id=' + encodeURIComponent(r.interview_id) + '&a=yes', no = c.replyUrl + '?id=' + encodeURIComponent(r.interview_id) + '&a=no';
  const role = (r.role || 'the role') + (r.company ? ' at ' + r.company : ''); const sign = '\n\n' + c.recruiterName + ', ' + c.businessName;
  let item = null;
  if (h <= -CK && !f.checkin_sent && channel !== 'none') item = { ...base, action: 'checkin', checkin_sent: 'yes', subject: 'How did your interview go?', text: 'Hi ' + first(r.candidate) + ', hope your interview for ' + role + ' went well. If you have a minute, reply and tell me how it felt or anything you would like me to pass on.' + sign };
  else if (h > 0 && h <= 4 && !f.confirm4_sent && channel !== 'none') item = { ...base, action: 'confirm4', confirm4_sent: 'yes', subject: 'Interview today: ' + when, text: status === 'confirmed' ? 'Hi ' + first(r.candidate) + ', a quick reminder: your interview for ' + role + ' is today (' + when + '). ' + c.prepNote + sign : 'Hi ' + first(r.candidate) + ', your interview for ' + role + ' is today (' + when + '). Please confirm you are still on: ' + yes + ' or tell me if you cannot make it: ' + no + '. Reply YES or NO by text if you prefer. ' + c.prepNote + sign };
  else if (status === 'scheduled' && h > 0 && h <= NR && f.confirm48_sent && !f.noreply_flag) item = { ...base, action: 'noreply', channel: 'owner', noreply_flag: 'yes', subject: 'No reply: ' + r.candidate + ' (' + when + ')', text: r.candidate + ' has not confirmed the interview for ' + role + ' on ' + when + ' (' + Math.round(h) + ' hours away). Consider a phone call. Contact: ' + (phone || email || 'n/a') + '.' };
  else if (status === 'scheduled' && h > 4 && h <= 48 && !f.confirm48_sent && channel !== 'none') item = { ...base, action: 'confirm48', confirm48_sent: 'yes', subject: 'Please confirm your interview on ' + when, text: 'Hi ' + first(r.candidate) + ', your interview for ' + role + ' is on ' + when + '. Please confirm you can make it: ' + yes + ' or tell me if you cannot: ' + no + '. Reply YES or NO by text if you prefer. ' + c.prepNote + sign };
  if (item) out.push({ json: item });
}
return out;
"""
MARK = lambda nm: sheet_update(nm, 'Interviews', 'interview_id', {'interview_id': "$('Decide').item.json.interview_id", 'confirm48_sent': "$('Decide').item.json.confirm48_sent", 'confirm4_sent': "$('Decide').item.json.confirm4_sent", 'checkin_sent': "$('Decide').item.json.checkin_sent", 'noreply_flag': "$('Decide').item.json.noreply_flag"})
A('01', 'timed-messages', 'Candidate Confirm 1: confirm, prep, no-reply alert and check-in', 'Recruiting', 'Runs every hour. Sends the confirmation request 48 hours before an interview, a reminder with prep 4 hours before, alerts you when a candidate has not replied within your window, and sends a check-in 24 hours after the interview.',
  ('cron', {'field': 'hours', 'hoursInterval': 1}), [cfg(**CFG), sheet_read('Read Interviews', 'Interviews'), code('Decide', DECIDE),
   iff("$json.channel === 'owner'", [owner_mail('Alert recruiter', '$json.subject', '$json.text'), MARK('Mark flag (owner)')],
     [iff("$json.channel === 'sms'", [twilio('Send SMS', '$json.to_phone', '$json.text'), MARK('Mark sent (sms)')], [mail('Send email', '$json.to_email', '$json.subject', '$json.text'), MARK('Mark sent (email)')])])], {}, SETUP + ['Dates and times use the tzOffset in Config.'])
CHECK2 = r"""
const q = $('Webhook').first().json.query || {};
const rows = $input.all().map(i => i.json);
const r = rows.find(x => x && String(x.interview_id) === String(q.id));
const a = String(q.a || '').toLowerCase();
if (!r || !['yes', 'no'].includes(a)) return [{ json: { ok: false, why: 'This link is not valid any more.' } }];
if (!['scheduled', 'confirmed'].includes(String(r.status || '').trim().toLowerCase())) return [{ json: { ok: false, why: 'This interview can no longer be changed from this link. Please contact your recruiter.' } }];
return [{ json: { ok: true, id: r.interview_id, answer: a, candidate: r.candidate, when: String(r.date).slice(0, 10) + ' at ' + String(r.time || '').trim(), role: r.role || '' } }];
"""
page = lambda t: "'<html><body style=\"font-family:sans-serif;text-align:center;padding:40px\"><h2>' + " + t + " + '</h2></body></html>'"
A('02', 'reply-link', 'Candidate Confirm 2: confirm / cannot-attend link', 'Recruiting', 'The links in the confirmation message land here. Confirming updates the sheet; saying they cannot attend marks the interview declined and emails you so you can reschedule.',
  ('webhook', 'candidate-reply'), [cfg(**CFG), sheet_read('Read Interviews', 'Interviews'), code('Check link', CHECK2),
   iff('!$json.ok', [respond('Page: invalid', page('$json.why'))],
     [iff("$json.answer === 'yes'", [sheet_update('Mark confirmed (link)', 'Interviews', 'interview_id', {'interview_id': '$json.id', 'status': "'confirmed'", 'reply': "'confirmed by link'"}), respond('Page: confirmed', page("'Thank you, you are confirmed for ' + $('Check link').first().json.when"))],
       [sheet_update('Mark declined (link)', 'Interviews', 'interview_id', {'interview_id': '$json.id', 'status': "'declined'", 'reply': "'cannot attend (link)'"}), owner_mail('Candidate cannot attend', "$('Check link').first().json.candidate + ' cannot attend'", "$('Check link').first().json.candidate + ' says they cannot attend the interview for ' + $('Check link').first().json.role + ' on ' + $('Check link').first().json.when + '. Time to reschedule.'"), respond('Page: declined', page("'Thanks for letting us know. Your recruiter will be in touch.'"))])])],
  {}, SETUP)
FIND3 = r"""
const n = $('Normalize').first().json; const c = $('Config').first().json; const now = Date.now();
const rows = $input.all().map(i => i.json).filter(r => r && r.interview_id && ['scheduled', 'confirmed'].includes(String(r.status || '').trim().toLowerCase()) && n.from && String(r.phone || '').replace(/\D/g, '').slice(-10) === n.from)
  .map(r => ({ r, t: new Date(String(r.date).slice(0, 10) + 'T' + String(r.time || '09:00').padStart(5, '0') + ':00' + c.tzOffset).getTime() })).filter(x => x.t > now).sort((a, b) => a.t - b.t);
if (!rows.length) return [{ json: { found: false, from: n.from, raw: n.raw, intent: n.intent } }];
const r = rows[0].r; return [{ json: { found: true, id: r.interview_id, candidate: r.candidate, phone: r.phone, when: String(r.date).slice(0, 10) + ' at ' + String(r.time || '').trim(), role: r.role || '', intent: n.intent, raw: n.raw } }];
"""
A('03', 'sms-reply', 'Candidate Confirm 3: YES / NO reply by SMS', 'Recruiting', 'Point your Twilio number\'s incoming-message webhook here. YES confirms the next interview, NO marks it declined and emails you, anything else is forwarded to you.',
  ('webhook', 'candidate-sms'), [cfg(**CFG), norm(NORM3), sheet_read('Read Interviews', 'Interviews'), code('Find interview', FIND3),
   iff('!$json.found', [owner_mail('Unmatched reply', "'Unmatched SMS reply from ' + $json.from", "'Message: ' + $json.raw + '. No upcoming interview found for this number.'")],
     [iff("$json.intent === 'yes'", [sheet_update('Mark confirmed (sms)', 'Interviews', 'interview_id', {'interview_id': '$json.id', 'status': "'confirmed'", 'reply': '$json.raw'}), twilio('Thank you SMS', "$('Find interview').first().json.phone", "'Thanks ' + $('Find interview').first().json.candidate + ', you are confirmed for ' + $('Find interview').first().json.when + '.'")],
       [iff("$json.intent === 'no'", [sheet_update('Mark declined (sms)', 'Interviews', 'interview_id', {'interview_id': '$json.id', 'status': "'declined'", 'reply': '$json.raw'}), owner_mail('Candidate declined by SMS', "$('Find interview').first().json.candidate + ' cannot attend'", "$('Find interview').first().json.candidate + ' replied NO for the interview on ' + $('Find interview').first().json.when + '. Time to reschedule.'")],
         [owner_mail('Forward reply', "'Reply from ' + $json.candidate", "$json.candidate + ' (' + $json.phone + ') wrote: ' + $json.raw")])])])],
  {}, ['In Twilio, set your number\'s "A message comes in" webhook (HTTP POST) to this workflow\'s Production URL.'] + SETUP)
os.makedirs(os.path.join(OUT, 'workflows'), exist_ok=True); names = {}
for a in g.AUTOS:
    wf = g.build(a)
    for n in wf['nodes']:
        if n['type'] == 'n8n-nodes-base.googleSheets' and n['parameters'].get('operation') == 'read': n['alwaysOutputData'] = True
        if n['type'] == 'n8n-nodes-base.webhook' and a['slug'] == 'reply-link': n['parameters'].update({'httpMethod': 'GET', 'responseMode': 'responseNode'})
    fn = 'candidate-confirm-%s-%s.json' % (a['num'], a['slug']); json.dump(wf, open(os.path.join(OUT, 'workflows', fn), 'w'), indent=1, ensure_ascii=False); names[a['slug']] = fn
json.dump(names, open('names.json', 'w')); print('built', len(names), 'workflows')
