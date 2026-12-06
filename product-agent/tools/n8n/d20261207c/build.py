# Weight Ticket Chase (C04): 2 workflows. Run: python3 build.py <outdir>  (then node sim.js <outdir>)
import sys, os, json
sys.path.insert(0, '..')
from g import *
import g
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
SH = lambda: {'googleSheetsOAuth2Api': {'id': '', 'name': 'Google Sheets account'}}
CFG = dict(businessName='Your Dumpster Rentals', officeEmail='office@yourdomain.com', emailFrom='office@yourdomain.com', sheetId='PASTE-YOUR-GOOGLE-SHEET-ID', staleDays='2', cooldownDays='2', currency='$')
RD = lambda: N('Read Rentals', 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'read', 'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'}, 'sheetName': {'__rl': True, 'value': 'Rentals', 'mode': 'name'}, 'options': {}}, SH())
STALE = r"""
const c = $('Config').first().json; const DAY = 864e5; const STALE = Number(c.staleDays) || 0, COOL = Number(c.cooldownDays) || 0;
const parse = s => { const m = String(s || '').trim().match(/^(\d{4})-(\d{2})-(\d{2})/); if (!m) return null; const t = Date.UTC(+m[1], +m[2] - 1, +m[3]); return isNaN(t) ? null : t; };
const now = new Date(); const today = Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate()); const todayStr = new Date(today).toISOString().slice(0, 10);
const out = [];
for (const r of $input.all().map(i => i.json)) {
  if (!r || !r.rental_id) continue;
  if (!/awaiting/i.test(String(r.status || ''))) continue;
  const pk = parse(r.pickup_date); if (pk === null) continue;
  const age = Math.round((today - pk) / DAY); if (age < STALE) continue;
  const lr = parse(r.last_reminded); if (lr !== null && (today - lr) / DAY < COOL) continue;
  out.push({ json: { rental_id: String(r.rental_id), customer: r.customer, size: r.size, pickup_date: String(r.pickup_date).slice(0, 10), age, today: todayStr } });
}
return out;
"""
DIGEST1 = r"""
const c = $('Config').first().json; const items = $('Find stale tickets').all().map(i => i.json).sort((a, b) => b.age - a.age);
const lines = items.map(i => '- ' + i.rental_id + ' | ' + (i.customer || '') + ' | ' + (i.size || '') + ' | picked up ' + i.pickup_date + ' | ' + i.age + ' day' + (i.age === 1 ? '' : 's') + ' ago');
return [{ json: { count: items.length, subject: 'Weight tickets missing: ' + items.length + ' rental' + (items.length === 1 ? '' : 's'), text: c.businessName + ': these dumpsters were picked up but no landfill weight ticket has been entered yet. Get the ticket from the driver or the landfill so the overage can be billed:\n\n' + lines.join('\n') + '\n\nWhen the ticket arrives, send it to the weight-ticket webhook (or change the status in the sheet).' } }];
"""
MARK1 = N('Mark reminded', 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'update', 'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'}, 'sheetName': {'__rl': True, 'value': 'Rentals', 'mode': 'name'},
  'columns': {'mappingMode': 'defineBelow', 'value': {'rental_id': '={{ $json.rental_id }}', 'last_reminded': '={{ $json.today }}'}, 'matchingColumns': ['rental_id'], 'schema': []}, 'options': {}}, SH())
COMPUTE = r"""
const c = $('Config').first().json; const b = $('Webhook').first().json.body || {}; const cur = String(c.currency || '$'); const DAY = 864e5;
const parse = s => { const m = String(s || '').trim().match(/^(\d{4})-(\d{2})-(\d{2})/); if (!m) return null; const t = Date.UTC(+m[1], +m[2] - 1, +m[3]); return isNaN(t) ? null : t; };
const money = x => cur + (Math.round(x * 100) / 100).toFixed(2);
const rid = String(b.rental_id || '').trim(); const tons = Number(b.tons);
const err = why => [{ json: { error: true, subject: 'Weight ticket problem: ' + (rid || 'no rental id'), text: 'A weight ticket could not be processed: ' + why + '\nReceived: rental_id=' + rid + ', tons=' + (b.tons === undefined || b.tons === null ? '(none)' : String(b.tons)) + ', ticket_no=' + (b.ticket_no || '') + '.\nNothing was changed in the sheet.' } }];
if (!rid) return err('rental_id is missing.');
if (!(tons >= 0) || String(b.tons).trim() === '' || b.tons === null) return err('tons is missing or not a number.');
const r = $input.all().map(i => i.json).find(x => x && String(x.rental_id).trim() === rid);
if (!r) return err('rental ' + rid + ' was not found in the Rentals sheet.');
const dv = parse(r.delivery_date), pk = parse(r.pickup_date);
if (dv === null || pk === null || pk < dv) return err('rental ' + rid + ' needs valid delivery_date and pickup_date (YYYY-MM-DD, pickup not before delivery).');
const num = (v, d) => { const n = Number(v); return v === '' || v === undefined || isNaN(n) ? d : n; };
const incDays = num(r.included_days, 7), dFee = num(r.daily_fee, 0), incTons = num(r.included_tons, 0), rate = num(r.overage_rate, 0), base = num(r.base_price, 0);
const days = Math.round((pk - dv) / DAY); const od = Math.max(0, days - incDays); const oFee = od * dFee;
const ot = Math.round(Math.max(0, tons - incTons) * 100) / 100; const oCh = ot * rate; const total = base + oFee + oCh;
const lines = ['Base rental (' + (r.size || 'dumpster') + ', ' + incDays + ' days, ' + incTons + ' tons included): ' + money(base), 'Days on site: ' + days + (od ? ' -> ' + od + ' overdue day' + (od === 1 ? '' : 's') + ' x ' + money(dFee) + ' = ' + money(oFee) : ' (within included days)'), 'Weight: ' + tons + ' tons' + (ot ? ' -> ' + ot + ' tons over x ' + money(rate) + ' = ' + money(oCh) : ' (within included tons)')];
const now = new Date(); const today = new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate())).toISOString().slice(0, 10);
return [{ json: { error: false, rental_id: rid, customer: r.customer, customer_email: r.email || '', tons, overage_tons: ot, overage_charge: oCh, overdue_days: od, overdue_fee: oFee, total, ticket_no: String(b.ticket_no || ''), today,
  subject: 'DRAFT invoice: ' + rid + ' ' + (r.customer || '') + ' (' + money(total) + ')', text: 'DRAFT overage invoice for review. Not sent to the customer.\n\nCustomer: ' + (r.customer || '') + (r.email ? ' <' + r.email + '>' : '') + '\nRental: ' + rid + (b.ticket_no ? ' | ticket ' + b.ticket_no : '') + '\n\n' + lines.join('\n') + '\n\nTOTAL: ' + money(total) + '\n\nCheck the ticket against the sheet, then invoice from your accounting tool.' } }];
"""
UPD = N('Update rental row', 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'update', 'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'}, 'sheetName': {'__rl': True, 'value': 'Rentals', 'mode': 'name'},
  'columns': {'mappingMode': 'defineBelow', 'value': {'rental_id': '={{ $json.rental_id }}', 'status': "={{ 'ticket received' }}", 'tons': '={{ $json.tons }}', 'overage_charge': '={{ $json.overage_charge }}', 'overdue_fee': '={{ $json.overdue_fee }}', 'total': '={{ $json.total }}', 'ticket_no': '={{ $json.ticket_no }}'}, 'matchingColumns': ['rental_id'], 'schema': []}, 'options': {}}, SH())
SETUP1 = ['Create a Google Sheet with a tab named Rentals using the header row in sample/rentals-sample.csv (or import rentals-sample.xlsx). Copy the sheet ID from its URL into the Config node (sheetId). Dates are YYYY-MM-DD (format the columns as plain text).',
  'Status column: use "out" while the dumpster is on site and "awaiting ticket" once it has been picked up and you are waiting for the landfill weight ticket. This workflow only looks at rows whose status contains "awaiting".',
  'In Config set businessName, officeEmail (who gets the reminder), emailFrom, staleDays (remind when the pickup was at least this many days ago, default 2) and cooldownDays (do not remind about the same rental again within this many days, default 2).',
  'Attach credentials on nodes with a warning icon: Google Sheets OAuth2 and your SMTP account. Run once with Execute workflow, check the email, then activate (runs daily at 08:00).']
SETUP2 = ['Use the same Rentals sheet as workflow 1. Per rental, fill base_price, included_days, daily_fee, included_tons and overage_rate: the workflow takes the contract terms from these columns.',
  'Copy the Production URL of the Webhook node. When a weight ticket arrives (driver app, form, or your own sheet automation) POST JSON: {"rental_id":"R001","tons":2.4,"ticket_no":"T-1234"}. See sample/weight-ticket-sample.json.',
  'The workflow works out overdue days and overage tons, writes the result back to the row (status "ticket received") and emails a DRAFT invoice to officeEmail. It never emails the customer: you review and invoice from your accounting tool.',
  'Attach credentials: Google Sheets OAuth2 and SMTP. Test with a copy of your sheet first.']
A('01', 'ticket-reminder', 'Weight Ticket Chase 1: daily reminder for missing landfill tickets', 'Waste',
  'Runs every day at 08:00. Finds rentals that were picked up but still have no weight ticket (status contains "awaiting") after N days and emails the office one list, most overdue first. Writes last_reminded back so the same rental is not repeated within the cooldown.',
  ('cron', {'field': 'days', 'daysInterval': 1, 'triggerAtHour': 8, 'triggerAtMinute': 0}),
  [cfg(**CFG), RD(), code('Find stale tickets', STALE), MARK1, code('Build digest', DIGEST1), mail('Email office reminder', "$('Config').first().json.officeEmail", '$json.subject', '$json.text')], {}, SETUP1)
A('02', 'ticket-invoice', 'Weight Ticket Chase 2: weight ticket in, overage invoice draft out', 'Waste',
  'A webhook receives a landfill weight ticket (rental_id, tons, ticket_no). The workflow looks up the rental terms, works out overdue days and overage tons, writes the result back to the sheet and emails the office a DRAFT invoice.',
  ('webhook', 'weight-ticket'),
  [cfg(**CFG), RD(), code('Compute overage', COMPUTE),
   iff('$json.error', [mail('Alert office (problem)', "$('Config').first().json.officeEmail", '$json.subject', '$json.text')],
     [UPD, mail('Email invoice draft', "$('Config').first().json.officeEmail", '$json.subject', '$json.text')])], {}, SETUP2)
os.makedirs(os.path.join(OUT, 'workflows'), exist_ok=True); names = {}
for a in g.AUTOS:
    wf = g.build(a)
    for n in wf['nodes']:
        if n['type'] == 'n8n-nodes-base.googleSheets' and n['parameters'].get('operation') == 'read': n['alwaysOutputData'] = True
        if n['type'] == 'n8n-nodes-base.webhook': n['parameters'].update({'httpMethod': 'POST', 'responseMode': 'onReceived'})
        if n['name'] == 'Build digest': n['executeOnce'] = True
    fn = 'weight-ticket-chase-%s-%s.json' % (a['num'], a['slug']); json.dump(wf, open(os.path.join(OUT, 'workflows', fn), 'w'), indent=1, ensure_ascii=False); names[a['slug']] = fn
json.dump(names, open('names.json', 'w')); print('built', len(names))
