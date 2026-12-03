import os, shutil, subprocess, json, csv, datetime
from openpyxl import Workbook
R = 'daily/2026-12-04/lane-C/products'
SRC = 'a.k.a'
P = [
 dict(slug='thriftbasis-cost-basis-fees-sell-through-tracker', id='d20261204-C01', name='ThriftBasis: Per-Item Cost Basis, Platform Fees and Sell-Through Tracker', usd=24, pkr=6720, acc='#7048e8',
  cover=('ThriftBasis', 'Real profit per thrifted item', 'Fees of the platform that sold it|90-day sell-through|Aged listing flags', 'Excel / Google Sheets, no macros'),
  desc='Tracks one-off thrift and resale finds item by item and works out profit and margin using the fee profile of the platform that actually sold each item. It also shows days to sell, the 90-day sell-through rate by category and which listings have gone stale.',
  feats=['Fees tab: editable selling %, fixed fee and payment fees per platform (example values: check current fees)', 'Items tab: cost, store, category, listed and sold dates, platform, list and sale price, shipping paid, with automatic fees, profit, margin %, days to sell and AGED flag', 'Dashboard: profit, average margin, days to sell, cost tied up in unsold stock, sell-through % by category and results by platform', 'Settings: as-of date, aged-after days (default 60), sell-through window (default 90)', '25 sample items, Start Here guide, drop-down lists, conditional formatting, no macros'],
  who='Part-time and full-time resellers on eBay, Poshmark, Mercari, Depop and similar platforms.',
  files=[('tools/sheets/d20261204c/out/ThriftBasis.xlsx', 'ThriftBasis.xlsx')],
  concept='Per-item margin using the real platform fee profile, plus 90-day sell-through and stale-listing flags.',
  qa=['Built with openpyxl (tools/sheets/d20261204c/lanec1.py). Recalculated with LibreOffice headless: 1,760 formulas, zero errors, 34 value checks (fees, profit, days to sell, totals, margin, aged count, cost tied up, sell-through cohort and sold-within-window per category computed independently in Python and matched).'],
  notqa=['Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)', 'Fee values are examples, not checked against any platform fee page: the owner must check current fees (tiers and exceptions are not modelled)', 'Capacity: 200 items before formulas must be copied down', 'No real seller data']),
 dict(slug='sourcerun-thrift-sourcing-trip-logger', id='d20261204-C02', name='SourceRun: Thrift Sourcing Trip and Mileage Logger', usd=19, pkr=5320, acc='#7048e8',
  cover=('SourceRun', 'Thrift sourcing trip and mileage logger', 'Cost and miles per sellable item|Which stores earn their drive|Monthly totals + CSV', 'One HTML file, works offline'),
  desc='Log each sourcing trip with its stops (spend, items bought, items sellable, revenue once sold) and the miles driven. SourceRun shows cost and miles per sellable item and which stores actually earn their drive.',
  feats=['Trip form with several stops; trip miles are shared equally across its stops', 'Per-store score: visits, spend, cost per sellable item, revenue per sellable item, driving cost, net and a verdict', 'Monthly totals table', 'Mileage rate is yours to enter (blank = not counted); edit a trip later to fill in revenue', 'CSV export (one row per stop), JSON backup and restore, demo trips button', 'Data stays in your browser'],
  who='Resellers who do weekly sourcing trips across several thrift stores, estate sales and outlets.',
  files=[('daily/2026-12-04/lane-C/products/sourcerun-thrift-sourcing-trip-logger/SourceRun.html', None)],
  concept='Store-level return on sourcing trips including mileage, in a single offline HTML file.',
  qa=['Playwright (Chromium) suite tools/tests/d20261204_sourcerun.test.js: 24 checks pass (multi-stop trips, per-store cost and revenue per sellable item, miles share and driving cost, monthly totals, verdicts incl. break-even and waiting for revenue, edit without duplicating, blank mileage rate, validation, persistence, HTML escaping, CSV rows, delete, JSON backup/restore, bad file rejected, demo data, no console errors, no page overflow at 390 px).'],
  notqa=['Chromium only: not tested in Safari or Firefox or on a phone', 'Mileage rates are not supplied: the user enters the rate that applies to them', 'Not tested with real sourcing data', 'Browser storage can be cleared: use Backup JSON']),
 dict(slug='offermath-resale-break-even-offer-calculator', id='d20261204-C03', name='OfferMath: Resale Break-Even and Lowest-Offer Calculator', usd=15, pkr=4200, acc='#7048e8',
  cover=('OfferMath', 'Resale break-even and offer calculator', 'Break-even price per platform|Lowest offer to accept|Accept / counter / decline', 'One HTML file, works offline'),
  desc='Enter item cost, shipping, packaging, your profit goal and the offer you received. OfferMath shows, side by side for every platform in your fee table, the break-even price, the lowest price to accept, the list price for your goal, the profit at the offer and an accept / counter / decline verdict.',
  feats=['Editable fee table: selling %, fixed fee, payment % and fixed payment fee (example values: check current fees)', 'Profit goal in dollars or as a margin %', 'Per-platform results with the best platform for the offer highlighted', 'Handles fixed fees, buyer-pays shipping and impossible goals ("not reachable")', 'Fees and inputs are saved in your browser'],
  who='Resellers answering offers and deciding list prices on eBay, Poshmark, Mercari, Depop and similar platforms.',
  files=[('daily/2026-12-04/lane-C/products/offermath-resale-break-even-offer-calculator/OfferMath.html', None)],
  concept='Offer-decision calculator with side-by-side platform fee profiles.',
  qa=['Playwright (Chromium) suite tools/tests/d20261204_offermath.test.js: 26 checks pass (break-even, floor and target prices with percent and fixed fees, 1-cent boundaries for accept/counter/decline, margin mode, unreachable margin, 100% fees, buyer-paid shipping, editing the fee table, add/remove platform, best platform, persistence, HTML escaping, no console errors, no page overflow at 390 px). Expected values were computed by hand.'],
  notqa=['Chromium only: not tested in Safari, Firefox or on a phone', 'Fee defaults are illustrative and not verified against any platform: tiers, category rates and promotions are not modelled', 'Not tested by real resellers']),
 dict(slug='stalestock-aging-listing-markdown-n8n-flow', id='d20261204-C04', name='StaleStock Alert: Aging Listing Markdown n8n Flow', usd=25, pkr=7000, acc='#7048e8',
  cover=('StaleStock Alert', 'Aging listing markdown flow (n8n)', 'Flags listings older than N days|Tiered markdown, never below your floor|Weekly email digest', 'n8n workflow + sample sheet'),
  desc='A weekly n8n workflow that reads your Listings sheet, finds listings that have been up too long, suggests a markdown by age tier (never below cost plus your minimum profit), drafts a price-drop message and emails you one digest.',
  feats=['Schedule trigger every Monday 08:00 -> Google Sheets read -> age and tier calculation -> sheet update (last_flagged, suggested_price) -> one email digest', 'Editable tiers (default 30 days 10%, 60 days 20%, 90 days 30%), minimum profit and cooldown days', 'Handles missing cost, items with no room to mark down and rows with bad dates', 'Telegram digest node included but disabled until you add your bot', 'Sample listings sheet (csv and xlsx) and a SETUP guide. The workflow never changes prices on a platform'],
  who='Resellers with 100 or more active listings who forget to review old stock.',
  files=[('tools/n8n/d20261204c/out/workflows/stalestock-weekly-digest.json', 'stalestock-weekly-digest.json')],
  concept='Weekly aging-listing review with tiered, floor-protected markdown suggestions.',
  qa=['Workflow generated by tools/n8n/d20261204c/build.py and run through the local simulator (sim.js) with mocked Google Sheets and email: 15 of 15 scenarios pass (tiers at 29, 30, 65 and 100 days, cost floor, no-room case, missing cost, cooldown, sold/draft rows, bad data, one digest for several items, custom tiers, empty sheet).'],
  notqa=['SIMULATOR ONLY: never run inside a real n8n instance, and no real Google Sheets, SMTP or Telegram call was made. A node may ask you to re-select a field on import', 'Date maths uses UTC dates', 'Suggested prices are drafts: nothing is changed on any selling platform']),
 dict(slug='reseller-year-end-payout-reconciler', id='d20261204-C05', name='Reseller Year-End Records Pack: Platform Payout Reconciler', usd=22, pkr=6160, acc='#2b8a3e',
  cover=('Reseller Year-End Records', 'Platform payout reconciler', 'Platform vs your own sales|Tax-form gross check|Printable year summary', 'Excel / Google Sheets, no macros'),
  desc='Reconcile what each selling platform reports (monthly gross, fees, shipping, payouts and the gross on any tax form you were sent) against your own item sales, then print a year summary for your accountant. It spots differences. It is a records tool and not tax advice.',
  feats=['Monthly tab for platform-reported totals and Sales tab for your own item sales', 'Reconcile tab: differences by platform with CHECK flags above your threshold (default 1%), tax-form gross vs platform gross, expected payouts vs payouts received', 'Mileage log and Year Summary tab (gross, fees, shipping, cost of goods, miles) that prints on one page', 'Prominent "not tax advice" notice, sample data for 3 platforms, Start Here guide, no macros'],
  who='Resellers preparing records for an accountant at year end.',
  files=[('tools/sheets/d20261204c/out/ResellerPayoutReconciler.xlsx', 'ResellerPayoutReconciler.xlsx')],
  concept='Admin reconciliation of platform reports and tax-form gross against the seller\'s own records.',
  qa=['Built with openpyxl (tools/sheets/d20261204c/lanec1.py). Recalculated with LibreOffice headless: 1,749 formulas, zero errors, 23 value checks (year totals, platform vs recorded sales, flagged variances and payout gap computed independently in Python and matched; the sample deliberately contains one platform variance, one tax-form variance and one payout gap).'],
  notqa=['Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)', 'NOT TAX ADVICE and no tax rules are modelled: thresholds, forms and treatment differ by country and year, and nothing was checked with an accountant', 'Mileage rate is left blank on purpose: the user must look up the rate that applies', 'Capacity: 500 sales, 300 monthly rows']),
]
RES = {'C01': 'Thrift stock is one-off and spreadsheets fail from irregular updating; flat fee guesses misstate margin | https://resident.com/technology-and-digital-resources/2026/10/16/12-inventory-management-software-tools-for-resellers-in-2026-sorted-by-type , https://closo.co/blogs/blog/free-reseller-spreadsheet | 2026-12-04 | qual (vendor blogs) | low-medium. Sell-through measured over 90 days | https://closo.co/blogs/inventory-logistics-management/sell-through | 2026-12-04 | quant (vendor, unverified) | low.',
  'C02': 'Sourcing trips of 150 to 200 miles a month cited as an example | https://closo.co/blogs/inventory-liquidation/thrifting-for-resale | 2026-12-04 | quant (vendor, unverified) | low.',
  'C03': 'Seller trackers for Poshmark/eBay/Mercari/Depop sell for roughly $5 to $33 | https://www.etsy.com/listing/1871855596 | 2026-12-04 | quant | low-medium.',
  'C04': 'Crosslisting tools cost $8.99 to $249 a month (competitor-run pages); stale-stock review is not covered by them in this plan | https://blog.vendoo.co/list-perfectly-pricing-how-much-does-this-crosslisting-app-cost , https://nifty.ai/post/list-perfectly-pricing | 2026-12-04 | quant | low-medium.',
  'C05': '1099-K federal threshold reverted to over $20,000 and over 200 transactions for 2025-2026; platforms may still issue below it; income is taxable regardless | https://www.cpapracticeadvisor.com/2026/02/18/2026-tax-filing-and-form-1099-k-know-the-new-rules-this-tax-season/178331/ , https://www.kiplinger.com/taxes/irs-1099-k-threshold | 2026-12-04 | quant | medium.'}
status = []
for p in P:
    d = os.path.join(R, p['slug']); os.makedirs(d, exist_ok=True)
    for src, dst in p['files']:
        if dst: shutil.copy(src, os.path.join(d, dst))
    t, s, b, f = p['cover']
    subprocess.run(['python3', 'tools/covers/cover.py', os.path.join(d, 'cover.png'), t, s, b, p['acc'], f], check=True)
    open(os.path.join(d, 'README.md'), 'w').write('# %s\n\n%s\n\n**What you get**\n%s\n\n**Who it is for:** %s\n\n**Notes:** the sample data is made up, not real results or market benchmarks. This is a record-keeping and planning tool; it is not legal, tax or financial advice.\n\nPrice: Rs %s PKR (about $%d USD)\n' % (p['name'], p['desc'], '\n'.join('- ' + x for x in p['feats']), p['who'], format(p['pkr'], ','), p['usd']))
    k = p['id'].split('-')[1]
    open(os.path.join(d, 'brief.md'), 'w').write('# Brief: %s\nNiche: thrift and resale sellers (lane C, S2 build 1, 2026-12-04)\nConcept: %s\nResearch (from lane-C/research-thrift-resale-sellers.md): %s\nConfidence: medium. Most sources are vendor marketing; no evidence yet of buyer demand for this specific product. Price: $%d / Rs %s.\n' % (p['name'], p['concept'], RES[k], p['usd'], format(p['pkr'], ',')))
    open(os.path.join(d, 'qa-report.md'), 'w').write('# QA: %s\n\n**Tested**\n%s\n\n**NOT tested**\n%s\n\nState: pass\n' % (p['name'], '\n'.join('- ' + x for x in p['qa']), '\n'.join('- ' + x for x in p['notqa'])))
    status.append(dict(id=p['id'], name=p['name'], slug=p['slug'], state='delivered', type={'C01': 'excel-google-sheets-template', 'C02': 'single-file-html-app-or-builder', 'C03': 'single-file-html-app-or-builder', 'C04': 'n8n-workflows', 'C05': 'excel-google-sheets-template'}[k], software=k in ('C02', 'C03', 'C04'), note=p['qa'][0][:160]))
# n8n sample sheet + setup guide
d = os.path.join(R, 'stalestock-aging-listing-markdown-n8n-flow'); os.makedirs(d + '/sample', exist_ok=True)
hdr = ['item_id', 'item', 'platform', 'list_price', 'list_date', 'cost', 'status', 'last_flagged', 'suggested_price']
rows = [['L001', 'Wool blazer', 'eBay', 42, '2026-09-01', 9, 'listed', '', ''], ['L002', 'Leather boots', 'Poshmark', 85, '2026-10-05', 30, 'listed', '', ''], ['L003', 'Silk blouse', 'Mercari', 34, '2026-11-20', 4, 'listed', '', ''],
        ['L004', 'Cast iron pan', 'eBay', 35, '2026-08-15', 34, 'listed', '', ''], ['L005', 'Denim jacket', 'Poshmark', 45, '2026-07-10', 7, 'sold', '', ''], ['L006', 'Trench coat', 'Depop', 90, '2026-09-20', '', 'listed', '', '']]
with open(d + '/sample/listings-sample.csv', 'w', newline='') as fh: w = csv.writer(fh); w.writerow(hdr); w.writerows(rows)
wb = Workbook(); ws = wb.active; ws.title = 'Listings'; ws.append(hdr)
for r in rows: ws.append(r)
for col in 'ABCDEFGHI': ws.column_dimensions[col].width = 16
wb.save(d + '/sample/listings-sample.xlsx')
open(d + '/SETUP.md', 'w').write("""# StaleStock Alert setup (about 20 minutes)

1. In n8n choose Workflows > Import from file and pick `stalestock-weekly-digest.json`.
2. Create a Google Sheet with a tab named **Listings**. Import `sample/listings-sample.xlsx` (or paste the header row from the csv). Format the date columns as plain text (YYYY-MM-DD).
3. Open the **Config** node and set: sheetId (from the sheet URL), businessName, ownerEmail (where the digest goes), emailFrom, markdownTiers, minProfit, cooldownDays and currency.
4. Attach credentials on nodes that show a warning icon: Google Sheets OAuth2 and your SMTP account.
5. Click **Execute workflow** once and read the email. Then activate the workflow (it runs every Monday at 08:00).

## Sheet columns
item_id (unique), item, platform, list_price, list_date (YYYY-MM-DD), cost (what you paid; leave blank if unknown), status (only rows marked `listed` are checked), last_flagged and suggested_price (filled in by the workflow).

## How the suggestion is worked out
Age = days since list_date. The highest tier you have reached sets the markdown: with the default `30:10,60:20,90:30`, 30 days or more = 10%, 60 days or more = 20%, 90 days or more = 30%. The suggested price is never below cost + minProfit. If even the current price is at or below that floor, the digest says there is no room and suggests a bundle, relist or donation. An item is not flagged again for cooldownDays after it was last flagged.

## Please note
The workflow only suggests: it never changes a price on any selling platform. The Telegram node is disabled; to use it, add your bot token and chat id and enable it. Tested in a simulator only, never in a live n8n.
""")
os.makedirs('daily/2026-12-04/lane-C', exist_ok=True)
json.dump(status, open('daily/2026-12-04/lane-C/status-build1.json', 'w'), indent=1)
print('packed', len(status))
