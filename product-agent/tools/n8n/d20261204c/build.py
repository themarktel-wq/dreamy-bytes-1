# StaleStock Alert (C04): weekly aging-listing markdown digest. Run: python3 build.py <outdir>  (then node sim.js <outdir>)
import sys, os, json
sys.path.insert(0, '..')
from g import *
import g
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
SH = lambda: {'googleSheetsOAuth2Api': {'id': '', 'name': 'Google Sheets account'}}
CFG = dict(businessName='Your Resale Shop', sheetId='PASTE-YOUR-GOOGLE-SHEET-ID', ownerEmail='you@yourdomain.com', emailFrom='you@yourdomain.com', markdownTiers='30:10,60:20,90:30', minProfit='3', cooldownDays='14', currency='$')
PREDICT = r"""
const c = $('Config').first().json;
const tiers = String(c.markdownTiers || '').split(',').map(s => s.trim().split(':').map(Number)).filter(t => t.length === 2 && t[0] >= 0 && t[1] > 0 && t[1] < 100).sort((a, b) => a[0] - b[0]);
const minProfit = Number(c.minProfit) || 0, COOL = Number(c.cooldownDays) || 0, cur = String(c.currency || '$');
const DAY = 864e5;
const parse = s => { const m = String(s || '').trim().match(/^(\d{4})-(\d{2})-(\d{2})/); if (!m) return null; const t = Date.UTC(+m[1], +m[2] - 1, +m[3]); return isNaN(t) ? null : t; };
const now = new Date(); const today = Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate());
const todayStr = new Date(today).toISOString().slice(0, 10);
const money = x => cur + (Math.round(x * 100) / 100).toFixed(2);
const out = [];
for (const r of $input.all().map(i => i.json)) {
  if (!r || !r.item_id) continue;
  if (String(r.status || '').trim().toLowerCase() !== 'listed') continue;
  const listed = parse(r.list_date), price = Number(r.list_price);
  if (listed === null || !(price > 0)) continue;
  const age = Math.floor((today - listed) / DAY);
  let pct = 0; for (const t of tiers) if (age >= t[0]) pct = t[1];
  if (!pct) continue;
  const lf = parse(r.last_flagged);
  if (lf !== null && (today - lf) / DAY < COOL) continue;
  const hasCost = r.cost !== undefined && String(r.cost).trim() !== '' && !isNaN(Number(r.cost));
  const floor = hasCost ? Math.round((Number(r.cost) + minProfit) * 100) / 100 : null;
  let sug = Math.ceil(price * (1 - pct / 100) * 100 - 1e-9) / 100; let note = '';
  if (floor !== null && sug < floor) { sug = floor; note = 'held at your floor (cost + minimum profit)'; }
  if (floor !== null && floor >= price) { sug = price; note = 'no room to mark down: at or below your floor. Consider a bundle, a relist or a donation.'; }
  if (floor === null) note = 'cost missing: floor not applied';
  const dropPct = Math.round((1 - sug / price) * 1000) / 10;
  const name = String(r.item || r.item_id).trim(), plat = String(r.platform || '').trim();
  const msg = sug < price ? 'Price drop: ' + name + ' is now ' + money(sug) + ' (was ' + money(price) + '). Offers welcome.' : 'Still available: ' + name + '. Bundle with another item for a discount?';
  out.push({ json: { item_id: String(r.item_id), item: name, platform: plat, age, tier_pct: pct, list_price: price, suggested: sug, drop_pct: dropPct, note, relist_message: msg, today: todayStr } });
}
return out;
"""
DIGEST = r"""
const c = $('Config').first().json; const cur = String(c.currency || '$');
const items = $('Predict markdown').all().map(i => i.json);
const money = x => cur + (Math.round(x * 100) / 100).toFixed(2);
const lines = items.map(i => '- ' + i.item + (i.platform ? ' (' + i.platform + ')' : '') + ', listed ' + i.age + ' days: ' + money(i.list_price) + ' -> ' + money(i.suggested) + (i.drop_pct ? ' (-' + i.drop_pct + '%)' : '') + (i.note ? ' [' + i.note + ']' : '') + '\n  Draft: ' + i.relist_message);
return [{ json: { count: items.length, subject: 'Stale listings: ' + items.length + ' to mark down', text: 'Weekly stale stock for ' + c.businessName + '. ' + items.length + ' listing' + (items.length === 1 ? '' : 's') + ' need a look:\n\n' + lines.join('\n') + '\n\nSuggested prices are drafts. Edit the price on the platform yourself.' } }];
"""
READ = N('Read Listings', 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'read', 'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'}, 'sheetName': {'__rl': True, 'value': 'Listings', 'mode': 'name'}, 'options': {}}, SH())
MARK = N('Mark flagged', 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'update', 'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'}, 'sheetName': {'__rl': True, 'value': 'Listings', 'mode': 'name'},
  'columns': {'mappingMode': 'defineBelow', 'value': {'item_id': "={{ $json.item_id }}", 'last_flagged': "={{ $json.today }}", 'suggested_price': "={{ $json.suggested }}"}, 'matchingColumns': ['item_id'], 'schema': []}, 'options': {}}, SH())
CHAT = N('Chat digest (optional, disabled)', 'n8n-nodes-base.httpRequest', 4.2, {'method': 'POST', 'url': 'https://api.telegram.org/botYOUR_BOT_TOKEN/sendMessage', 'sendBody': True, 'specifyBody': 'json',
  'jsonBody': "={{ JSON.stringify({chat_id: 'YOUR_CHAT_ID', text: $json.text}) }}", 'options': {}})
SETUP = ['Create a Google Sheet with a tab named Listings using the header row in sample/listings-sample.csv (or import listings-sample.xlsx). Copy the sheet ID from its URL into the Config node (sheetId). Dates are YYYY-MM-DD (format the column as plain text).',
  'Columns: item_id (unique), item, platform, list_price, list_date, cost, status (only rows marked listed are checked) and last_flagged / suggested_price, which the workflow fills in.',
  'In Config set your shop name, ownerEmail (where the digest goes), markdownTiers (age:percent pairs, default 30:10,60:20,90:30), minProfit (the profit you refuse to go below, default 3) and cooldownDays (do not flag the same item again within this many days, default 14).',
  'Attach credentials on nodes with a warning icon: Google Sheets OAuth2 and your SMTP account.',
  'Run once with Execute workflow and check the email. The Telegram node is disabled; to use it, add your bot token and chat id, then enable it. The workflow never changes prices on any platform: you apply the suggestions yourself.']
A('01', 'stalestock', 'StaleStock Alert: weekly markdown digest for aging listings', 'Resale',
  'Runs every Monday at 08:00. Reads your Listings sheet, finds listings older than your first tier, suggests a markdown by age tier (never below cost + minimum profit), drafts a price-drop message and emails you one digest. Writes last_flagged back so items are not repeated within the cooldown.',
  ('cron', {'field': 'weeks', 'weeksInterval': 1, 'triggerAtDay': [1], 'triggerAtHour': 8, 'triggerAtMinute': 0}),
  [cfg(**CFG), READ, code('Predict markdown', PREDICT), MARK, code('Build digest', DIGEST), mail('Send digest', "$('Config').first().json.ownerEmail", '$json.subject', '$json.text'), CHAT], {}, SETUP)
os.makedirs(os.path.join(OUT, 'workflows'), exist_ok=True)
for a in g.AUTOS:
    wf = g.build(a)
    for n in wf['nodes']:
        if n['type'] == 'n8n-nodes-base.googleSheets' and n['parameters'].get('operation') == 'read': n['alwaysOutputData'] = True
        if n['name'].startswith('Chat digest'): n['disabled'] = True
        if n['name'] == 'Build digest': n['executeOnce'] = True
    json.dump(wf, open(os.path.join(OUT, 'workflows', 'stalestock-weekly-digest.json'), 'w'), indent=1, ensure_ascii=False)
print('built')
