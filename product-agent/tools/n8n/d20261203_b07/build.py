# Builds the Walk Credit Top-Up Nudge workflows (2 files) + sample sheet. Run: python3 build.py <outdir>
import sys, os, json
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
def twilio(name, to_js, body_js):
    return N(name, 'n8n-nodes-base.httpRequest', 4.2, {'method': 'POST',
      'url': "={{ 'https://api.twilio.com/2010-04-01/Accounts/' + $('Config').first().json.twilioSid + '/Messages.json' }}",
      'authentication': 'genericCredentialType', 'genericAuthType': 'httpBasicAuth', 'sendBody': True, 'contentType': 'form-urlencoded', 'specifyBody': 'keypair',
      'bodyParameters': {'parameters': [{'name': 'To', 'value': '={{ ' + to_js + ' }}'}, {'name': 'From', 'value': "={{ $('Config').first().json.twilioFrom }}"}, {'name': 'Body', 'value': '={{ ' + body_js + ' }}'}]}, 'options': {}},
      {'httpBasicAuth': {'id': '', 'name': 'Twilio (Basic Auth: Account SID / Auth Token)'}})
def owner_mail(name, subj_js, body_js): return mail(name, "$('Config').first().json.ownerEmail", subj_js, body_js)
CFG = dict(businessName='Your Dog Walking Co', walkerName='Your Name', ownerEmail='you@yourdomain.com', nudgeAt='2', repeatDays='7',
  nudgeTemplate="Hi {name}, {dog} has {credits} walk(s) left in the current pack. To keep walks going without a gap, you can top up here: {link}",
  finalTemplate="Hi {name}, {dog}'s walk pack is now used up. When you are ready for more walks, you can top up here: {link} . Thank you!",
  twilioSid='ACXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX', twilioFrom='+15550000000')
COMMON = r"""
const c = $('Config').first().json;
const today = new Date().toISOString().slice(0, 10);
const days = (a, b) => Math.round((Date.parse(a) - Date.parse(b)) / 864e5);
const first = s => String(s || '').trim().split(/\s+/)[0] || 'there';
const sign = '\n\n' + c.walkerName + ', ' + c.businessName;
const fill = (t, r, credits) => String(t).replace(/\{name\}/g, first(r.client)).replace(/\{dog\}/g, String(r.dog || 'your dog')).replace(/\{credits\}/g, String(credits)).replace(/\{link\}/g, String(r.payment_link || '')) + sign;
const num = v => { const n = parseInt(String(v).trim(), 10); return isNaN(n) ? null : n; };
const decide = (r, credits, justWalked) => {
  const email = String(r.email || '').trim(), phone = String(r.phone || '').trim();
  const base = { client_id: String(r.client_id), client: r.client, dog: r.dog, to_email: email, to_phone: phone, credits_left: credits, last_nudged: String(r.last_nudged || ''), final_sent: String(r.final_sent || ''), last_walk: justWalked ? today : String(r.last_walk || '') };
  const hasPayLink = /^https?:\/\//.test(String(r.payment_link || '').trim());
  if (credits === 0 && !base.final_sent) return { ...base, action: 'final', channel: email ? 'email' : 'owner', final_sent: 'yes', last_nudged: today, subject: 'Your walk pack is used up', text: fill(c.finalTemplate, r, 0), owner_subject: 'Pack used up: ' + r.client, owner_text: r.client + ' (' + (r.dog || 'dog') + ') has 0 walks left. ' + (email ? 'A final note was sent.' : 'No email on file, please contact them: ' + (phone || 'no phone either') + '.') + (hasPayLink ? '' : ' Note: no valid payment_link in the sheet row.') };
  if (credits > 0 && credits <= Number(c.nudgeAt) && (!base.last_nudged || days(today, base.last_nudged) >= Number(c.repeatDays))) return { ...base, action: 'nudge', channel: email ? 'email' : 'owner', last_nudged: today, subject: credits + ' walk(s) left in your pack', text: fill(c.nudgeTemplate, r, credits), owner_subject: 'Low credits, no email: ' + r.client, owner_text: r.client + ' (' + (r.dog || 'dog') + ') is down to ' + credits + ' walk(s) and has no email on file. Contact: ' + (phone || 'no phone either') + '.' + (hasPayLink ? ' Payment link: ' + r.payment_link : ' No valid payment_link in the sheet row.') };
  return { ...base, action: 'none' };
};
"""
NORM = "const b = $input.first().json.body || {};\nconst id = String(b.client_id || '').trim(), em = String(b.email || '').trim().toLowerCase();\nreturn [{ json: { client_id: id, email: em } }];"
APPLY = COMMON + r"""
const n = $('Normalize').first().json;
const rows = $input.all().map(i => i.json).filter(r => r && r.client_id !== undefined && String(r.client_id) !== '');
const r = rows.find(x => (n.client_id && String(x.client_id) === n.client_id) || (!n.client_id && n.email && String(x.email || '').trim().toLowerCase() === n.email));
if (!r) return [{ json: { found: false, who: n.client_id || n.email || '(nothing sent)' } }];
const cur = num(r.credits_left);
if (cur === null) return [{ json: { found: true, action: 'badcredits', client_id: String(r.client_id), client: r.client, owner_subject: 'Check sheet: ' + r.client, owner_text: 'The credits_left value for ' + r.client + ' is not a number, so the walk was not counted. Please fix the sheet.' } }];
if (cur <= 0) return [{ json: { found: true, action: 'unpaid', client_id: String(r.client_id), client: r.client, credits_left: 0, owner_subject: 'Unpaid walk: ' + r.client, owner_text: 'A walk was completed for ' + r.client + ' (' + (r.dog || 'dog') + ') but they have 0 credits left. Please invoice or ask for a top-up.' + (String(r.payment_link || '').startsWith('http') ? ' Payment link: ' + r.payment_link : '') } }];
const d = decide(r, cur - 1, true);
return [{ json: { found: true, ...d } }];
"""
DAILY = COMMON + r"""
const out = [];
for (const r of $input.all().map(i => i.json)) {
  if (!r || r.client_id === undefined || String(r.client_id) === '') continue;
  const cur = num(r.credits_left); if (cur === null) continue;
  if (cur > Number(c.nudgeAt)) { if (String(r.last_nudged || '') || String(r.final_sent || '')) out.push({ json: { client_id: String(r.client_id), action: 'reset', credits_left: cur, last_nudged: '', final_sent: '', last_walk: String(r.last_walk || '') } }); continue; }
  const d = decide(r, cur, false);
  if (d.action !== 'none') out.push({ json: d });
}
return out;
"""
def mark(name, ref, fields=None):
    f = fields or ['client_id', 'credits_left', 'last_nudged', 'final_sent', 'last_walk']
    return sheet_update(name, 'Credits', 'client_id', {k: ref + '.' + k for k in f})
def nudge_path(ref, tag):
    return [iff(ref + ".channel === 'owner'", [owner_mail('Alert owner (no email) ' + tag, ref + '.owner_subject', ref + '.owner_text'), mark('Mark nudged (owner) ' + tag, ref)],
      [mail('Email nudge ' + tag, ref + '.to_email', ref + '.subject', ref + '.text'), twilio('SMS nudge (disabled by default) ' + tag, ref + '.to_phone', ref + '.text'), mark('Mark nudged ' + tag, ref)])]
def final_path(ref, tag):
    return [iff(ref + ".channel === 'email'", [mail('Email final note ' + tag, ref + '.to_email', ref + '.subject', ref + '.text'), owner_mail('Alert owner: pack used up ' + tag, ref + '.owner_subject', ref + '.owner_text'), mark('Mark final ' + tag, ref)],
      [owner_mail('Alert owner: pack used up (no email) ' + tag, ref + '.owner_subject', ref + '.owner_text'), mark('Mark final (owner) ' + tag, ref)])]
SETUP = ['Create a Google Sheet with a tab named Credits using the header row in Credits-sample.xlsx (client_id, client, dog, email, phone, credits_left, pack_size, payment_link, last_nudged, final_sent, last_walk). Paste the sheet ID into the Config node (sheetId).',
  'In Config set your name and business, your own email (ownerEmail), the nudge threshold (nudgeAt, default 2 walks left) and how many days to wait before nudging again (repeatDays, default 7). Edit the two message templates; {name}, {dog}, {credits} and {link} are filled in automatically.',
  'Attach credentials on nodes with a warning icon: Google Sheets OAuth2 and SMTP. The SMS node is disabled by default; enable it and add Twilio (HTTP Basic Auth) only if clients have agreed to text messages. Messaging consent rules vary by region.',
  'Put a payment link (Stripe, PayPal, Square or any URL starting with https://) in the payment_link column for each client.',
  'Test with your own email as the client before activating. Dates are written to the sheet as YYYY-MM-DD in UTC.']
A('01', 'walk-completed', 'Walk Credit 1: count a finished walk and nudge when credits run low', 'Walkers', 'POST {"client_id":"C001"} (or {"email":"..."}) after each walk. The flow subtracts one credit, and when credits reach your threshold it emails the client a payment link (at most once per repeat period). At zero it sends a final note and alerts you; a walk with no credits left alerts you as unpaid.',
  ('webhook', 'walk-completed'), [cfg(**CFG), code('Normalize', NORM), sheet_read('Read Credits', 'Credits'), code('Apply walk', APPLY),
   iff('!$json.found', [owner_mail('Alert owner: unknown client', "'Walk for unknown client: ' + $json.who", "'A walk-completed message arrived for ' + $json.who + ' but no matching client_id or email is in the Credits sheet.'")],
     [iff("$json.action === 'badcredits' || $json.action === 'unpaid'", [owner_mail('Alert owner: check credits', "$('Apply walk').item.json.owner_subject", "$('Apply walk').item.json.owner_text")],
       [iff("$json.action === 'nudge'", nudge_path("$('Apply walk').item.json", '1'),
         [iff("$json.action === 'final'", final_path("$('Apply walk').item.json", '1'), [mark('Update credits', "$('Apply walk').item.json")])])])])],
  {'client_id': 'C001'}, SETUP)
A('02', 'daily-nudge', 'Walk Credit 2: daily check for low or empty packs and renewals', 'Walkers', 'Runs every day at 8:00. Nudges clients at or under your credit threshold who have not been nudged recently, sends a final note at zero credits, and resets the nudge flags when you add credits to a client in the sheet.',
  cron(8, 0), [cfg(**CFG), sheet_read('Read Credits', 'Credits'), code('Decide', DAILY),
   iff("$json.action === 'reset'", [mark('Reset flags after top-up', "$('Decide').item.json")],
     [iff("$json.action === 'nudge'", nudge_path("$('Decide').item.json", '2'), [iff("$json.action === 'final'", final_path("$('Decide').item.json", '2'), [])])])],
  {}, SETUP)
os.makedirs(os.path.join(OUT, 'workflows'), exist_ok=True); names = {}
for a in g.AUTOS:
    wf = g.build(a)
    for n in wf['nodes']:
        if n['type'] == 'n8n-nodes-base.googleSheets' and n['parameters'].get('operation') == 'read': n['alwaysOutputData'] = True
        if n['name'].startswith('SMS nudge'): n['disabled'] = True
    fn = 'walk-credit-%s-%s.json' % (a['num'], a['slug']); json.dump(wf, open(os.path.join(OUT, 'workflows', fn), 'w'), indent=1, ensure_ascii=False); names[a['slug']] = fn
json.dump(names, open(os.path.join(OUT, 'names.json'), 'w')); print('built', len(names), 'workflows')
