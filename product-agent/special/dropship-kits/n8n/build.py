"""Builds the 8 AI Dropship Autopilot workflows with the repo's n8n generator, then run the simulator:
   cd special/dropship-kits/n8n && python3 build.py && node ../../../tools/n8n/sim.js
"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'tools', 'n8n'))
from g import *
import g
os.chdir(HERE)
SH = lambda: {'googleSheetsOAuth2Api': {'id': '', 'name': 'Google Sheets account'}}
def sheet_update(name, cols, tab='Orders'):
    return N(name, 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'update', 'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'}, 'sheetName': {'__rl': True, 'value': tab, 'mode': 'name'},
        'columns': {'mappingMode': 'defineBelow', 'value': {k: '={{ ' + v + ' }}' for k, v in cols.items()}, 'matchingColumns': ['order'], 'schema': []}, 'options': {}}, SH())
def sheet_read_tab(name, tab='Orders'):
    n = sheet_read(name); n['p']['sheetName'] = {'__rl': True, 'value': tab, 'mode': 'name'}; return n
def sheet_append_tab(name, tab):
    n = sheet_append(name); n['p']['sheetName'] = {'__rl': True, 'value': tab, 'mode': 'name'}; return n
BASE = dict(businessName='Your Store', sheetId='PASTE-YOUR-GOOGLE-SHEET-ID', emailFrom='you@yourstore.com', supplierEmail='orders@your-supplier.com', ownerEmail='you@yourstore.com', deliveryDays='7-15', trackingUrl='https://t.17track.net/en#nums=', reviewLink='https://yourstore.com/review', reviewAfterDays='10', promisedDays='15', slackWebhook='https://hooks.slack.com/services/XXX/YYY/ZZZ')
DAY = "const DAY = 864e5; const parse = s => { const m = String(s || '').trim().match(/^(\\d{4})-(\\d{2})-(\\d{2})/); if (!m) return null; const t = Date.UTC(+m[1], +m[2] - 1, +m[3]); return isNaN(t) ? null : t; }; const now = new Date(); const today = Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate()); const todayStr = new Date(today).toISOString().slice(0, 10);\n"
SHOP = {'id': 1001, 'name': '#1001', 'email': 'sam@example.com', 'total_price': '44.80', 'currency': 'USD', 'created_at': '2026-12-01T10:00:00Z', 'customer': {'first_name': 'Sam'}, 'shipping_address': {'name': 'Sam Rivera', 'address1': '12 Oak Road', 'city': 'Austin', 'zip': '73301', 'country': 'United States', 'phone': '+15125550100'},
        'line_items': [{'title': 'Foldable Travel Water Bottle', 'quantity': 2, 'sku': 'PET-001', 'price': '22.40'}]}
NORM_ORDER = norm("""const o = b;
const items = (o.line_items || []).map(l => l.quantity + ' x ' + l.title + (l.sku ? ' [' + l.sku + ']' : ''));
const a = o.shipping_address || {};
if (!o.name || !o.email || !items.length || !a.address1) throw new Error('Order is missing name, email, items or address');
return [{ json: { order: String(o.name), email: String(o.email), first: (o.customer && o.customer.first_name) || a.name || 'there', items: items.join('; '), itemsList: items.join('\\n'), address: [a.name, a.address1, a.city, a.zip, a.country].filter(Boolean).join(', '), phone: a.phone || '', total: o.currency + ' ' + o.total_price, date: String(o.created_at || '').slice(0, 10) } }];""")
G = []
# 01 order -> supplier
A('01', 'order-to-supplier', 'Order to supplier: log, brief the supplier, confirm to the customer', 'Fulfilment',
  'When a Shopify order arrives, logs it in your Orders sheet, emails your supplier a clean fulfilment brief (items and address), and sends the customer an honest confirmation with the delivery window you set. Stops with an error instead of sending a half-filled order.',
  ('webhook', 'dropship-order'), [cfg(**BASE), NORM_ORDER,
   sheet_append_tab('Log order', 'Orders'),
   mail('Brief supplier', "$('Config').first().json.supplierEmail", "'New order ' + $json.order + ' to fulfil'", "'Please fulfil this order and reply with the tracking number.\\n\\nOrder: ' + $json.order + '\\nItems:\\n' + $json.itemsList + '\\n\\nShip to: ' + $json.address + '\\nPhone: ' + $json.phone"),
   mail('Confirm to customer', '$json.email', "'Your order ' + $json.order + ' is confirmed'", "'Hi ' + $json.first + ',\\n\\nThank you for your order ' + $json.order + ' (' + $json.items + ').\\nWe are preparing it now. Delivery usually takes ' + $('Config').first().json.deliveryDays + ' days after dispatch, and we will email your tracking number as soon as it ships.\\n\\nQuestions? Just reply to this email.\\n\\n' + $('Config').first().json.businessName")],
  SHOP, ['Shopify admin > Settings > Notifications > Webhooks > Create webhook: event Order creation, format JSON, URL = the Production URL of the Webhook node.', 'Google Sheet: add a tab called Orders with header row: order, email, first, items, address, phone, total, date, tracking, status, ship_date, review_asked, delay_noticed. Put the sheet ID in Config (sheetId).', 'Set supplierEmail, emailFrom and deliveryDays (be honest about real delivery times) in Config.', 'Attach credentials: Google Sheets OAuth2 and your SMTP account. Send a test order first.'],
  expect=['Log order', 'Brief supplier', 'Confirm to customer'])
# 02 tracking updater
A('02', 'tracking-updater', 'Tracking updater: email customers when you add a tracking number', 'Fulfilment',
  'Every hour checks the Orders sheet. When you (or your supplier) paste a tracking number next to an order marked NEW, the customer gets a tracking email and the row becomes SHIPPED with today as ship_date.',
  cron(9), [cfg(**BASE), sheet_read_tab('Read orders'),
   code('Find new tracking', DAY + """const out = [];
for (const it of $input.all()) { const r = it.json; if (!r.order || !r.email) continue; if (String(r.status || '').toUpperCase() !== 'NEW') continue; const t = String(r.tracking || '').trim(); if (!t) continue;
 out.push({ json: { order: String(r.order), email: String(r.email), first: r.first || 'there', tracking: t, link: $('Config').first().json.trackingUrl + encodeURIComponent(t), today: todayStr } }); }
return out;"""),
   mail('Email tracking', '$json.email', "'Your order ' + $json.order + ' has shipped'", "'Hi ' + $json.first + ',\\n\\nGood news: your order ' + $json.order + ' is on its way.\\nTracking number: ' + $json.tracking + '\\nTrack it here: ' + $json.link + '\\n\\nTracking can take 24-48 hours to start updating. Delivery usually takes ' + $('Config').first().json.deliveryDays + ' days.\\n\\n' + $('Config').first().json.businessName"),
   sheet_update('Mark shipped', {'order': '$json.order', 'status': "'SHIPPED'", 'ship_date': '$json.today'})],
  {}, ['Uses the same Orders tab as workflow 01. Fill the tracking column when the supplier sends you a number.', 'Set trackingUrl in Config to your preferred tracking page (the number is added to the end).', 'Attach Google Sheets and SMTP credentials. Run once with Execute workflow, then activate.'],
  mocks={'Read orders': [{'order': '#1001', 'email': 'sam@example.com', 'first': 'Sam', 'status': 'NEW', 'tracking': 'LX123456789CN'}, {'order': '#1002', 'email': 'b@example.com', 'first': 'Bo', 'status': 'NEW', 'tracking': ''}, {'order': '#1003', 'email': 'c@example.com', 'first': 'Cy', 'status': 'SHIPPED', 'tracking': 'ZZ1'}]},
  expect=['Find new tracking', 'Email tracking', 'Mark shipped'])
# 03 abandoned cart with AI
A('03', 'abandoned-cart-ai', 'Abandoned cart: AI writes a short friendly reminder', 'Recovery',
  'When a checkout is abandoned, an AI model drafts a short, honest reminder (no fake urgency, no invented discounts) listing what was left in the cart, then emails it and logs it. Uses your own AI key.',
  ('webhook', 'abandoned-cart'), [cfg(**BASE, aiTone='warm, short, plain English, no pressure'), norm("""const o = b; const items = (o.line_items || []).map(l => l.quantity + ' x ' + l.title);
if (!o.email || !items.length) throw new Error('Missing email or cart items');
return [{ json: { email: String(o.email), first: (o.customer && o.customer.first_name) || 'there', items: items.join(', '), url: String(o.abandoned_checkout_url || ''), total: (o.currency || '') + ' ' + (o.total_price || '') } }];"""),
   ai('Write reminder', 'You write short abandoned-cart emails for a small online store. Tone: as instructed. Never invent discounts, deadlines, stock levels or reviews. Reply as JSON: {"subject":"...","body":"..."} where body is 3 to 5 short sentences ending with a line saying the customer can reply with any question.', "JSON.stringify({tone: $('Config').first().json.aiTone, firstName: $json.first, items: $json.items, store: $('Config').first().json.businessName})"),
   code('Build email', "const j = $input.first().json; const a = j.ai || {}; if (!a.subject || !a.body) throw new Error('AI did not return a subject and body'); return [{ json: { ...j, subject: a.subject, text: a.body + (j.url ? '\\n\\nYour cart: ' + j.url : '') + '\\n\\n' + $('Config').first().json.businessName } }];"),
   mail('Send reminder', '$json.email', '$json.subject', '$json.text'), sheet_append_tab('Log reminder', 'Reminders')],
  {'email': 'sam@example.com', 'customer': {'first_name': 'Sam'}, 'line_items': [{'title': 'Foldable Travel Water Bottle', 'quantity': 1}], 'currency': 'USD', 'total_price': '24.90', 'abandoned_checkout_url': 'https://yourstore.com/checkouts/abc'},
  ['Shopify webhook: event Checkout creation or an abandoned-checkout app that can POST JSON, pointing at the Production URL.', 'Create an HTTP Header Auth credential named exactly as shown on the AI node (Authorization: Bearer YOUR_KEY). Works with OpenAI or any OpenAI-compatible service: set aiBaseUrl and aiModel in Config.', 'Add a Reminders tab to the sheet (any header). Always read the first few AI emails before enabling this for real customers.', 'Check local rules on marketing emails and consent before sending.'],
  mocks={'AI: Write reminder': {'subject': 'Still thinking about your water bottle?', 'body': 'Hi Sam, you left a Foldable Travel Water Bottle in your cart. It is still there if you would like it. If you have any question about it, just reply to this email.'}},
  expect=['Build email', 'Send reminder', 'Log reminder'])
# 04 AI product description
A('04', 'ai-product-description', 'AI product description writer: title, benefits, SEO and honest claims', 'Content',
  'Send a product name and a few facts. An AI model writes a clean description, 5 benefit bullets, an SEO title and meta description, and a short FAQ, with a rule against medical, safety and made-up claims. The result is emailed to you and saved to a Descriptions tab.',
  ('webhook', 'product-description'), [cfg(**BASE), norm("""if (!b.title || !b.facts) throw new Error('Send title and facts');
return [{ json: { title: String(b.title), facts: String(b.facts), audience: String(b.audience || 'general shoppers'), price: String(b.price || '') } }];"""),
   ai('Write listing', 'You write honest ecommerce product copy. Use only the facts given. Never claim health, safety, certification or performance results that are not in the facts. Never invent reviews, numbers or brand names. Reply as JSON: {"description":"2 short paragraphs","bullets":["5 benefit bullets"],"seoTitle":"max 60 chars","metaDescription":"max 155 chars","faq":[{"q":"","a":""}]}', "JSON.stringify({title: $json.title, facts: $json.facts, audience: $json.audience, price: $json.price})"),
   code('Format listing', "const j = $input.first().json; const a = j.ai || {}; if (!a.description || !Array.isArray(a.bullets)) throw new Error('AI did not return a description and bullets'); const bullets = a.bullets.map(x => '- ' + x).join('\\n'); const faq = (a.faq || []).map(f => 'Q: ' + f.q + '\\nA: ' + f.a).join('\\n\\n'); return [{ json: { title: j.title, description: a.description, bullets: a.bullets.join(' | '), seoTitle: a.seoTitle || '', metaDescription: a.metaDescription || '', text: j.title + '\\n\\n' + a.description + '\\n\\n' + bullets + '\\n\\nSEO title: ' + (a.seoTitle || '') + '\\nMeta: ' + (a.metaDescription || '') + '\\n\\n' + faq } }];"),
   sheet_append_tab('Save description', 'Descriptions'), mail('Email me the copy', "$('Config').first().json.ownerEmail", "'Product copy: ' + $json.title", '$json.text')],
  {'title': 'Foldable Travel Water Bottle', 'facts': '500 ml, flip-out bowl, lock cap, food-grade plastic, folds flat', 'audience': 'dog owners', 'price': '24.90'},
  ['POST JSON {title, facts, audience, price} to the Production URL (a simple form, Zapier-style tool, or curl).', 'Add the AI credential (see workflow 03) and a Descriptions tab in the sheet.', 'Always read AI copy before publishing. It can be wrong. Add real facts: it can only use what you give it.'],
  mocks={'AI: Write listing': {'description': 'A foldable bottle with a built-in bowl for walks and trips.\n\nIt holds about 500 ml and folds flat when empty.', 'bullets': ['Built-in flip-out bowl', 'Lock cap helps stop drips', 'Food-grade plastic', 'Folds flat', 'Easy to rinse'], 'seoTitle': 'Foldable Travel Water Bottle for Dogs', 'metaDescription': 'A 500 ml foldable bottle with a flip-out bowl for walks and trips.', 'faq': [{'q': 'Is it dishwasher safe?', 'a': 'Check the care note on the product page.'}]}},
  expect=['Format listing', 'Save description', 'Email me the copy'])
# 05 review request
A('05', 'review-request', 'Review request: ask after delivery, once', 'Reviews',
  'Every day finds orders shipped a set number of days ago that have not been asked yet, emails a polite review request with your review link, and marks them so nobody is asked twice.',
  cron(10), [cfg(**BASE), sheet_read_tab('Read orders'),
   code('Find orders to ask', DAY + """const N = Number($('Config').first().json.reviewAfterDays) || 10; const out = [];
for (const it of $input.all()) { const r = it.json; if (!r.order || !r.email) continue; if (String(r.status || '').toUpperCase() !== 'SHIPPED') continue; if (String(r.review_asked || '').trim()) continue; const sd = parse(r.ship_date); if (sd === null) continue; const age = Math.floor((today - sd) / DAY); if (age < N) continue; out.push({ json: { order: String(r.order), email: String(r.email), first: r.first || 'there', age, today: todayStr } }); }
return out;"""),
   mail('Send review request', '$json.email', "'How was your order ' + $json.order + '?'", "'Hi ' + $json.first + ',\\n\\nYour order ' + $json.order + ' should have reached you by now. We hope you like it. If you have a minute, an honest review helps other shoppers: ' + $('Config').first().json.reviewLink + '\\n\\nIf anything is not right, reply to this email and we will fix it first.\\n\\n' + $('Config').first().json.businessName"),
   sheet_update('Mark asked', {'order': '$json.order', 'review_asked': '$json.today'})],
  {}, ['Uses the Orders tab (ship_date is filled by workflow 02).', 'Set reviewLink and reviewAfterDays in Config. Only ask for honest reviews: never offer money or gifts for positive ones.', 'Attach Google Sheets and SMTP credentials.'],
  mocks={'Read orders': [{'order': '#1001', 'email': 'sam@example.com', 'first': 'Sam', 'status': 'SHIPPED', 'ship_date': '__AGO14__', 'review_asked': ''}, {'order': '#1002', 'email': 'b@example.com', 'first': 'Bo', 'status': 'SHIPPED', 'ship_date': '__AGO3__', 'review_asked': ''}, {'order': '#1003', 'email': 'c@example.com', 'first': 'Cy', 'status': 'SHIPPED', 'ship_date': '__AGO14__', 'review_asked': '2026-11-20'}]},
  expect=['Find orders to ask', 'Send review request', 'Mark asked'])
# 06 late delivery watch
A('06', 'late-delivery-watch', 'Late delivery watch: warn the customer before they ask', 'Support',
  'Every morning finds shipped orders that are past your promised delivery days and emails each customer an honest update with a refund option, then emails you the list. Fewer angry tickets and fewer disputes.',
  cron(8), [cfg(**BASE), sheet_read_tab('Read orders'),
   code('Find late orders', DAY + """const P = Number($('Config').first().json.promisedDays) || 15; const out = [];
for (const it of $input.all()) { const r = it.json; if (!r.order || !r.email) continue; if (String(r.status || '').toUpperCase() !== 'SHIPPED') continue; if (String(r.delay_noticed || '').trim()) continue; const sd = parse(r.ship_date); if (sd === null) continue; const age = Math.floor((today - sd) / DAY); if (age <= P) continue; out.push({ json: { order: String(r.order), email: String(r.email), first: r.first || 'there', tracking: r.tracking || '', age, promised: P, today: todayStr } }); }
return out;"""),
   mail('Email customer', '$json.email', "'An update on your order ' + $json.order", "'Hi ' + $json.first + ',\\n\\nYour order ' + $json.order + ' is taking longer than we promised (' + $json.age + ' days since dispatch, we said ' + $json.promised + '). We are sorry. ' + ($json.tracking ? 'Tracking: ' + $json.tracking + '. ' : '') + 'We are checking with the carrier today.\\n\\nIf you would rather not wait, reply and we will refund you in full.\\n\\n' + $('Config').first().json.businessName"),
   sheet_update('Mark noticed', {'order': '$json.order', 'delay_noticed': '$json.today'}),
   code('Summarise for me', "const items = $('Find late orders').all().map(i => i.json); return [{ json: { subject: items.length + ' late orders', text: 'These orders passed the promised days and the customers were emailed:\\n' + items.map(i => '- ' + i.order + ' (' + i.age + ' days, tracking ' + (i.tracking || 'none') + ')').join('\\n') } }];"),
   mail('Email me the list', "$('Config').first().json.ownerEmail", '$json.subject', '$json.text')],
  {}, ['Set promisedDays in Config to the delivery window you advertise.', 'Uses the Orders tab. Chase the carrier or supplier for every order in your daily list.', 'Attach Google Sheets and SMTP credentials.'],
  mocks={'Read orders': [{'order': '#1001', 'email': 'sam@example.com', 'first': 'Sam', 'status': 'SHIPPED', 'ship_date': '__AGO100__', 'tracking': 'LX1', 'delay_noticed': ''}, {'order': '#1002', 'email': 'b@example.com', 'first': 'Bo', 'status': 'SHIPPED', 'ship_date': '__AGO3__', 'tracking': 'LX2', 'delay_noticed': ''}]},
  expect=['Find late orders', 'Email customer', 'Mark noticed', 'Email me the list'])
# 07 daily digest
A('07', 'daily-sales-digest', 'Daily sales digest: yesterday at a glance', 'Reporting',
  'Every morning emails you yesterday\'s orders, revenue, items sold and orders waiting for tracking, plus how many orders are late. One look, no dashboard.',
  cron(7), [cfg(**BASE), sheet_read_tab('Read orders'),
   code('Build digest', DAY + """const y = new Date(today - DAY).toISOString().slice(0, 10); const P = Number($('Config').first().json.promisedDays) || 15; let orders = 0, rev = 0, waiting = 0, late = 0, cur = '';
for (const it of $input.all()) { const r = it.json; if (!r.order) continue; const st = String(r.status || '').toUpperCase(); if (String(r.date || '').slice(0, 10) === y) { orders++; const m = String(r.total || '').match(/([A-Z]{3})?\\s*([0-9.,]+)/); if (m) { rev += Number(String(m[2]).replace(/,/g, '')) || 0; cur = cur || m[1] || ''; } } if (st === 'NEW') waiting++; if (st === 'SHIPPED') { const sd = parse(r.ship_date); if (sd !== null && Math.floor((today - sd) / DAY) > P) late++; } }
return [{ json: { subject: 'Daily digest: ' + orders + ' orders yesterday', text: 'Store report for ' + y + '\\n\\nOrders: ' + orders + '\\nRevenue: ' + cur + ' ' + (Math.round(rev * 100) / 100).toFixed(2) + '\\nWaiting for tracking: ' + waiting + '\\nShipped and past ' + P + ' days: ' + late } }];"""),
   mail('Send digest', "$('Config').first().json.ownerEmail", '$json.subject', '$json.text')],
  {}, ['Uses the Orders tab (date column is the order date, total like "USD 44.80").', 'Set ownerEmail and promisedDays in Config. Attach Google Sheets and SMTP credentials.'],
  mocks={'Read orders': [{'order': '#1', 'date': '__AGO1__', 'total': 'USD 44.80', 'status': 'NEW'}, {'order': '#2', 'date': '__AGO1__', 'total': 'USD 20.00', 'status': 'SHIPPED', 'ship_date': '__AGO3__'}, {'order': '#3', 'date': '__AGO100__', 'total': 'USD 10.00', 'status': 'SHIPPED', 'ship_date': '__AGO100__'}]},
  expect=['Build digest', 'Send digest'])
# 08 COD confirmation
A('08', 'cod-confirmation', 'COD order confirmation: text the buyer before you ship', 'Fulfilment',
  'For cash-on-delivery orders, sends the buyer an SMS asking them to confirm the order and address (reply YES), and pings you in Slack. Orders that are not confirmed can be held, which cuts refused parcels and wasted shipping.',
  ('webhook', 'cod-order'), [cfg(**BASE, twilioSid='ACXXXXXXXX', twilioFrom='+15550000000'), norm("""const o = b; const a = o.shipping_address || {}; const phone = String(a.phone || o.phone || '').trim();
if (!o.name || !phone) throw new Error('COD order needs an order name and a phone number');
return [{ json: { order: String(o.name), phone, first: (o.customer && o.customer.first_name) || a.name || 'there', total: (o.currency || '') + ' ' + (o.total_price || ''), address: [a.address1, a.city, a.zip].filter(Boolean).join(', ') } }];"""),
   http('Send SMS (Twilio)', 'POST', "={{ 'https://api.twilio.com/2010-04-01/Accounts/' + $('Config').first().json.twilioSid + '/Messages.json' }}", None, 'Twilio (Basic Auth)', form={'To': '$json.phone', 'From': "$('Config').first().json.twilioFrom", 'Body': "'Hi ' + $json.first + ', this is ' + $('Config').first().json.businessName + '. Please confirm your cash-on-delivery order ' + $json.order + ' (' + $json.total + ') to ' + $json.address + '. Reply YES to confirm or call us to change it.'"}),
   slack('Alert me', "'COD order ' + $json.order + ' (' + $json.total + '): confirmation SMS sent to ' + $json.phone + '. Hold shipping until the buyer replies YES.'")],
  {'name': '#2001', 'currency': 'PKR', 'total_price': '4500', 'customer': {'first_name': 'Ali'}, 'shipping_address': {'name': 'Ali Khan', 'address1': 'House 5, Street 3', 'city': 'Lahore', 'zip': '54000', 'phone': '+923001234567'}},
  ['Create a Twilio account (or swap this node for your local SMS or WhatsApp provider). Add Basic Auth credentials named as shown on the node and set twilioSid and twilioFrom in Config.', 'In Shopify, create an Order creation webhook that only fires for COD (use a flow or payment-gateway filter) pointing at the Production URL.', 'Reading replies is up to you: when a buyer answers YES, change the order status in your Orders sheet. Follow local SMS rules and get consent.'],
  expect=['Send SMS (Twilio)', 'Alert me'])
os.makedirs('workflows', exist_ok=True)
g.emit('workflows')
for fn in os.listdir('workflows'):
    p = os.path.join('workflows', fn); wf = json.load(open(p))
    for n in wf['nodes']:
        if n['type'] == 'n8n-nodes-base.googleSheets' and n['parameters'].get('operation') == 'read': n['alwaysOutputData'] = True
    json.dump(wf, open(p, 'w'), indent=1, ensure_ascii=False)
print(len(g.AUTOS), 'workflows written')
