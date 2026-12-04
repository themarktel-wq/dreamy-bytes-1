# Builds the COD Confirm workflows (3 files). Run: python3 build.py <outdir>
import sys, os, json
sys.path.insert(0, '..')
from g import *
import g
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
SH = lambda: {'googleSheetsOAuth2Api': {'id': '', 'name': 'Google Sheets account'}}
def sheet_update(name, fields):
    return N(name, 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'update',
      'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'},
      'sheetName': {'__rl': True, 'value': 'Orders', 'mode': 'name'},
      'columns': {'mappingMode': 'defineBelow', 'value': {k: '={{ ' + v + ' }}' for k, v in fields.items()}, 'matchingColumns': ['order_id'], 'schema': []}, 'options': {}}, SH())
def whatsapp(name, to_js, body_js):
    n = N(name, 'n8n-nodes-base.httpRequest', 4.2, {'method': 'POST',
      'url': "={{ 'https://graph.facebook.com/v19.0/' + $('Config').first().json.waPhoneNumberId + '/messages' }}",
      'authentication': 'genericCredentialType', 'genericAuthType': 'httpHeaderAuth', 'sendBody': True, 'specifyBody': 'json',
      'jsonBody': "={{ JSON.stringify({messaging_product: 'whatsapp', to: String(" + to_js + ").replace('+', ''), type: 'text', text: {body: " + body_js + "}}) }}", 'options': {}},
      {'httpHeaderAuth': {'id': '', 'name': 'WhatsApp Cloud API (Header Auth: Authorization = Bearer YOUR_TOKEN)'}})
    return n
def sms(name, to_js, body_js):
    return N(name, 'n8n-nodes-base.httpRequest', 4.2, {'method': 'POST',
      'url': "={{ 'https://api.twilio.com/2010-04-01/Accounts/' + $('Config').first().json.twilioSid + '/Messages.json' }}",
      'authentication': 'genericCredentialType', 'genericAuthType': 'httpBasicAuth', 'sendBody': True, 'contentType': 'form-urlencoded', 'specifyBody': 'keypair',
      'bodyParameters': {'parameters': [{'name': 'To', 'value': '={{ ' + to_js + ' }}'}, {'name': 'From', 'value': "={{ $('Config').first().json.twilioFrom }}"}, {'name': 'Body', 'value': '={{ ' + body_js + ' }}'}]}, 'options': {}},
      {'httpBasicAuth': {'id': '', 'name': 'SMS provider (Twilio: Basic Auth Account SID / Auth Token)'}})
def owner_mail(name, subj_js, body_js): return mail(name, "$('Config').first().json.ownerEmail", subj_js, body_js)
CFG = dict(businessName='Your Store', ownerEmail='you@yourdomain.com', lang='ur', waitHours='6', cancelHours='24', autoCancel='no', waPhoneNumberId='YOUR_WHATSAPP_PHONE_NUMBER_ID',
  twilioSid='ACXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX', twilioFrom='+15550000000',
  templateEn='Hello {name}, thank you for your order {order} from {shop} (total Rs {amount}). Please reply YES to confirm, or NO to cancel. We will dispatch after your confirmation.',
  templateUr='Assalam o alaikum {name}, {shop} se order {order} (total Rs {amount}) ka shukriya. Confirm karne ke liye YES likhein, cancel karne ke liye NO. Aap ki confirmation ke baad hi dispatch kiya jayega.',
  thanksEn='Thank you {name}, order {order} is confirmed. We will dispatch it soon.', thanksUr='Shukriya {name}, order {order} confirm ho gaya hai. Jaldi dispatch kar diya jayega.',
  cancelEn='Order {order} has been cancelled as requested. Thank you.', cancelUr='Order {order} aap ki darkhwast par cancel kar diya gaya hai. Shukriya.')
PHONE = r"""
const normPhone = p => { let d = String(p || '').replace(/\D/g, ''); if (d.startsWith('0092')) d = d.slice(2); else if (d.startsWith('0') && d.length === 11) d = '92' + d.slice(1); else if (d.length === 10 && d[0] === '3') d = '92' + d; return /^923\d{9}$/.test(d) ? '+' + d : ''; };
const c = $('Config').first().json;
const fill = (t, r) => String(t).replace(/\{name\}/g, String(r.name || 'customer').trim().split(/\s+/)[0]).replace(/\{order\}/g, String(r.order_id)).replace(/\{amount\}/g, String(r.amount || '')).replace(/\{shop\}/g, c.businessName);
const T = k => c.lang === 'en' ? c[k + 'En'] : c[k + 'Ur'];
"""
SEND = PHONE + r"""
const out = [];
for (const r of $input.all().map(i => i.json)) {
  if (!r || r.order_id === undefined || String(r.order_id) === '') continue;
  const status = String(r.status || '').trim().toLowerCase(); if (status !== '' && status !== 'new') continue;
  const phone = normPhone(r.phone);
  if (!phone) { out.push({ json: { order_id: String(r.order_id), action: 'badphone', status: 'bad-phone', reason: 'invalid phone: ' + String(r.phone || '(empty)'), phone_clean: '', sent_at: '', owner_subject: 'Fix phone for order ' + r.order_id, owner_text: 'Order ' + r.order_id + ' (' + (r.name || 'customer') + ') has an invalid phone number: ' + String(r.phone || '(empty)') + '. Please call or correct the sheet row; no message was sent.' } }); continue; }
  out.push({ json: { order_id: String(r.order_id), action: 'send', status: 'awaiting', reason: '', phone_clean: phone, to: phone, text: fill(T('template'), r), sent_at: new Date().toISOString() } });
}
return out;
"""
NORM = r"""
const b = $input.first().json.body || {};
const ch = (((b.entry || [])[0] || {}).changes || [])[0]; const wm = ch && ch.value && (ch.value.messages || [])[0];
const raw = String(b.text || b.Body || b.body || (wm && wm.text && wm.text.body) || '').trim();
const from = String(b.from || b.From || (wm && wm.from) || '').replace(/\D/g, '');
const t = raw.toUpperCase().replace(/[^A-Z ]/g, ' ').trim();
const intent = /^(Y|YES|YEP|HAAN|HAN|JI|JI HAAN|OK|OKAY|CONFIRM|CONFIRMED)\b/.test(t) ? 'yes' : (/^(N|NO|NAHI|NAHIN|NA|CANCEL|CANCELLED)\b/.test(t) ? 'no' : 'other');
return [{ json: { from, raw, intent } }];
"""
FIND = PHONE + r"""
const n = $('Normalize').first().json;
const key = d => String(d || '').replace(/\D/g, '').slice(-10);
const rows = $input.all().map(i => i.json).filter(r => r && r.order_id !== undefined && String(r.order_id) !== '' && String(r.status || '').trim().toLowerCase() === 'awaiting' && n.from && key(r.phone_clean || r.phone) === key(n.from))
  .sort((a, b) => String(b.sent_at || '').localeCompare(String(a.sent_at || '')));
if (!rows.length) return [{ json: { found: false, from: n.from, raw: n.raw, intent: n.intent } }];
const r = rows[0]; const to = r.phone_clean || normPhone(r.phone) || ('+' + n.from);
const base = { found: true, order_id: String(r.order_id), intent: n.intent, raw: n.raw, to };
if (n.intent === 'yes') return [{ json: { ...base, status: 'confirmed', reason: 'customer replied: ' + n.raw, confirmed_at: new Date().toISOString(), text: fill(T('thanks'), r) } }];
if (n.intent === 'no') return [{ json: { ...base, status: 'cancelled', reason: 'customer replied: ' + n.raw, confirmed_at: '', text: fill(T('cancel'), r) } }];
return [{ json: { ...base, status: 'awaiting', reason: '', confirmed_at: '', owner_subject: 'Customer reply needs you: order ' + r.order_id, owner_text: String(r.name || 'Customer') + ' replied to order ' + r.order_id + ': "' + n.raw + '". Please answer them directly.' } }];
"""
TIMEOUT = PHONE + r"""
const now = Date.now(); const W = Number(c.waitHours), X = Number(c.cancelHours); const out = [];
for (const r of $input.all().map(i => i.json)) {
  if (!r || r.order_id === undefined || String(r.order_id) === '') continue;
  if (String(r.status || '').trim().toLowerCase() !== 'awaiting') continue;
  const t = Date.parse(String(r.sent_at || '')); if (isNaN(t)) continue;
  const h = (now - t) / 36e5; const who = String(r.name || 'customer') + ', ' + String(r.phone || '') + ', Rs ' + String(r.amount || '?');
  if (c.autoCancel === 'yes' && h >= X) out.push({ json: { order_id: String(r.order_id), action: 'cancel', status: 'cancelled', reason: 'no reply after ' + Math.floor(h) + ' hours (auto-cancelled)', flag: '', owner_subject: 'Order ' + r.order_id + ' auto-cancelled (no reply)', owner_text: 'Order ' + r.order_id + ' (' + who + ') was auto-cancelled: no reply for ' + Math.floor(h) + ' hours.' } });
  else if (h >= W) out.push({ json: { order_id: String(r.order_id), action: 'flag', status: 'no-reply', reason: 'no reply after ' + Math.floor(h) + ' hours', flag: 'call before dispatch', owner_subject: 'Call before dispatch: order ' + r.order_id, owner_text: 'No reply yet for order ' + r.order_id + ' (' + who + ') after ' + Math.floor(h) + ' hours. Please call the customer before dispatching.' } });
}
return out;
"""
def mark(name, ref, fields): return sheet_update(name, {k: ref + '.' + k for k in fields})
SETUP = ['Create a Google Sheet with a tab named Orders using the header row in Orders-sample.xlsx (order_id, name, phone, address, city, product, amount, status, sent_at, phone_clean, confirmed_at, reason, flag). Your order form can add rows with status left blank. Paste the sheet ID into the Config node.',
  'Fill the Config node: your store name, your email (ownerEmail), language (lang: ur for Roman Urdu or en for English), waitHours (when to flag a non-reply), autoCancel (yes or no) and cancelHours. Edit the message templates; {name}, {order}, {amount} and {shop} are filled in automatically.',
  'Messaging nodes are DISABLED until you add credentials: enable the WhatsApp Cloud API node (and add your phone number ID in Config) or the SMS node, whichever you use. Customers must have agreed to be contacted; WhatsApp business-initiated messages usually need an approved template, check the provider rules.',
  'Point your WhatsApp or SMS provider incoming-message webhook at the Production URL of workflow 2 (POST JSON with from and text; Twilio form fields From and Body also work).',
  'Test with your own phone number and a test row before activating all three workflows.']
A('01', 'send-confirmations', 'COD Confirm 1: send confirmation requests for new orders', 'COD', 'Runs every 15 minutes. Finds new sheet rows, normalises the phone number to +92 format, sends the confirmation message and marks the order as awaiting. Orders with an invalid phone number are marked bad-phone and you are emailed.',
  ('cron', {'field': 'minutes', 'minutesInterval': 15}), [cfg(**CFG), sheet_read('Read Orders', 'Orders'), code('Decide', SEND),
   iff("$json.action === 'badphone'", [owner_mail('Alert owner: bad phone', "$('Decide').item.json.owner_subject", "$('Decide').item.json.owner_text"), mark('Mark bad phone', "$('Decide').item.json", ['order_id', 'status', 'reason', 'phone_clean'])],
     [whatsapp('Send WhatsApp (disabled until credentials)', "$('Decide').item.json.to", "$('Decide').item.json.text"), sms('Send SMS (disabled until credentials)', "$('Decide').item.json.to", "$('Decide').item.json.text"), mark('Mark awaiting', "$('Decide').item.json", ['order_id', 'status', 'sent_at', 'phone_clean', 'reason'])])],
  {}, SETUP)
A('02', 'customer-reply', 'COD Confirm 2: handle YES / NO replies', 'COD', 'Receives customer replies from WhatsApp or SMS. YES (or haan, ji, ok) confirms the order, NO (or nahi, cancel) cancels it and logs the reason, anything else is forwarded to you.',
  ('webhook', 'cod-reply'), [cfg(**CFG), code('Normalize', NORM), sheet_read('Read Orders', 'Orders'), code('Find order', FIND),
   iff('!$json.found', [owner_mail('Unmatched reply', "'Unmatched reply from ' + $json.from", "'Message: ' + $json.raw + '. No order awaiting confirmation for this number.'")],
     [iff("$json.intent === 'other'", [owner_mail('Forward reply', "$('Find order').item.json.owner_subject", "$('Find order').item.json.owner_text")],
       [mark('Update order status', "$('Find order').item.json", ['order_id', 'status', 'reason', 'confirmed_at']), whatsapp('Reply by WhatsApp (disabled until credentials)', "$('Find order').item.json.to", "$('Find order').item.json.text"), sms('Reply by SMS (disabled until credentials)', "$('Find order').item.json.to", "$('Find order').item.json.text")])])],
  {'from': '+923001234567', 'text': 'YES'}, SETUP)
A('03', 'no-reply-check', 'COD Confirm 3: flag or cancel orders with no reply', 'COD', 'Runs every hour. Orders still awaiting after your wait time are flagged "call before dispatch" and you are emailed. If you turn on autoCancel they are cancelled after cancelHours and the reason is logged.',
  ('cron', {'field': 'hours', 'hoursInterval': 1}), [cfg(**CFG), sheet_read('Read Orders', 'Orders'), code('Decide', TIMEOUT),
   mark('Update order', "$('Decide').item.json", ['order_id', 'status', 'reason', 'flag']), owner_mail('Alert owner', "$('Decide').item.json.owner_subject", "$('Decide').item.json.owner_text")],
  {}, SETUP)
os.makedirs(os.path.join(OUT, 'workflows'), exist_ok=True); names = {}
for a in g.AUTOS:
    wf = g.build(a)
    for n in wf['nodes']:
        if n['type'] == 'n8n-nodes-base.googleSheets' and n['parameters'].get('operation') == 'read': n['alwaysOutputData'] = True
        if 'disabled until credentials' in n['name']: n['disabled'] = True
    fn = 'cod-confirm-%s-%s.json' % (a['num'], a['slug']); json.dump(wf, open(os.path.join(OUT, 'workflows', fn), 'w'), indent=1, ensure_ascii=False); names[a['slug']] = fn
json.dump(names, open(os.path.join(OUT, 'names.json'), 'w')); print('built', len(names), 'workflows')
