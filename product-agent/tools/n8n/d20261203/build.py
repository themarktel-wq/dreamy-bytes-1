# FoodRunOut (C04): daily pet-food run-out reminder. Run: python3 build.py <outdir>  (then node sim.js <outdir>)
import sys, os, json, datetime
sys.path.insert(0, '..')
from g import *
import g
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
SH = lambda: {'googleSheetsOAuth2Api': {'id': '', 'name': 'Google Sheets account'}}
CFG = dict(businessName='Your Pet Shop', shopPhone='555-0100', shopUrl='https://yourshop.example', remindDaysBefore='5', lapseDays='21', cooldownDays='10', sheetId='PASTE-YOUR-GOOGLE-SHEET-ID', emailFrom='shop@yourdomain.com', channel='email')
PREDICT = r"""
const c = $('Config').first().json;
const N = Number(c.remindDaysBefore), LAPSE = Number(c.lapseDays), COOL = Number(c.cooldownDays);
const DAY = 864e5;
const parse = s => { const m = String(s || '').trim().match(/^(\d{4})-(\d{2})-(\d{2})/); if (!m) return null; const t = Date.UTC(+m[1], +m[2] - 1, +m[3]); return isNaN(t) ? null : t; };
const now = new Date(); const today = Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate());
const todayStr = new Date(today).toISOString().slice(0, 10);
const first = s => String(s || '').trim().split(/\s+/)[0] || 'there';
const out = [];
for (const r of $input.all().map(i => i.json)) {
  if (!r || !r.customer_id) continue;
  if (String(r.status || 'active').trim().toLowerCase() !== 'active') continue;
  const bag = Number(r.bag_kg), rate = Number(r.kg_per_day);
  const last = parse(r.last_purchase);
  if (!(bag > 0) || !(rate > 0) || last === null) continue;
  const email = String(r.email || '').trim(), phone = String(r.phone || '').replace(/[^\d]/g, '');
  const ch = String(c.channel || 'email').toLowerCase() === 'whatsapp' ? 'whatsapp' : 'email';
  if (ch === 'email' && !email) continue;
  if (ch === 'whatsapp' && !phone) continue;
  const daysSupply = Math.floor(bag / rate);
  const runOut = last + daysSupply * DAY;
  const daysLeft = Math.round((runOut - today) / DAY);
  if (daysLeft > N || daysLeft < -LAPSE) continue;
  const lastRem = parse(r.last_reminded);
  if (lastRem !== null && lastRem >= last) continue;
  if (lastRem !== null && (today - lastRem) / DAY < COOL) continue;
  const when = daysLeft > 1 ? 'in about ' + daysLeft + ' days' : (daysLeft === 1 ? 'tomorrow' : (daysLeft === 0 ? 'today' : 'already'));
  const runOutStr = new Date(runOut).toISOString().slice(0, 10);
  const prod = String(r.product || 'food').trim();
  const text = 'Hi ' + first(r.customer) + ', based on your last purchase, your ' + prod + (r.pet ? ' for ' + String(r.pet).trim() : '') + ' will run out ' + when + ' (around ' + runOutStr + '). Pop in or call us on ' + c.shopPhone + ' and we will have it ready. ' + c.businessName + ' ' + c.shopUrl;
  out.push({ json: { customer_id: String(r.customer_id), customer: r.customer, to_email: email, to_phone: phone, product: prod, days_left: daysLeft, run_out: runOutStr, channel: ch, subject: 'Your ' + prod + ' runs out ' + when, text, wa_link: phone ? 'https://wa.me/' + phone + '?text=' + encodeURIComponent(text) : '', today: todayStr } });
}
return out;
"""
def MARKF(nm): return N(nm, 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'update',
  'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'},
  'sheetName': {'__rl': True, 'value': 'Customers', 'mode': 'name'},
  'columns': {'mappingMode': 'defineBelow', 'value': {'customer_id': "={{ $('Predict run-out').item.json.customer_id }}", 'last_reminded': "={{ $('Predict run-out').item.json.today }}"}, 'matchingColumns': ['customer_id'], 'schema': []}, 'options': {}}, SH())
MARK1, MARK2 = MARKF('Mark reminded'), MARKF('Mark reminded (WhatsApp)')
READ = N('Read Customers', 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'read',
  'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'}, 'sheetName': {'__rl': True, 'value': 'Customers', 'mode': 'name'}, 'options': {}}, SH())
WA = N('WhatsApp send (only if channel = whatsapp)', 'n8n-nodes-base.httpRequest', 4.2, {'method': 'POST', 'url': 'https://graph.facebook.com/v19.0/YOUR_PHONE_NUMBER_ID/messages',
  'authentication': 'genericCredentialType', 'genericAuthType': 'httpHeaderAuth', 'sendBody': True, 'specifyBody': 'json',
  'jsonBody': "={{ JSON.stringify({messaging_product: 'whatsapp', to: $json.to_phone, type: 'text', text: {body: $json.text}}) }}", 'options': {}},
  {'httpHeaderAuth': {'id': '', 'name': 'WhatsApp Cloud API token (Header Auth: Authorization = Bearer ...)'}})
SETUP = ['Create a Google Sheet with a tab named Customers using the header row in sample/customers-sample.csv (or import customers-sample.xlsx). Copy the sheet ID from its URL into the Config node (sheetId).',
  'In Config set your shop name, phone, website, the number of days before run-out to remind (remindDaysBefore, default 5), the days after run-out to stop reminding (lapseDays, default 21) and the minimum days between reminders (cooldownDays, default 10).',
  'Dates must be YYYY-MM-DD (format the date columns as plain text). bag_kg and kg_per_day are numbers. Leave last_reminded empty for new customers.',
  'Attach credentials on nodes with a warning icon: Google Sheets OAuth2 and your SMTP account. Only add customers who agreed to be contacted: consent and messaging rules vary by country.',
  'Email is the default channel. To use WhatsApp instead, set channel to whatsapp in Config, set up the WhatsApp Business Cloud API (or swap that node for your own provider), add the token to the WhatsApp node and replace YOUR_PHONE_NUMBER_ID. Never set channel to whatsapp before the node is configured: the run stops with an error and nothing is marked as reminded. Run once with Execute workflow and check one reminder before activating.']
A('01', 'foodrunout', 'FoodRunOut: pet food run-out reminders', 'Pet shops',
  'Runs once a day at 08:00. Reads your Customers sheet, works out when each customer runs out of food (bag size / daily feed rate), and emails a store-branded reminder when they are within your reminder window. Writes last_reminded back so nobody is nagged twice.',
  ('cron', {'field': 'days', 'daysInterval': 1, 'triggerAtHour': 8, 'triggerAtMinute': 0}),
  [cfg(**CFG), READ, code('Predict run-out', PREDICT),
   iff("$json.channel === 'whatsapp'", [WA, MARK2], [mail('Send email', '$json.to_email', '$json.subject', '$json.text'), MARK1])], {}, SETUP)
os.makedirs(os.path.join(OUT, 'workflows'), exist_ok=True)
for a in g.AUTOS:
    wf = g.build(a)
    for n in wf['nodes']:
        if n['type'] == 'n8n-nodes-base.googleSheets' and n['parameters'].get('operation') == 'read': n['alwaysOutputData'] = True
    json.dump(wf, open(os.path.join(OUT, 'workflows', 'foodrunout-reminder.json'), 'w'), indent=1, ensure_ascii=False)
print('built')
