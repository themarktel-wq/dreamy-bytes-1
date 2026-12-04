# Failed Payment Nudge (C08, 2026-12-04): 3-step recovery email sequence. Run: python3 build.py <outdir>  (then python3 gen_tests.py <outdir>; node sim.js <outdir>)
import sys, os, json
sys.path.insert(0, '..')
from g import *
import g
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
SH = lambda: {'googleSheetsOAuth2Api': {'id': '', 'name': 'Google Sheets account'}}
CFG = dict(businessName='Your Box Co', supportEmail='hello@yourbox.example', emailFrom='hello@yourbox.example', sheetId='PASTE-YOUR-GOOGLE-SHEET-ID', step1Days='1', step2Days='3', step3Days='7', pauseAfterDays='10')
NORM = r"""
const c = $('Config').first().json;
const s1 = Number(c.step1Days), s2 = Number(c.step2Days), s3 = Number(c.step3Days), pa = Number(c.pauseAfterDays);
if (!(s1 > 0 && s2 > s1 && s3 > s2 && pa >= s3)) throw new Error('Config: day numbers must satisfy 0 < step1Days < step2Days < step3Days <= pauseAfterDays');
const clean = (v, n) => String(v == null ? '' : v).replace(/[\r\n\t]+/g, ' ').trim().slice(0, n);
const email = clean(b.customer_email, 200), url = clean(b.update_url, 500), sub = clean(b.subscription_id, 120);
const amount = Number(b.amount);
if (!/^[^\s@,;]+@[^\s@,;]+\.[^\s@,;]+$/.test(email) || !/^https:\/\/[^\s]+$/i.test(url) || !sub || !(amount > 0)) return [];
const now = new Date(); const pause = new Date(now.getTime() + pa * 864e5);
const cur = clean(b.currency || 'USD', 5).toUpperCase();
return [{ json: {
  event_id: clean(b.event_id, 120) || (sub + '-' + now.toISOString().slice(0, 10)),
  subscription_id: sub, customer_email: email, customer_name: clean(b.customer_name, 80) || 'there', plan: clean(b.plan, 80) || 'subscription',
  amount_text: amount.toFixed(2) + ' ' + cur, update_url: url, received_at: now.toISOString(), pause_date: pause.toISOString().slice(0, 10), status: 'open', paid: ''
} }];
"""
def UNPAID(step):
    return r"""
const n = $('Normalize').first().json; const c = $('Config').first().json;
const rows = $input.all().map(i => i.json);
const r = rows.find(x => String(x.event_id) === n.event_id);
const paid = r && (['yes', 'true', 'paid', '1'].includes(String(r.paid).trim().toLowerCase()) || String(r.status).trim().toLowerCase() === 'paid');
if (paid) return [];
const first = String(n.customer_name).split(/\s+/)[0];
const sign = '\n\nThank you,\n' + c.businessName + '\n' + c.supportEmail;
const T = {
  1: ['Your ' + n.plan + ' payment did not go through', 'Hi ' + first + ',\n\nWe tried to take your payment of ' + n.amount_text + ' for ' + n.plan + ' but it was declined. This happens often (an expired card or a bank check) and is easy to fix.\n\nPlease update your payment details here: ' + n.update_url + '\n\nIf you already did, thank you and you can ignore this message.' + sign],
  2: ['Reminder: please update your payment method', 'Hi ' + first + ',\n\nJust a friendly reminder that your payment of ' + n.amount_text + ' for ' + n.plan + ' has still not gone through.\n\nUpdate your payment details here: ' + n.update_url + '\n\nIf something else is going on, reply to this email and we will help.' + sign],
  3: ['Final notice: your ' + n.plan + ' will be paused on ' + n.pause_date, 'Hi ' + first + ',\n\nWe have not been able to take your payment of ' + n.amount_text + ' for ' + n.plan + '. If it is not resolved by ' + n.pause_date + ', your subscription will be paused so that you are not charged unexpectedly.\n\nYou can fix it in a minute here: ' + n.update_url + '\n\nIf you would rather pause or cancel, just reply and we will do it for you.' + sign]
}[%d];
return [{ json: { ...n, step: %d, subject: T[0], text: T[1] } }];
""" % (step, step)
def WAITN(i, expr): return wait('Wait (step %d)' % i, '={{ ' + expr + ' }}', 'days')
S = "Number($('Config').first().json.%s)"
READ = lambda i: N('Read Recoveries (%d)' % i, 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'read',
  'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'}, 'sheetName': {'__rl': True, 'value': 'Recoveries', 'mode': 'name'}, 'options': {}}, SH())
MARK = N('Mark final notice sent', 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'update',
  'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'}, 'sheetName': {'__rl': True, 'value': 'Recoveries', 'mode': 'name'},
  'columns': {'mappingMode': 'defineBelow', 'value': {'event_id': '={{ $json.event_id }}', 'status': 'final-notice-sent'}, 'matchingColumns': ['event_id'], 'schema': []}, 'options': {}}, SH())
SETUP = ['Create a Google Sheet with a tab named Recoveries and this header row: event_id, subscription_id, customer_email, customer_name, plan, amount_text, update_url, received_at, pause_date, status, paid. Copy the sheet ID from its URL into the Config node (sheetId).',
  'In Config set businessName, supportEmail, emailFrom and the three email days (step1Days 1, step2Days 3, step3Days 7 are days after the failed payment) plus pauseAfterDays (the day you pause the subscription, default 10, must be at least step3Days).',
  'Attach credentials on nodes that show a warning icon: Google Sheets OAuth2 and your SMTP account.',
  'Copy the Production URL of the Webhook node into your billing tool, a Zapier or Make step, or an n8n flow, and POST the JSON shown in sample/failed-payment-event.json when a payment fails (fields: event_id, subscription_id, customer_email, customer_name, plan, amount, currency, update_url).',
  'STOP RULE: before each email the workflow reads the Recoveries sheet and stops if the row for that event_id has paid = yes (or status = paid). Make sure something sets that cell when the customer pays: you can type it by hand, or use a second flow from your billing tool. Without it the emails keep coming until the sequence ends.',
  'Invalid events (no valid email, no https update link, no subscription_id or an amount of 0) are ignored and nothing is sent. Test with your own email first, then activate. Only email customers who have a billing relationship with you, and keep the messages accurate to your own terms.']
A('01', 'failed-payment-nudge', 'Failed Payment Nudge: recovery email sequence', 'Subscription boxes',
  'Receives a failed-payment event, logs it to a Google Sheet, then waits and sends up to three friendly reminder emails with the update-payment link (default day 1, 3 and 7). Before each email it checks the sheet and stops when the customer has paid. The last email says the subscription will be paused on a date you set.',
  ('webhook', 'failed-payment'),
  [cfg(**CFG), norm(NORM), sheet_append('Store event', 'Recoveries'),
   WAITN(1, S % 'step1Days'), READ(1), code('Still unpaid? (1)', UNPAID(1)), mail('Send email 1', '$json.customer_email', '$json.subject', '$json.text'),
   WAITN(2, (S % 'step2Days') + ' - ' + (S % 'step1Days')), READ(2), code('Still unpaid? (2)', UNPAID(2)), mail('Send email 2', '$json.customer_email', '$json.subject', '$json.text'),
   WAITN(3, (S % 'step3Days') + ' - ' + (S % 'step2Days')), READ(3), code('Still unpaid? (3)', UNPAID(3)), mail('Send email 3', '$json.customer_email', '$json.subject', '$json.text'), MARK], {}, SETUP)
os.makedirs(os.path.join(OUT, 'workflows'), exist_ok=True)
for a in g.AUTOS:
    wf = g.build(a)
    for n in wf['nodes']:
        if n['type'] == 'n8n-nodes-base.googleSheets' and n['parameters'].get('operation') == 'read': n['alwaysOutputData'] = True
    json.dump(wf, open(os.path.join(OUT, 'workflows', 'failed-payment-nudge.json'), 'w'), indent=1, ensure_ascii=False)
print('built')
