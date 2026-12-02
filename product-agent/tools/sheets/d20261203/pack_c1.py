import os, shutil, subprocess, json, csv, datetime
from openpyxl import Workbook
R = 'daily/2026-12-03/lane-C/products'
SRC = 'a.k.a'
P = [
 dict(slug='tankledger-livestock-batch-survival-tracker', id='d20261203-C01', name='TankLedger: Livestock Batch Survival and True-Cost Tracker', usd=24, pkr=6720, acc='#0b7285',
  cover=('TankLedger', 'Livestock batch survival and true cost', 'Cost per SURVIVING animal|Supplier loss scorecard|Credit-claim list', 'Excel / Google Sheets, no macros'),
  desc='Tracks every fish, coral or small-animal batch from the wholesaler invoice to the sale and shows the cost per SURVIVING animal, so mortality is priced into your shelf price instead of hidden. It also scores your suppliers by loss rate and lists the batches where a credit claim is still open.',
  feats=['Batches sheet: batch id, date, supplier, species, quantity, unit cost, freight share, shelf price, with automatic deaths, survivors, loss %, true cost per survivor and margin', 'Events sheet: died-quarantine, died-display, DOA, sold and credit entries tied to a batch', 'Supplier scorecard (batches, loss %, true cost per survivor, rating)', 'Credit-claim list: deaths inside your claim window (default 3 days, editable) that are not yet credited, with the dollar value', 'Loss threshold (default 15%, editable) turns high-loss batches red', '20 sample batches from 3 made-up suppliers, Start Here guide, drop-down lists, no macros'],
  who='Owners and staff of independent fish, reef and pet stores that buy livestock from wholesalers every week.',
  files=[('tools/sheets/d20261203/out/TankLedger.xlsx', 'TankLedger.xlsx')],
  concept='Per-batch survival costing: cost per surviving animal, supplier loss scorecard and open credit claims in one workbook.',
  qa=['Built with openpyxl (tools/sheets/d20261203/lanec1.py). Recalculated with LibreOffice headless: 3,577 formulas, zero errors, 19 value checks (batch cost, deaths, survivors, true cost per survivor, claimable deaths and open claim value computed independently in Python and matched).', 'Checked the dashboard scorecard and claim list output by reading the recalculated values (3 suppliers, 4 open-claim batches in the sample).'],
  notqa=['Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)', 'No real shop data', 'Sheet protection is not applied (grey formula cells can be overwritten)', 'Capacity: 200 batches and 500 events before the formulas must be copied down']),
 dict(slug='quarantineboard-livestock-quarantine-bay-board', id='d20261203-C02', name='QuarantineBoard: Livestock Quarantine Bay Board', usd=29, pkr=8120, acc='#0b7285',
  cover=('QuarantineBoard', 'Livestock quarantine bay board', 'Days left per bay|Daily check log|Release sign-off checklist', 'One HTML file, works offline'),
  desc='A visual board for incoming livestock in quarantine: one card per bay with days left, a daily check button (OK or concern, with a note and initials), a release checklist with sign-off, and printable bay cards. It replaces the whiteboard and the memory, and works offline in any browser.',
  feats=['Card per bay: species, quantity, supplier, arrival date, day X of N, progress bar, colour status (in progress, concern, ready, overdue)', 'Daily check with OK/concern, note and initials; shows "check due" or "checked today"', 'Release dialog with an editable checklist; early release needs a reason; sign-off with initials; release history table', 'Settings: shop name, 1 to 40 bays, quarantine days (default 14), checklist items', 'Printable bay cards with a day-by-day tick grid', 'Export / import JSON backup, demo data button, data stays in your browser'],
  who='Fish store owners and staff running 4 to 20 quarantine tanks.',
  files=[('daily/2026-12-03/lane-C/products/quarantineboard-livestock-quarantine-bay-board/QuarantineBoard.html', None)],
  concept='Whiteboard replacement for quarantine bays: countdown, daily checks, release checklist and printable cards in a single offline HTML file.',
  qa=['Playwright (Chromium) suite tools/tests/d20261203_quarantineboard.test.js: 32 checks pass (settings, add bay, day counting, daily check ok/concern, same-day replacement, release checklist, early-release rules, overdue, escaping of HTML, reload persistence, export/import round trip, bad import rejected, demo data, print cards and print CSS, no console errors, no horizontal overflow at 390 px width).', 'Two defects found by the tests and fixed before delivery: the early-release box did not hide, and demo data did not fit a smaller board.'],
  notqa=['Chromium only: not tested in Safari or Firefox or on a phone', 'No real printing or print preview on paper (print CSS checked by emulating print media)', 'Browser storage can be cleared by the browser: use Export JSON regularly', 'Not tested with real shop workflow']),
 dict(slug='liveguarantee-desk-claim-calculator', id='d20261203-C03', name='LiveGuarantee Desk: Livestock Guarantee Claim Calculator and Policy Builder', usd=25, pkr=7000, acc='#1971c2',
  cover=('LiveGuarantee Desk', 'Livestock guarantee claims and policy', 'Same decision every time|Policy sign + receipt line|Claims log + CSV', 'One HTML file, works offline'),
  desc='Staff enter the sale date, item, price and claim reason; the tool applies YOUR shop guarantee rules (window per category, replacement, credit or refund, exclusions, proof required) and returns a consistent decision with a copyable customer note. It also builds a printable policy sign and a receipt line, and logs claims for supplier credit.',
  feats=['Policy editor: categories with window days and remedy, exclusions list, proof toggle, shop name, currency, A4 or Letter', 'Claim form gives eligible / not eligible / pending, with the reason (for example "day 8 of a 7-day window") and the value', 'Copyable customer note for each outcome', 'Claims log with CSV export, JSON backup and restore, cost by month and approved claims by supplier', 'Printable policy sign and a receipt line', 'Boundary rule: a claim on the last day of the window is accepted'],
  who='Independent pet and fish shop staff handling livestock complaints at the till.',
  files=[('daily/2026-12-03/lane-C/products/liveguarantee-desk-claim-calculator/LiveGuaranteeDesk.html', None)],
  concept='Rule-based claim desk plus a policy sign generator, so livestock complaints get the same fair answer from every staff member.',
  qa=['Playwright (Chromium) suite tools/tests/d20261203_liveguarantee.test.js: 36 checks pass (eligible, boundary day 7 and day 8, same-day, missing proof, exclusion, small-animal and coral remedies, date errors, log, monthly and supplier tables, CSV export and formula-injection guard, policy edits changing decisions, proof toggle, duplicate category names, sign preview, receipt line, Letter page size, print CSS, persistence, JSON backup and restore, bad file rejected, HTML escaping, no console errors, no overflow at 390 px).'],
  notqa=['Chromium only: not tested in Safari, Firefox or on a phone', 'Not legal advice: the default policy values are placeholders, and consumer-protection rules differ by country', 'No real printing on paper tested', 'Not tested by real shop staff']),
 dict(slug='foodrunout-pet-food-reorder-reminder', id='d20261203-C04', name='FoodRunOut: Pet Food Reorder Reminder n8n Flow', usd=29, pkr=8120, acc='#2f9e44',
  cover=('FoodRunOut', 'Pet food reorder reminder (n8n)', 'Predicts the run-out date|Branded email reminder|No subscription fee', 'n8n workflow + sample sheet'),
  desc='A daily n8n workflow that reads a Google Sheet of customers (bag size, daily feed rate, last purchase), predicts the day each customer runs out of food and sends a store-branded reminder by email, so repeat sales do not drift to chain autoship programs. Includes a sample sheet and a setup guide.',
  feats=['Schedule trigger every day at 08:00 -> Google Sheets read -> run-out prediction (bag kg / kg per day) -> reminder within your window (default 5 days before run-out)', 'No repeat nagging: writes last_reminded back to the sheet; cooldown and a lapse limit (defaults 10 and 21 days) are editable', 'Email by default; WhatsApp Cloud API node ready for you to configure (channel switch in Config)', 'Skips inactive customers, bad dates or numbers and rows without the needed contact detail', 'Sample customers sheet (csv and xlsx) and a step-by-step SETUP guide'],
  who='Independent pet shops that want a reminder system of their own without a subscription fee.',
  files=[('tools/n8n/d20261203/out/workflows/foodrunout-reminder.json', 'foodrunout-reminder.json')],
  concept='Run-out prediction from bag size and feeding rate, used to prompt repeat purchases.',
  qa=['Workflow generated by tools/n8n/d20261203/build.py and run through the local simulator (sim.js) with mocked Google Sheets and email: 17 of 17 scenarios pass (3 days left, exactly 5 days, 6 days too early, today, tomorrow, already out, lapsed, already reminded, cooldown, inactive rows, bad numbers or dates, missing contact, WhatsApp channel, several customers, empty sheet).', 'A design flaw found while testing (phone-only customers reaching the email node) was fixed with a channel switch.'],
  notqa=['SIMULATOR ONLY: never run inside a real n8n instance, and no real Google Sheets, SMTP or WhatsApp call was made. A node may ask you to re-select a field on import', 'The reminder date logic uses UTC dates', 'Consent and messaging rules differ by country: the owner must only contact customers who agreed', 'WhatsApp Cloud API setup (phone number id, template rules for business-initiated messages) is not tested']),
 dict(slug='tank-route-pricer-service-visit-quote-sheet', id='d20261203-C05', name='Tank Route Pricer: Aquarium Service Visit Quote and Route-Hour Sheet', usd=22, pkr=6160, acc='#1971c2',
  cover=('Tank Route Pricer', 'Aquarium service visit quote sheet', 'Quote a visit in a minute|Revenue per route hour|Monthly recurring revenue', 'Excel / Google Sheets, no macros'),
  desc='Prices recurring aquarium maintenance visits from tank size, service time, drive time, mileage and consumables, then checks every client on your route against a revenue-per-route-hour floor that you set. For shops and solo techs adding tank maintenance routes.',
  feats=['Rates tab: 6 tank size bands (minutes, consumables), labour rate, mileage rate, target margin, revenue-per-hour floor, extras list: all editable, starting numbers are examples to adjust to your market', 'Quote tab: size, visits per month, miles, drive minutes and up to 3 extras give the per-visit and monthly price', 'Route tab: your clients, the price you charge, revenue per route hour, flag below floor and the price needed to reach the floor', 'Route Summary: monthly recurring revenue, route hours, blended revenue per route hour, clients below floor', '8 sample clients, Start Here guide, no macros'],
  who='Aquarium shop owners and solo technicians who sell tank maintenance visits.',
  files=[('tools/sheets/d20261203/out/TankRoutePricer.xlsx', 'TankRoutePricer.xlsx')],
  concept='Recurring service-visit pricing with a route-hour profitability check.',
  qa=['Built with openpyxl (tools/sheets/d20261203/lanec1.py). Recalculated with LibreOffice headless: 618 formulas, zero errors, 13 value checks (quote minutes, hours, cost, price and monthly price, route-row revenue per hour, monthly recurring revenue and below-floor count computed independently in Python and matched).'],
  notqa=['Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)', 'The default rates and the $60 floor are placeholders, not market benchmarks: public examples of visit prices vary widely and were not verified for any region', 'Capacity: 60 route rows', 'Not tested with real client data']),
]
RES = {'C01': 'Livestock-specific store systems are few; general POS and seafood ERP found | https://www.capterra.com/p/10005241/Fishpond/ | 2026-12-03 | qual | medium. Online sellers use DOA windows (photo within 2 hours, store credit, 7-day or 6-week windows) | https://www.thatpetplace.com/conditional-livestock-guarantee-policy | 2026-12-03 | qual | medium.',
  'C02': 'Quarantine logs: stores describe a 2-week quarantine with a daily log | https://www.liveaquaria.com/blogs/fish-health-nutrition/quarantine-tanks-manage-fish-coral-health | 2026-12-03 | qual | medium.',
  'C03': 'Online sellers publish DOA / live-arrival policies with short photo windows | https://aquariumfish.com/pages/live-arrival-policy , https://shrimpupaquatics.com/pages/live-arrival-guarantee-policy | 2026-12-03 | qual | medium.',
  'C04': 'Chewy autoship is about 80% of sales; Pet Supplies Plus launched no-commitment autoship | https://prnewswire.com/news-releases/tails-wagging-over-launch-of-pet-supplies-plus-autoship-subscription-program-301316332.html , https://retailwire.com/?p=308397 | 2026-12-03 | quant | medium.',
  'C05': 'Aquarium service visit prices cluster at $50 to $150 in US sources | https://www.zenbusiness.com/start-a-business/animals/aquarium-maintenance/ | 2026-12-03 | qual | medium (vendor marketing; examples only).'}
status = []
for p in P:
    d = os.path.join(R, p['slug']); os.makedirs(d, exist_ok=True)
    for src, dst in p['files']:
        if dst: shutil.copy(src, os.path.join(d, dst))
    t, s, b, f = p['cover']
    subprocess.run(['python3', 'tools/covers/cover.py', os.path.join(d, 'cover.png'), t, s, b, p['acc'], f], check=True)
    open(os.path.join(d, 'README.md'), 'w').write('# %s\n\n%s\n\n**What you get**\n%s\n\n**Who it is for:** %s\n\n**Notes:** the sample data is made up, not real results or market benchmarks. This is a record-keeping and planning tool; it is not legal, tax or veterinary advice.\n\nPrice: Rs %s PKR (about $%d USD)\n' % (p['name'], p['desc'], '\n'.join('- ' + x for x in p['feats']), p['who'], format(p['pkr'], ','), p['usd']))
    k = p['id'].split('-')[1]
    open(os.path.join(d, 'brief.md'), 'w').write('# Brief: %s\nNiche: aquarium and pet shops (lane C, S2 build 1, 2026-12-03)\nConcept: %s\nResearch (from lane-C/research-aquarium-pet-shops.md): %s\nConfidence: medium. Most sources are vendor marketing; no evidence yet of buyer demand for this specific product. Price: $%d / Rs %s.\n' % (p['name'], p['concept'], RES[k], p['usd'], format(p['pkr'], ',')))
    open(os.path.join(d, 'qa-report.md'), 'w').write('# QA: %s\n\n**Tested**\n%s\n\n**NOT tested**\n%s\n\nState: pass\n' % (p['name'], '\n'.join('- ' + x for x in p['qa']), '\n'.join('- ' + x for x in p['notqa'])))
    status.append(dict(id=p['id'], name=p['name'], slug=p['slug'], state='delivered', type={'C01': 'excel-google-sheets-template', 'C02': 'single-file-html-app-or-builder', 'C03': 'single-file-html-app-or-builder', 'C04': 'n8n-workflows', 'C05': 'excel-google-sheets-template'}[k], software=k in ('C02', 'C03', 'C04'), note=p['qa'][0][:160]))
# n8n sample sheet + setup guide
d = os.path.join(R, 'foodrunout-pet-food-reorder-reminder'); os.makedirs(d + '/sample', exist_ok=True)
hdr = ['customer_id', 'customer', 'email', 'phone', 'pet', 'product', 'bag_kg', 'kg_per_day', 'last_purchase', 'last_reminded', 'status']
rows = [['C001', 'Dana Smith', 'dana@example.com', '+15551230001', 'Biscuit', 'Adult dog food 15 kg', 15, 0.25, '2026-11-10', '', 'active'], ['C002', 'Lee Wong', 'lee@example.com', '+15551230002', 'Mochi', 'Cat kibble 7 kg', 7, 0.1, '2026-10-12', '', 'active'],
        ['C003', 'Sam Ortiz', 'sam@example.com', '', 'Rex', 'Large breed puppy food 12 kg', 12, 0.4, '2026-11-20', '2026-11-25', 'active'], ['C004', 'Ana Silva', '', '+15551230004', 'Tweety', 'Seed mix 2 kg', 2, 0.04, '2026-11-01', '', 'paused']]
with open(d + '/sample/customers-sample.csv', 'w', newline='') as fh: w = csv.writer(fh); w.writerow(hdr); w.writerows(rows)
wb = Workbook(); ws = wb.active; ws.title = 'Customers'; ws.append(hdr)
for r in rows: ws.append(r)
for c in ws[1]: c.font = c.font.copy(bold=True)
for col in 'ABCDEFGHIJK': ws.column_dimensions[col].width = 18
wb.save(d + '/sample/customers-sample.xlsx')
open(d + '/SETUP.md', 'w').write('''# FoodRunOut setup (about 20 minutes)

1. In n8n choose Workflows > Import from file and pick `foodrunout-reminder.json`.
2. Create a Google Sheet with a tab named **Customers**. Import `sample/customers-sample.xlsx` (or paste the header row from the csv). Format the date columns as plain text (YYYY-MM-DD).
3. Open the **Config** node and set: sheetId (from the sheet URL), businessName, shopPhone, shopUrl, emailFrom, remindDaysBefore (default 5), lapseDays (default 21: stop reminding this long after run-out), cooldownDays (default 10).
4. Attach credentials on nodes that show a warning icon: Google Sheets OAuth2 and your SMTP account.
5. Click **Execute workflow** once and check the reminder that is produced (use your own email in a test row). Then activate the workflow.

## Sheet columns
customer_id (unique), customer, email, phone, pet, product, bag_kg (size of the bag in kg), kg_per_day (how much the pet eats a day), last_purchase (YYYY-MM-DD), last_reminded (leave empty; the workflow fills it), status (active / paused).

Run-out date = last_purchase + floor(bag_kg / kg_per_day) days. Update last_purchase when the customer buys again; the next reminder is then scheduled automatically.

## WhatsApp (optional)
Email is the default. To use WhatsApp, set `channel` to `whatsapp` in Config, set up the WhatsApp Business Cloud API, add its token to the WhatsApp node and replace YOUR_PHONE_NUMBER_ID. Do not switch the channel before the node is configured: the run stops with an error and nothing is marked as reminded. Business-initiated WhatsApp messages usually need an approved template: check Meta's current rules.

## Please note
Only contact customers who agreed to receive reminders. Consent and messaging rules differ by country. This workflow was tested in a simulator only, never in a live n8n.
''')
os.makedirs('daily/2026-12-03/lane-C', exist_ok=True)
json.dump(status, open('daily/2026-12-03/lane-C/status-build1.json', 'w'), indent=1)
print('packed', len(status))
