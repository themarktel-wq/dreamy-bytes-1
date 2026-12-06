import os, shutil, subprocess, json, csv
from openpyxl import Workbook
R = 'daily/2026-12-07/lane-C/products'
P = [
 dict(k='C01', slug='haulquote-junk-removal-load-quote-builder', name='HaulQuote: Junk Removal Load Quote Builder', usd=29, pkr=8120, acc='#2b8a3e', type='single-file-html-app-or-builder', sw=True,
  cover=('HaulQuote', 'Junk removal load quote builder', 'Truck fraction to price|Labor + fuel + dump = true cost|Price = cost / (1 - margin)', 'One HTML file, works offline'),
  desc='Quotes a junk removal job from the truck fraction (or cubic yards), crew hours, miles, dump fee and surcharges, then applies Price = Cost / (1 - target margin) so the margin you want is the margin you get. It prints a clean customer quote that shows only the price.',
  feats=['Settings: truck capacity, minimum load, crew size, loaded labor rate, fuel and truck cost per mile, dump fee per ton or per full load, tons per cubic yard, target margin', 'Job form: truck fraction or cubic yards, hours, miles and a ticked list of editable surcharges (stairs, heavy items, long carry)', 'Cost breakdown, quote, profit, margin and price per cubic yard on screen', 'Warns when a load is below your minimum load or bigger than one truck', 'Print page for the customer (no costs or margin shown), JSON export and import, saved in your browser'],
  who='Owner-operators and small junk removal crews.',
  files=[('daily/2026-12-07/lane-C/products/haulquote-junk-removal-load-quote-builder/HaulQuote.html', None)],
  concept='Cost-based junk removal quoting with a margin check and a printable customer quote.', res='Junk removal is priced by truck fraction with a minimum load of about 60 cu ft; labor, fuel and dump fees per job are needed for true margin; price = cost / (1 - margin) | https://www.housecallpro.com/resources/junk-removal-pricing/ , https://getjobber.com/academy/junk-removal/how-to-price-a-junk-removal-job/ , https://www.method.me/pricing-guides/how-much-to-charge-for-junk-removal/ | 2026-12-07 | quant | low-medium. Routes of 3 to 8 pickups per truck | https://myquoteiq.com/best-software-for-junk-removal-businesses/ | 2026-12-07 | quant (vendor) | low.',
  qa=['Playwright (Chromium) suite tools/tests/d20261207_haulquote.test.js: 30 checks pass (labor, fuel and dump cost by hand, price = cost / (1 - margin), surcharges and their effect on margin, per-ton and per-load dump fees, truck fractions, minimum-load pricing, cubic-yard mode, oversize and empty-load warnings, margin limits, editing and removing surcharges, currency, persistence, HTML escaping, customer print page without costs, print CSS, JSON export/import, bad file, reset, no console errors, no overflow at 390 px).', 'A test arithmetic slip of mine was corrected and a redundant expression in the dump-fee code was simplified.'],
  notqa=['Chromium only: not tested in Safari, Firefox or on a phone', 'All defaults (labor rate, fuel, dump fee, tons per cubic yard, 40% margin) are examples: dump fees and weight per cubic yard vary a lot with the material', 'Multiple trips, recycling credits, permits and taxes are not modelled', 'No real printing on paper', 'Not tested on real jobs']),
 dict(k='C02', slug='dumpster-rental-ledger-overdue-tonnage-profit', name='Dumpster Rental Ledger: Overdue Days, Tonnage Overage and Profit per Haul', usd=24, pkr=6720, acc='#2b8a3e', type='excel-google-sheets-template', sw=False,
  cover=('Dumpster Rental Ledger', 'Overdue days, tonnage overage and profit per haul', 'Overdue-day fees automatic|Overage from weight tickets|Chase list: awaiting tickets', 'Excel / Google Sheets, no macros'),
  desc='Tracks every roll-off rental from delivery to the landfill weight ticket: days on site, overdue-day fees, overage tons, the total to bill and profit per haul after dump cost, haul cost and driver time. A dashboard lists rentals still waiting for a weight ticket and rentals out past their included days.',
  feats=['Settings: size table with included days, overdue fee per day, included tons, overage price per ton (examples to replace) and driver cost per hour', 'Rentals, Tickets, Billing and Profit sheets with automatic status: out, out overdue, awaiting weight ticket, ready to invoice, invoiced', 'Dashboard with two action lists: picked up but no ticket, and still out past the included days', 'Profit per haul with a provisional note while a ticket is missing', '20 sample rentals, Start Here guide, drop-down lists, no macros'],
  who='Small dumpster rental operators with delayed billing.',
  files=[('tools/sheets/d20261207c/out/DumpsterRentalLedger.xlsx', 'DumpsterRentalLedger.xlsx')],
  concept='Roll-off rental billing ledger: overdue days, tonnage overage from weight tickets, awaiting-ticket list and profit per haul.', res='Dumpster overage fees range about $50 to $250 per ton by source; an overdue example is $15 per day after 10 days; billing can take up to 120 days when the weight ticket is late | https://dumpsters.com/resources/dumpster-fees , https://trashdaddydumpsters.com/dumpster-tips/dumpster-rental-weight-limits-overage-fees | 2026-12-07 | quant | medium-low.',
  qa=['Built with openpyxl (tools/sheets/d20261207c/lanec1.py). Recalculated with LibreOffice headless: 5,971 formulas, zero errors, 126 value checks (days on site, overdue days, overage tons, total to bill, status and profit for all 20 sample rentals, plus dashboard totals, computed independently in Python and matched). Dashboard lists read from the recalculated file.'],
  notqa=['Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)', 'The size table (included days and tons, fees) is made up: use your contract terms. Public price pages show wide ranges', 'Capacity: 200 rentals and 300 tickets; multiple tickets per rental are summed', 'No real operator data']),
 dict(k='C03', slug='scrap-differential-tracker-index-vs-buyer-offer', name='Scrap Differential Tracker: Index Price vs Buyer Offer and Payout per Load', usd=19, pkr=5320, acc='#868e96', type='excel-google-sheets-template', sw=False,
  cover=('Scrap Differential Tracker', 'Index price vs buyer offer, payout per load', 'Differential per buyer|Yield-adjusted payout|Profit by material', 'Excel / Google Sheets, no macros'),
  desc='Records the index price you follow, what each buyer actually offers and the differential between them, then logs loads with the yield from a test batch to show net weight, payout and profit after fuel, labor and what you paid for the material. The summary shows which buyers pay closest to the index and which materials make money.',
  feats=['Prices sheet: date, material, index price (typed by you), buyer, offer, differential $/lb and differential %', 'Loads sheet: gross weight, yield %, price paid, fuel, labor, cost of material, with net weight, payout, profit, profit per gross lb and the price paid compared with that day\'s index', 'Summary by buyer (average differential, loads, payout, profit) and by material (net lb, payout, profit per lb)', 'No live price feed: you type the prices from the source you trust (stated clearly in the Start Here sheet)', 'Sample data: 3 buyers, 4 materials, 56 offers, 14 loads; drop-down lists, no macros'],
  who='Small scrap collectors, mobile metal collectors and small yards.',
  files=[('tools/sheets/d20261207c/out/ScrapDifferentialTracker.xlsx', 'ScrapDifferentialTracker.xlsx')],
  concept='Differential tracking per buyer against a reference index, with yield-adjusted payout and profit per load.', res='Scrap index price differs from the price actually paid, so track differentials; Excel/Access are common at small yards; tracker templates sell for $5 and $16.95 | https://scrapmetalforum.gumroad.com/l/scrap-spreadsheet , https://isri.org/scrap-articles/exploring-scrap-software | 2026-12-07 | quant | medium-low.',
  qa=['Built with openpyxl (tools/sheets/d20261207c/lanec1.py). Recalculated with LibreOffice headless: 2,158 formulas, zero errors, 81 value checks (differentials, net weight, payout, profit and profit per lb for all 14 loads, summary totals and a buyer average computed independently in Python and matched).'],
  notqa=['Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)', 'All prices are made up and per lb: no live feed, no real market data; convert ton or kg quotes yourself', 'Taxes, scale tolerances, moisture deductions and grading rules are not modelled', 'Capacity: 400 price rows and 200 loads', 'No real yard data']),
 dict(k='C04', slug='weight-ticket-chase-landfill-ticket-n8n-flow', name='Weight Ticket Chase: Landfill Ticket and Overage Invoice n8n Flow', usd=29, pkr=8120, acc='#2b8a3e', type='n8n-workflows', sw=True,
  cover=('Weight Ticket Chase', 'Landfill ticket and overage invoice flow (n8n)', 'Daily list of missing tickets|Overage worked out automatically|Invoice DRAFT, never auto-sent', '2 n8n workflows + sample sheet'),
  desc='Two n8n workflows for dumpster operators with delayed billing. Workflow 1 emails the office a daily list of rentals picked up but still without a landfill weight ticket. Workflow 2 receives the ticket (rental id and tons), works out overdue days and overage from the rental terms in your sheet, updates the row and emails a DRAFT invoice to the office.',
  feats=['Workflow 1: schedule daily 08:00 -> Rentals sheet -> rentals awaiting a ticket for N days (default 2) -> one email list (oldest first) -> last_reminded written back (cooldown)', 'Workflow 2: webhook (rental_id, tons, ticket_no) -> contract terms from the sheet -> overdue days x fee + overage tons x rate -> sheet update -> DRAFT invoice email to the office only', 'Problem alerts instead of silent failures: unknown rental, missing or invalid tons, missing dates', 'Sample Rentals sheet (xlsx and csv), sample ticket payload and a SETUP guide'],
  who='Small dumpster rental operators.',
  files=[('tools/n8n/d20261207c/out/workflows/weight-ticket-chase-01-ticket-reminder.json', 'weight-ticket-chase-01-ticket-reminder.json'), ('tools/n8n/d20261207c/out/workflows/weight-ticket-chase-02-ticket-invoice.json', 'weight-ticket-chase-02-ticket-invoice.json')],
  concept='Chasing missing landfill weight tickets and drafting the overage invoice when the ticket arrives.', res='Dumpster overage fees range about $50 to $250 per ton by source; an overdue example is $15 per day after 10 days; billing can take up to 120 days when the weight ticket is late | https://dumpsters.com/resources/dumpster-fees , https://trashdaddydumpsters.com/dumpster-tips/dumpster-rental-weight-limits-overage-fees | 2026-12-07 | quant | medium-low.',
  qa=['Two workflows generated by tools/n8n/d20261207c/build.py and run through the local simulator (sim.js) with mocked Google Sheets and email: 25 of 25 scenarios pass (reminder thresholds and cooldown, status matching, digest order, custom settings, overage and overdue arithmetic checked by hand, included-days and included-tons boundaries, blank contract columns, every error path, the customer is never emailed).', 'The simulator caught the problem-alert email printing "tons=undefined"; fixed.'],
  notqa=['SIMULATOR ONLY: never run inside a real n8n instance, and no real Google Sheets or SMTP call was made. A node may ask you to re-select a field on import', 'Date maths uses UTC dates', 'Weight tickets are not read automatically: something must POST them to the webhook (driver app, form, sheet automation)', 'Invoices are drafts only: nothing is sent to customers and no accounting tool is connected']),
 dict(k='C05', slug='route-day-profit-sheet-pickups-and-truck-hours', name='Route Day Profit Sheet: Pickups, Drive Time and Revenue per Truck Hour', usd=22, pkr=6160, acc='#e67700', type='excel-google-sheets-template', sw=False,
  cover=('Route Day Profit Sheet', 'Pickups, drive time, revenue per truck hour', '3 to 8 stops per day|Revenue per truck hour vs target|Weekly summary', 'Excel / Google Sheets, no macros'),
  desc='Plan or review a truck day of three to eight pickups: job value, minutes on site, drive minutes and dump runs with their fees. The sheet adds up truck hours, revenue per truck hour, cost and profit for each day, flags days below your target and rolls days into a weekly summary.',
  feats=['Stops sheet: date, stop number, customer, job value, on-site minutes, drive minutes, dump-run minutes and dump fee', 'Days sheet: stops, revenue, hours split (on site, drive, dump), revenue per truck hour, cost, profit, margin and an on-target / BELOW TARGET flag', 'Weekly summary for 12 weeks (Monday start) with days below target', 'Settings: truck cost per hour and target revenue per truck hour (examples to replace)', '5 sample days (3 to 8 stops), Start Here guide, no macros'],
  who='Junk removal and small hauling operators who want to know what a truck hour is worth.',
  files=[('tools/sheets/d20261207c/out/RouteDayProfitSheet.xlsx', 'RouteDayProfitSheet.xlsx')],
  concept='Revenue per truck hour and profit per route day from stop-level times and dump runs.', res='Junk removal is priced by truck fraction with a minimum load of about 60 cu ft; labor, fuel and dump fees per job are needed for true margin; price = cost / (1 - margin) | https://www.housecallpro.com/resources/junk-removal-pricing/ , https://getjobber.com/academy/junk-removal/how-to-price-a-junk-removal-job/ , https://www.method.me/pricing-guides/how-much-to-charge-for-junk-removal/ | 2026-12-07 | quant | low-medium. Routes of 3 to 8 pickups per truck | https://myquoteiq.com/best-software-for-junk-removal-businesses/ | 2026-12-07 | quant (vendor) | low.',
  qa=['Built with openpyxl (tools/sheets/d20261207c/lanec1.py). Recalculated with LibreOffice headless: 1,408 formulas, zero errors, 44 value checks (stops, revenue, truck hours, dump fees, revenue per hour, cost, profit and the on-target flag for all 5 sample days, plus weekly totals, computed independently in Python and matched).'],
  notqa=['Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)', 'The $58 truck cost per hour and $140 target are placeholders, not benchmarks', 'Drive time home and between dump and next stop must be entered by the user', 'Capacity: 300 stops, 100 days, 12 weeks', 'No real route data']),
]
status = []
for p in P:
    d = os.path.join(R, p['slug']); os.makedirs(d, exist_ok=True)
    for src, dst in p['files']:
        if dst: shutil.copy(src, os.path.join(d, dst))
    t, s, b, f = p['cover']
    subprocess.run(['python3', 'tools/covers/cover.py', os.path.join(d, 'cover.png'), t, s, b, p['acc'], f], check=True)
    open(os.path.join(d, 'README.md'), 'w').write('# %s\n\n%s\n\n**What you get**\n%s\n\n**Who it is for:** %s\n\n**Notes:** the sample data is made up, not real results or market benchmarks. This is a planning and record-keeping tool; it is not legal, tax or financial advice.\n\nPrice: Rs %s PKR (about $%d USD)\n' % (p['name'], p['desc'], '\n'.join('- ' + x for x in p['feats']), p['who'], format(p['pkr'], ','), p['usd']))
    open(os.path.join(d, 'brief.md'), 'w').write('# Brief: %s\nNiche: waste and recycling collectors (lane C, S2 build 1, 2026-12-07)\nConcept: %s\nResearch (from lane-C/research-waste-recycling-collectors.md): %s\nConfidence: medium-low. Most sources are vendor guides and blogs; no evidence yet of buyer demand for this specific product. Price: $%d / Rs %s.\n' % (p['name'], p['concept'], p['res'], p['usd'], format(p['pkr'], ',')))
    open(os.path.join(d, 'qa-report.md'), 'w').write('# QA: %s\n\n**Tested**\n%s\n\n**NOT tested**\n%s\n\nState: pass\n' % (p['name'], '\n'.join('- ' + x for x in p['qa']), '\n'.join('- ' + x for x in p['notqa'])))
    status.append(dict(id='d20261207-' + p['k'], name=p['name'], slug=p['slug'], state='delivered', type=p['type'], software=p['sw'], note=p['qa'][0][:160]))
# HandoffKit docx
# n8n samples + setup
d = os.path.join(R, 'weight-ticket-chase-landfill-ticket-n8n-flow'); os.makedirs(d + '/sample', exist_ok=True)
hdr = ['rental_id', 'customer', 'email', 'size', 'delivery_date', 'pickup_date', 'status', 'base_price', 'included_days', 'daily_fee', 'included_tons', 'overage_rate', 'tons', 'overage_charge', 'overdue_fee', 'total', 'ticket_no', 'last_reminded']
rows = [['R001', 'Alvarez Roofing', 'ops@example.com', '20 yard', '2026-11-10', '2026-11-20', 'awaiting ticket', 450, 7, 20, 2, 80, '', '', '', '', '', ''], ['R002', 'Bright Builders', 'bb@example.com', '30 yard', '2026-11-15', '', 'out', 560, 7, 25, 3, 85, '', '', '', '', '', ''],
        ['R003', 'M. Okafor', 'mo@example.com', '10 yard', '2026-11-01', '2026-11-06', 'ticket received', 340, 7, 15, 1, 75, 1.4, 30, 0, 370, 'T-1001', '']]
with open(d + '/sample/rentals-sample.csv', 'w', newline='') as fh: w = csv.writer(fh); w.writerow(hdr); w.writerows(rows)
wb = Workbook(); ws = wb.active; ws.title = 'Rentals'; ws.append(hdr)
for r in rows: ws.append(r)
for i in range(1, len(hdr) + 1): ws.column_dimensions[ws.cell(1, i).column_letter].width = 16
wb.save(d + '/sample/rentals-sample.xlsx')
json.dump({'rental_id': 'R001', 'tons': 2.9, 'ticket_no': 'T-1234'}, open(d + '/sample/weight-ticket-sample.json', 'w'), indent=1)
open(d + '/SETUP.md', 'w').write("""# Weight Ticket Chase setup (about 30 minutes)

Two workflows share one Google Sheet.

1. In n8n choose Workflows > Import from file and import both `weight-ticket-chase-01-ticket-reminder.json` and `weight-ticket-chase-02-ticket-invoice.json`.
2. Create a Google Sheet with a tab named **Rentals** (import `sample/rentals-sample.xlsx`). Dates are YYYY-MM-DD, formatted as plain text. For each rental fill the contract terms: base_price, included_days, daily_fee, included_tons and overage_rate.
3. In each workflow open the **Config** node: sheetId, businessName, officeEmail (the only address ever emailed), emailFrom, and for workflow 1 staleDays (default 2) and cooldownDays (default 2).
4. Attach credentials on nodes that show a warning icon: Google Sheets OAuth2 and your SMTP account.

## Workflow 1: daily reminder
Set status to `awaiting ticket` when a dumpster is picked up and you are waiting for the landfill ticket. Every day at 08:00 the office gets one list of rentals waiting at least staleDays, oldest first. last_reminded is written back so the same rental is not listed again inside the cooldown.

## Workflow 2: ticket in, invoice draft out
POST JSON to the Production URL of the Webhook node when a ticket arrives: `{"rental_id":"R001","tons":2.9,"ticket_no":"T-1234"}` (see `sample/weight-ticket-sample.json`). The workflow:
- looks up the rental and its contract terms;
- days on site = pickup_date - delivery_date; overdue days = days on site - included_days (never below 0); overdue fee = overdue days x daily_fee;
- overage tons = tons - included_tons (never below 0); overage charge = overage tons x overage_rate;
- writes tons, charges, total, ticket_no and status `ticket received` back to the row and emails a DRAFT invoice to officeEmail.
If the rental is unknown, tons are missing or invalid, or the dates are bad, the office gets a problem alert and the sheet is not changed. Customers are never emailed by these workflows.

## Please note
Test with a copy of your sheet first. Invoice figures are drafts: check them against the ticket and invoice from your accounting tool. Tested in a simulator only, never in a live n8n.
""")
json.dump(status, open('daily/2026-12-07/lane-C/status-build1.json', 'w'), indent=1)
print('packed', len(status))
