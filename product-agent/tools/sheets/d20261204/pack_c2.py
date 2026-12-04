# Lane C 2026-12-04 build2 packaging. usage (from product-agent/): python3 tools/sheets/d20261204/pack_c2.py
import os, shutil, subprocess, json, csv
from openpyxl import Workbook
R = 'daily/2026-12-04/lane-C/products'
RES = {
 'C06': 'Shipping is the largest margin threat (12-25% of revenue claimed) and underpricing is a common mistake, per subscription-box platform and vendor articles listed in lane-C/research-subscription-box-makers.md | see that file for URLs | 2026-12-04 | qual | medium (vendor claims).',
 'C07': 'Over/under-ordering and per-box cost drift are common pains for box makers; MOQ and pack-size rounding is the mechanism | lane-C/research-subscription-box-makers.md | 2026-12-04 | qual | medium.',
 'C08': '10-20% of payments fail on first attempt and involuntary churn is 20-40% of churn (vendor claims, ProfitWell cited) | lane-C/research-subscription-box-makers.md | 2026-12-04 | quant | low-medium (vendor claims, not verified independently).',
 'C09': 'Retention depends on communication and owners lack time to write copy | lane-C/research-subscription-box-makers.md | 2026-12-04 | qual | medium.',
 'C10': 'Tools disagree on whether fragrance load is a percent of wax or of total weight (Craftybase and others) | lane-C/research-handmade-soap-candle-makers.md | 2026-12-04 | qual | medium.'}
P = [
 dict(k='C06', slug='boxmargin-subscription-box-unit-economics-calculator', id='d20261204-C06', name='BoxMargin: Subscription Box Unit Economics and Payback Calculator', usd=29, pkr=8120, acc='#5b3fb5', type='single-file-html-app-or-builder', sw=True,
  cover=('BoxMargin', 'Subscription box unit economics', 'Margin, LTV and CAC payback|Shipping share vs your guide|A/B scenarios with a chart', 'One HTML file, works offline'),
  desc='A calculator for subscription box makers. Enter price, the items in the box, packaging, labor, shipping, payment fees, CAC and churn, and see contribution per box, margin, shipping as a share of revenue, LTV, LTV/CAC, payback months with and without churn, and the price you need for a target margin. Compare two scenarios side by side and see a cumulative-profit chart.',
  feats=['Itemised cost stack: add or remove items, packaging, labor, shipping, payment % and fixed fee, other per box', 'Contribution per box, margin %, shipping cost as % of revenue with an editable guide (default 15%) and a flag', 'LTV = contribution / churn, LTV / CAC, payback ignoring churn and payback with churn', 'Price needed for your target margin', 'Scenario A and B side by side with a compare table and Copy A to B', 'Canvas chart of cumulative profit per acquired subscriber with payback dots', 'CSV export; saves in your browser as you type; works offline'],
  who='Founders and operators of small subscription box businesses deciding on price, shipping and acquisition spend.',
  files=[], concept='Per-box cost stack to margin, then churn-based LTV and CAC payback, with A/B scenarios.',
  qa=['Playwright (Chromium) suite tools/tests/d20261204_boxmargin.test.js: 34 checks pass (cost, contribution, margin, shipping share, LTV, LTV/CAC, payback and price-for-margin all matched against an independent calculation; guide change; zero churn, 100% churn, zero CAC, loss-making box, impossible target margin; validation of negative, empty and over-100 values; add/remove/escape of item names; chart series closed form and non-blank canvas; chart horizon; Copy A to B; persistence; CSV export; reset; corrupted saved data; no overflow at 390 px; no console errors).'],
  notqa=['Chromium only: not tested in Safari, Firefox or a real phone', 'Model is simple: constant churn, no taxes, returns, free boxes, discounts or fixed overhead', 'The 15% shipping guide is a default from vendor articles, not a rule; set your own', 'Results are only as good as your inputs; not financial advice', 'Not tested with a real box business\'s numbers']),
 dict(k='C07', slug='box-curation-order-planner', id='d20261204-C07', name='Box Curation and Order Planner', usd=24, pkr=6720, acc='#5b3fb5', type='excel-google-sheets-template', sw=False,
  cover=('Box Curation and Order Planner', 'Plan each month\'s box and order', 'Orders rounded to MOQ and pack|Leftover units and value|Real cost per box by month', 'Excel / Google Sheets, no macros'),
  desc='Plan each month\'s subscription box: theme, subscriber forecast with a buffer, and every item with its supplier, unit cost, minimum order quantity and pack size. The workbook rounds orders up to MOQ and pack size, shows order cost, leftover units and their value, and the real cost per box including leftovers, with margin by month and totals by supplier.',
  feats=['Months: theme, forecast, buffer %, boxes to build (rounded up), price and other cost per box (up to 12 months)', 'Items: month, supplier, unit cost, MOQ, pack size, quantity per box; calculated order quantity, order cost, leftover units and value, HIGH LEFTOVER flag with an editable threshold', 'Summary: order cost, leftover value, effective cost per box, margin per box and margin % by month; totals by supplier', 'Two charts, 6 sample months and 30 sample order lines, Start Here guide, no macros'],
  who='Subscription box makers who order stock monthly and want the true cost per box.',
  files=[('tools/sheets/d20261204/out/BoxOrderPlanner.xlsx', 'BoxOrderPlanner.xlsx')], concept='Monthly box order planner with MOQ and pack-size rounding and leftover costing.',
  qa=['Built with openpyxl (tools/sheets/d20261204/lanec2.py). Recalculated with LibreOffice headless: 1,402 formulas, zero errors, 26 value checks (boxes to build, units needed, MOQ and pack rounding, order cost, leftover units and value, HIGH LEFTOVER flag, monthly cost per box and margin, totals, supplier totals) computed independently in Python and matched.'],
  notqa=['Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)', 'Sample suppliers, prices, MOQs and themes are made up', 'Leftover stock is counted as a cost in the month it was bought (no carry-over of unused stock)', 'Capacity: 12 months, 150 item lines, 10 suppliers; not tested with real supplier quotes']),
 dict(k='C08', slug='failed-payment-nudge-recovery-email-sequence', id='d20261204-C08', name='Failed Payment Nudge: Recovery Email Sequence n8n Flow', usd=29, pkr=8120, acc='#2f9e44', type='n8n-workflows', sw=True,
  cover=('Failed Payment Nudge', 'Recovery email sequence (n8n)', 'Webhook in, 3 emails out|Stops when the customer has paid|Editable days and copy', 'n8n workflow + sample payload'),
  desc='An n8n workflow that receives a failed-payment event, logs it to a Google Sheet, then waits and sends up to three friendly reminder emails with the update-payment link (default day 1, 3 and 7). Before each email it checks the sheet and stops if the customer has paid. The last email says the subscription will be paused on a date you set.',
  feats=['Webhook trigger (POST JSON) -> validation -> log to a Recoveries sheet', 'Three Wait steps with editable days (Config: step1Days, step2Days, step3Days, pauseAfterDays) and a check that the day numbers are in order', 'Before each email: reads the sheet and stops if paid = yes or status = paid for that event', 'Friendly copy for reminder 1, reminder 2 and a final notice with a pause date; includes the update link and amount', 'Invalid events (bad email, non-https link, no subscription id, zero amount) are ignored; names are stripped of line breaks', 'Sample payload, sample sheet and a setup guide'],
  who='Subscription box and small subscription businesses that want to recover failed payments without a paid dunning tool.',
  files=[('tools/n8n/d20261204/out/workflows/failed-payment-nudge.json', 'failed-payment-nudge.json')], concept='Three-step failed payment recovery sequence driven by a webhook, stopping when paid.',
  qa=['Workflow generated by tools/n8n/d20261204/build.py and run through the local simulator (sim.js) with mocked Google Sheets and email: 18 of 18 scenarios pass (all three emails; paid before email 1, after 1 and after 2; row not found; another event paid; status = paid; missing or invalid email; non-https and javascript links; missing subscription id; bad amount; empty body; default name and plan; line breaks in names; custom days; bad day order rejected with an error; wait amounts 1, 2 and 4 days checked).'],
  notqa=['SIMULATOR ONLY: never run inside a real n8n instance. Wait nodes were not run for real days, and no real Google Sheets or SMTP call was made. A node may ask you to re-select a field on import', 'Only the webhook route is included: the "sheet-poll" alternative from the plan was NOT built', 'The workflow only STOPS on paid if something sets paid = yes in the sheet: that link to your billing tool is yours to set up', 'Email wording is generic; check it against your terms and local rules on messaging. Not tested with a real billing provider']),
 dict(k='C09', slug='subscriber-message-pack-lifecycle-email-templates', id='d20261204-C09', name='Subscriber Message Pack: Welcome, Skip, Save-Offer and Late-Box Templates', usd=15, pkr=4200, acc='#5b3fb5', type='docx-pdf-doc-template', sw=False,
  cover=('Subscriber Message Pack', 'Lifecycle email templates', '10 messages, 2 tones each|Welcome, skip, save-offer, late box|Word + plain-text copies', 'Word (.docx) + .txt'),
  desc='Ten ready-to-edit emails for the whole subscriber lifecycle of a subscription box, each in a friendly and a professional version: welcome, shipping notice, delayed-box apology, skip, pause, two cancel-save offers, payment failed, win-back and review request. A Word document plus two plain-text files for pasting.',
  feats=['10 messages x 2 tones = 20 ready emails with subject lines', 'Cancel-save offer A (skip or pause instead) and offer B (a concession you choose)', 'Placeholders in yellow [brackets]; a "when to use" note on each message', 'Subscriber-Message-Pack.docx plus messages-friendly.txt and messages-professional.txt'],
  who='Small subscription box owners who have no time to write customer copy.',
  files=[], concept='Subscriber lifecycle email templates in two tones, with placeholders.',
  qa=['Built with python-docx (tools/docs/d20261204_message_pack.py) from one data structure that also writes the two .txt files, so the copies match. The docx converted to PDF with LibreOffice without errors (11 pages) and a page was reviewed as an image.'],
  notqa=['Not opened in Microsoft Word itself (LibreOffice only)', 'No claims of results are made, but wording must be checked by you: offers, dates and reasons must be true for your business', 'Consent, unsubscribe and marketing rules differ by country and are not covered: templates only, no legal advice', 'Not tested on real subscribers']),
 dict(k='C10', slug='waxmath-candle-soap-batch-calculator', id='d20261204-C10', name='WaxMath: Candle and Soap Batch Calculator with Cost per Unit', usd=19, pkr=5320, acc='#a8641a', type='single-file-html-app-or-builder', sw=True,
  cover=('WaxMath', 'Candle and soap batch calculator', 'Fragrance load: % of wax or % of total|Batch cost and cost per unit|Retail and wholesale price', 'One HTML file, works offline'),
  desc='A batch calculator for candle and soap makers. Enter the number of units, fill weight, wax and fragrance costs and a fragrance load with a switch for percent of wax versus percent of total weight, and get grams of wax and fragrance for the batch, batch cost, cost per unit and the retail and wholesale price at your target margin. Soap mode works from oils weight and fragrance percent. Save recipes and print a batch sheet.',
  feats=['Candle mode: units, fill weight, load % with wax-basis or total-basis toggle (shows both percentages), waste allowance, wax, fragrance, wick, container, label, other and labor costs', 'Soap mode: oils weight, fragrance % of oils, oils and fragrance cost, lye/water/additives, wraps and labor', 'Cost per unit, retail price at your target margin, wholesale price and wholesale margin', 'Saved recipes (name, load, delete), printable batch sheet with ingredient tick boxes', 'Saves in your browser; works offline'],
  who='Small candle and soap makers who price by feel and mix up fragrance load bases.',
  files=[], concept='Batch calculator with a fragrance-load basis toggle tied to costs, cost per unit and price.',
  qa=['Playwright (Chromium) suite tools/tests/d20261204_waxmath.test.js: 30 checks pass (wax and fragrance split for both bases, both percentages shown, batch cost, retail, wholesale and wholesale margin against an independent calculation, basis conversion gives the same batch, no-fragrance and zero-waste cases, soap mode numbers, validation, recipe save, overwrite, load, delete, escaping, persistence, print sheet in print media, corrupted data fallback, no overflow at 390 px, no console errors). A bug found by the test run (saved data was ignored after reload) was fixed before delivery.'],
  notqa=['Chromium only: not tested in Safari, Firefox or a real phone', 'No real printing on paper tested', 'Lye amounts are NOT calculated (use a lye calculator); no safety, labeling or regulatory guidance; fragrance maximums are your own responsibility', 'Does not model wax shrinkage or fragrance oil density; weights only', 'Not tested with a real maker\'s recipes']),
]
status = []
for p in P:
    d = os.path.join(R, p['slug']); os.makedirs(d, exist_ok=True)
    for src, dst in p['files']: shutil.copy(src, os.path.join(d, dst))
    t, s, b, f = p['cover']
    subprocess.run(['python3', 'tools/covers/cover.py', os.path.join(d, 'cover.png'), t, s, b, p['acc'], f], check=True)
    open(os.path.join(d, 'README.md'), 'w').write('# %s\n\n%s\n\n**What you get**\n%s\n\n**Who it is for:** %s\n\n**Notes:** sample data is made up, not real results or market benchmarks. This is a planning and record-keeping tool; it is not legal, tax or financial advice.\n\nPrice: Rs %s PKR (about $%d USD)\n' % (p['name'], p['desc'], '\n'.join('- ' + x for x in p['feats']), p['who'], format(p['pkr'], ','), p['usd']))
    open(os.path.join(d, 'brief.md'), 'w').write('# Brief: %s\nNiche: lane C 2026-12-04 (S3 build 2)\nConcept: %s\nResearch: %s\nConfidence: medium or lower; no evidence of buyer demand for this specific product. Price: $%d / Rs %s.\n' % (p['name'], p['concept'], RES[p['k']], p['usd'], format(p['pkr'], ',')))
    open(os.path.join(d, 'qa-report.md'), 'w').write('# QA: %s\n\n**Tested**\n%s\n\n**NOT tested**\n%s\n\nState: pass\n' % (p['name'], '\n'.join('- ' + x for x in p['qa']), '\n'.join('- ' + x for x in p['notqa'])))
    status.append(dict(id=p['id'], name=p['name'], slug=p['slug'], state='delivered', type=p['type'], software=p['sw'], note=p['qa'][0][:160]))
# C08 sample payload, sheet and setup
d = os.path.join(R, 'failed-payment-nudge-recovery-email-sequence'); os.makedirs(d + '/sample', exist_ok=True)
json.dump(dict(event_id='evt_1001', subscription_id='sub_1001', customer_email='ana@example.com', customer_name='Ana Silva', plan='Monthly Tea Box', amount=29.0, currency='USD', update_url='https://billing.example.com/update/abc123'), open(d + '/sample/failed-payment-event.json', 'w'), indent=1)
hdr = ['event_id', 'subscription_id', 'customer_email', 'customer_name', 'plan', 'amount_text', 'update_url', 'received_at', 'pause_date', 'status', 'paid']
with open(d + '/sample/recoveries-header.csv', 'w', newline='') as fh: csv.writer(fh).writerow(hdr)
wb = Workbook(); ws = wb.active; ws.title = 'Recoveries'; ws.append(hdr)
for c in ws[1]: c.font = c.font.copy(bold=True)
for col in 'ABCDEFGHIJK': ws.column_dimensions[col].width = 20
wb.save(d + '/sample/recoveries-header.xlsx')
open(d + '/SETUP.md', 'w').write('''# Failed Payment Nudge setup (about 20 minutes)

1. In n8n choose Workflows > Import from file and pick `failed-payment-nudge.json`.
2. Create a Google Sheet with a tab named **Recoveries**. Import `sample/recoveries-header.xlsx` (or paste the header from the csv). Copy the sheet ID from the URL into the **Config** node (sheetId).
3. In Config set businessName, supportEmail, emailFrom, step1Days (1), step2Days (3), step3Days (7) and pauseAfterDays (10, at least step3Days). Days are counted from the failed payment.
4. Attach credentials on nodes with a warning icon: Google Sheets OAuth2 and your SMTP account.
5. Copy the Production URL of the Webhook node into your billing tool, Zapier, Make or another n8n flow and POST JSON like `sample/failed-payment-event.json` whenever a payment fails. Required: subscription_id, customer_email, an https update_url and an amount above 0.
6. IMPORTANT, the stop rule: before each email the workflow reads the Recoveries sheet and stops if the row for that event_id has `paid` = yes (or `status` = paid). Make sure something sets that cell when the customer pays (by hand, or with a second flow from your billing tool). Otherwise the sequence keeps sending until it ends.
7. Test with your own email first, then activate the workflow.

## What you should know
- Events with an invalid email, a non-https link, no subscription_id or an amount of 0 are ignored: nothing is sent or stored.
- The workflow only keeps running while n8n is running and the Wait nodes can resume (self-hosted n8n needs persistent storage).
- Only email customers you have a billing relationship with, and edit the wording to match your terms. Consent and messaging rules differ by country.
- Tested in a simulator only, never in a live n8n. The Sheet-poll alternative mentioned in the plan was not built.
''')
json.dump(status, open('daily/2026-12-04/lane-C/status-build2.json', 'w'), indent=1)
print('packed', len(status))
