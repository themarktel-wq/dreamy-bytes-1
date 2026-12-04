"""python3 build_docs.py -> dist/docs/*.docx (policies, support macros, dispute guide). Text comes from ai-dropship p07 data (docs/_data.json)."""
import json, os
from docx import Document
from docx.shared import Pt, RGBColor
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(f'{HERE}/docs/_data.json', encoding='utf-8'))
OUT = f'{HERE}/dist/docs'; os.makedirs(OUT, exist_ok=True)
NOTE = 'DRAFT TEMPLATE, NOT LEGAL ADVICE. Fill every [bracket], check it against the laws where you sell, and have a qualified person review it before you publish.'

def newdoc(title, sub):
    d = Document(); st = d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(11)
    d.add_heading(title, 0); p = d.add_paragraph(sub); p.runs[0].italic = True
    q = d.add_paragraph(NOTE); q.runs[0].bold = True; q.runs[0].font.color.rgb = RGBColor(0xB0, 0x30, 0x20)
    return d

PRIVACY = [('What we collect', 'When you order or contact us we collect your name, email, delivery address, phone number and order details. Payments are handled by [payment provider]; we do not store full card numbers. Our website may also use cookies and similar tools for the basket, analytics and [advertising, if used].'),
 ('How we use it', 'To process and deliver orders, answer your questions, handle returns, prevent fraud, meet legal duties and, where you agree, send marketing email. You can unsubscribe at any time using the link in any email.'),
 ('Who we share it with', 'Suppliers and carriers (so they can deliver), payment and platform providers, analytics and email tools, and authorities where the law requires. We do not sell your personal data. Some providers are outside your country: [describe safeguards].'),
 ('How long we keep it', 'Order records for [period] for tax and legal reasons. Marketing data until you unsubscribe. Support emails for [period].'),
 ('Your rights', 'Depending on where you live you may ask to see, correct, delete or export your data, or object to marketing. Email [privacy email] and we will reply within [30] days.'),
 ('Contact', '[Business name], [address], [privacy email].')]
TERMS = [('About these terms', 'By ordering from [Store name] you agree to these terms. We are [business name], [address], [email].'),
 ('Orders and prices', 'Prices are shown in [currency] and include or exclude taxes as shown at checkout. We may cancel an order if an item is unavailable or priced in error, and will refund you in full.'),
 ('Delivery', 'See our Shipping policy. Delivery times are estimates. Import duties and taxes may apply in your country.'),
 ('Returns and refunds', 'See our Return and refund policy. Nothing here limits any rights you have by law.'),
 ('Product information', 'We describe products as accurately as we can, but colours may differ slightly by screen. Use products as instructed. Check the product page for materials and care.'),
 ('Liability', 'Nothing excludes liability that cannot be excluded by law. Otherwise our liability is limited to the price you paid for the product, to the extent the law allows.'),
 ('Law and complaints', 'These terms follow the law of [country or state]. Contact us first at [email] and we will try to fix any problem.')]

# 1 policies
d = newdoc('Store Policies Pack', 'Shipping, returns, damaged items, contact, privacy and terms. Edit and paste into your store.')
d.add_paragraph('Words in [brackets] or {curly braces} are placeholders: replace each one. Keep promises you can really keep.')
for k, v in D['POL'].items(): d.add_heading(k, 1); d.add_paragraph(v)
d.add_heading('Privacy policy', 1)
for h, t in PRIVACY: d.add_heading(h, 2); d.add_paragraph(t)
d.add_heading('Terms of service', 1)
for h, t in TERMS: d.add_heading(h, 2); d.add_paragraph(t)
d.save(f'{OUT}/01-store-policies-pack.docx')

# 2 macros
d = newdoc('Customer Support Macros (51)', 'Ready replies grouped by situation. Replace {placeholders} and send. Greeting and sign-off lines are at the end.')
n = 0
for cat, arr in D['MAC'].items():
    d.add_heading(cat, 1)
    for ti, body in arr: n += 1; d.add_heading(f'{n}. {ti}', 2); d.add_paragraph(body)
d.add_heading('Greetings and sign-offs', 1)
for k, v in D['TONE'].items(): d.add_paragraph(f"{k}: {v['g']}  ...  {v['e'].replace(chr(10), ' ')}")
d.add_paragraph('Placeholders you will fill: ' + ', '.join('{' + k + '}' for k in D['DEFV']))
d.save(f'{OUT}/02-support-macros-51.docx')

# 3 disputes
d = newdoc('Payment Dispute Response Kit', 'For each common dispute reason: what evidence to gather and a letter to adapt. Dispute rules differ by processor, so follow your processor\'s own form and deadline.')
d.add_heading('Always', 1)
for t in ['Reply before the deadline shown in your payment dashboard.', 'Be factual and calm. Never insult the customer or the bank.', 'Attach only real evidence: screenshots, emails, tracking, policies.', 'Keep a copy of everything you send.', 'If you really made a mistake, refund instead of fighting: it is often cheaper.']: d.add_paragraph(t, style='List Bullet')
for k, r in D['REASONS'].items():
    d.add_heading(k, 1); d.add_heading('Evidence to collect', 2)
    for e in r['ev']: d.add_paragraph(e, style='List Bullet')
    d.add_heading('Letter template', 2)
    d.add_paragraph(f"To the dispute team,\n\nRe: order {{order}}, amount {{amount}}, dated {{date}}.\n\n{r['intro']}\n\n[List each evidence item you attach and what it shows, with dates.]\n\nWe also include our policies as shown to the customer at checkout. For these reasons we ask that the dispute be resolved in our favour.\n\nKind regards,\n{{store}} {{name}}\n{{email}}")
d.add_heading('Prevention checklist', 1)
for t in ['Clear shipping times on product and checkout pages.', 'Tracking on every order and a tracking email.', 'A recognisable name on the card statement and an easy contact email.', 'Reply to support emails within 24 hours.', 'Offer a fair refund before the customer calls the bank.']: d.add_paragraph(t, style='List Bullet')
d.save(f'{OUT}/03-dispute-response-kit.docx')
print(os.listdir(OUT))
