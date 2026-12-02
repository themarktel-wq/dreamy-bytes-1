# Back-In-Stock Waitlist (D10): hourly poll of a Stock tab and a Waitlist tab; one email per customer per run listing the plants that are in stock.
# Run: python3 build.py <outdir>   (then python3 gen_tests.py <outdir> ; node sim.js <outdir>)
import sys, os, json
sys.path.insert(0, '..')
from g import *
import g
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
SH = lambda: {'googleSheetsOAuth2Api': {'id': '', 'name': 'Google Sheets account'}}
CFG = dict(businessName='Your Plant Shop', contactLine='Reply to this email or call 555-0100 to reserve yours.', optOutText='If you do not want these notes any more, reply STOP and we will remove you from the list.', dailyCap='25', notifyMinQty='1', currency='$', sheetId='PASTE-YOUR-GOOGLE-SHEET-ID', emailFrom='shop@yourdomain.com')
def gs(name, tab, op, extra=None):
    p = {'resource': 'sheet', 'operation': op, 'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'}, 'sheetName': {'__rl': True, 'value': tab, 'mode': 'name'}, 'options': {}}
    if extra: p.update(extra)
    return N(name, 'n8n-nodes-base.googleSheets', 4.5, p, SH())
READ_STOCK = gs('Read Stock', 'Stock', 'read'); READ_WAIT = gs('Read Waitlist', 'Waitlist', 'read')
PACK = code('Pack stock', "return [{ json: { stock: $input.all().map(i => i.json) } }];")
BUILD = r"""
const c = $('Config').first().json;
const norm = s => String(s == null ? '' : s).trim().toLowerCase().replace(/\s+/g, ' ');
const yes = v => ['yes', 'y', 'true', '1', 'x', 'stop', 'unsubscribe'].includes(norm(v));
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const CAPN = Number(c.dailyCap), CAP = Number.isFinite(CAPN) && CAPN >= 0 ? Math.floor(CAPN) : 25;
const MINQ = Number.isFinite(Number(c.notifyMinQty)) && Number(c.notifyMinQty) > 0 ? Number(c.notifyMinQty) : 1;
const today = new Date().toISOString().slice(0, 10);
const first = n => String(n || '').trim().split(/\s+/)[0] || 'there';
const stock = {};
for (const s of ($('Pack stock').first().json.stock || [])) {
  const k = norm(s.plant), q = Number(s.qty);
  if (!k || String(s.qty == null ? '' : s.qty).trim() === '' || !Number.isFinite(q)) continue;
  stock[k] = { plant: String(s.plant).trim(), qty: q, price: String(s.price == null ? '' : s.price).trim(), link: String(s.link == null ? '' : s.link).trim() };
}
const rows = $input.all().map(i => i.json).filter(r => r && r.request_id && r.email && r.plant);
const optedOut = new Set(rows.filter(r => yes(r.opt_out)).map(r => norm(r.email)));
const sentToday = new Set(rows.filter(r => yes(r.notified) && String(r.notified_date || '').slice(0, 10) === today).map(r => norm(r.email)));
const remaining = Math.max(0, CAP - sentToday.size);
const groups = {};
for (const r of rows) {
  const em = norm(r.email);
  if (yes(r.notified) || optedOut.has(em) || !EMAIL.test(em)) continue;
  const s = stock[norm(r.plant)];
  if (!s || s.qty < MINQ) continue;
  const g = groups[em] = groups[em] || { email: String(r.email).trim(), customer: '', rows: [], plants: [], firstDate: '9999' };
  if (!g.customer && String(r.customer || '').trim()) g.customer = String(r.customer).trim();
  g.rows.push({ request_id: String(r.request_id), plant: s.plant });
  if (!g.plants.some(p => norm(p.plant) === norm(s.plant))) g.plants.push(s);
  const d = String(r.requested_date || '').slice(0, 10); if (d && d < g.firstDate) g.firstDate = d;
}
const list = Object.values(groups).sort((a, b) => (a.firstDate < b.firstDate ? -1 : a.firstDate > b.firstDate ? 1 : (a.email < b.email ? -1 : 1))).slice(0, remaining);
return list.map(g => {
  const n = g.plants.length;
  const lines = g.plants.map(p => '- ' + p.plant + (p.price ? ' (' + c.currency + p.price + ')' : '') + (p.link ? ': ' + p.link : ''));
  const subject = n === 1 ? g.plants[0].plant + ' is back in stock at ' + c.businessName : n + ' plants you asked about are back in stock at ' + c.businessName;
  const text = 'Hi ' + first(g.customer) + ',\n\nGood news: ' + (n === 1 ? 'a plant you asked about is back in stock' : 'plants you asked about are back in stock') + ' at ' + c.businessName + ':\n\n' + lines.join('\n') + '\n\nStock is limited and sold first come, first served. ' + c.contactLine + '\n\nYou are getting this one note because you asked us to tell you when these plants arrive. ' + c.optOutText + '\n\n' + c.businessName;
  return { json: { email: g.email, customer: g.customer, subject, text, rows: g.rows, count: n, today } };
});
"""
EXPAND = code('Expand rows', r"""
const out = [];
for (const it of $('Build notifications').all()) {
  for (const r of it.json.rows) out.push({ json: { request_id: r.request_id, plant: r.plant, notified: 'yes', notified_date: it.json.today, notified_to: it.json.email } });
}
return out;
""")
MARK = gs('Mark notified', 'Waitlist', 'update', {'columns': {'mappingMode': 'defineBelow', 'value': {'request_id': '={{ $json.request_id }}', 'notified': '={{ $json.notified }}', 'notified_date': '={{ $json.notified_date }}'}, 'matchingColumns': ['request_id'], 'schema': []}})
LOG = gs('Log notification', 'Log', 'append', {'columns': {'mappingMode': 'defineBelow', 'value': {'date': "={{ $('Expand rows').item.json.notified_date }}", 'request_id': "={{ $('Expand rows').item.json.request_id }}", 'email': "={{ $('Expand rows').item.json.notified_to }}", 'plant': "={{ $('Expand rows').item.json.plant }}"}, 'matchingColumns': [], 'schema': []}})
SETUP = ['Create a Google Sheet with three tabs: Stock, Waitlist and Log. Use the header rows in the sample files (sample/ folder). Copy the sheet ID from its URL into the Config node (sheetId).',
  'Stock tab: one row per plant with plant, qty (number you update when stock arrives or sells), price (optional) and link (optional product page). Waitlist tab: request_id (any unique value), customer, email, plant (spelled as in Stock), requested_date (YYYY-MM-DD), notified, notified_date, opt_out. Leave notified, notified_date and opt_out empty for new requests. Log tab: date, request_id, email, plant.',
  'In Config set your shop name, contact line, opt-out text, dailyCap (maximum customers emailed per day) and notifyMinQty (minimum qty that counts as in stock).',
  'Attach credentials on nodes with a warning icon: Google Sheets OAuth2 (three sheet nodes plus update and append) and your SMTP account. Only email people who asked to be told: consent and email rules vary by country. Add an opt_out value (yes) for anyone who asks to stop.',
  'Run once with Execute workflow using one test row with your own email address, check the email and that notified and notified_date were filled in, then activate. The flow checks the sheet every hour: it emails each waiting customer once per plant (the notified column is the memory) and groups several plants for one customer into one email.']
A('10', 'backinstock', 'Back-In-Stock Waitlist: tell waiting customers when a plant is back', 'Plant shops',
  'Checks your Stock and Waitlist sheets every hour. When a plant someone is waiting for has stock again, it emails only the people waiting for that plant, one note per customer (several plants are listed in one email), respects the opt-out column and a daily send cap, then marks the requests as notified and logs them.',
  hourly(1), [cfg(**CFG), READ_STOCK, PACK, READ_WAIT, code('Build notifications', BUILD), mail('Send email', '$json.email', '$json.subject', '$json.text'), EXPAND, MARK, LOG], {}, SETUP)
os.makedirs(os.path.join(OUT, 'workflows'), exist_ok=True)
for a in g.AUTOS:
    wf = g.build(a)
    for n in wf['nodes']:
        if n['type'] == 'n8n-nodes-base.googleSheets' and n['parameters'].get('operation') == 'read': n['alwaysOutputData'] = True
    json.dump(wf, open(os.path.join(OUT, 'workflows', 'back-in-stock-waitlist.json'), 'w'), indent=1, ensure_ascii=False)
print('built')
