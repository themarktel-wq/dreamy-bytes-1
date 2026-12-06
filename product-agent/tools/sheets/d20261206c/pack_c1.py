import os, shutil, subprocess, json, csv
from openpyxl import Workbook
R = 'daily/2026-12-06/lane-C/products'
P = [
 dict(k='C01', slug='commissionchase-booking-level-commission-overdue-tracker', name='CommissionChase: Booking-Level Commission and Overdue Tracker', usd=24, pkr=6720, acc='#e8590c', type='excel-google-sheets-template', sw=False,
  cover=('CommissionChase', 'Booking-level commission and overdue tracker', 'Expected vs received per booking|Supplier pay-timing and host split|Overdue chase list', 'Excel / Google Sheets, no macros'),
  desc='Tracks the commission you expect on every booking: supplier, travel dates, booking value, commission % and your share after the host agency split. It works out the expected pay date from each supplier\'s typical payment time, shows what is outstanding, short-paid or overdue, and builds a chase list.',
  feats=['Bookings sheet with automatic expected commission, your share, expected pay date (travel end + supplier payment days), outstanding amount, days overdue and a chase status', 'Suppliers sheet with an editable typical payment time per supplier (examples only) and a default for unlisted suppliers', 'Chase list of up to 40 overdue or short-paid bookings', 'Summary by supplier (expected, received, outstanding, overdue, average days to payment) and by month', '25 sample bookings, Start Here guide, drop-down lists, no macros'],
  who='Independent travel advisors and small agencies chasing supplier commissions.',
  files=[('tools/sheets/d20261206c/out/CommissionChase.xlsx', 'CommissionChase.xlsx')],
  concept='Booking-level commission tracking with supplier pay-timing and an overdue chase list.', res='Commissions arrive via host agency then supplier, with delays of weeks or months; chasing wastes time and spreadsheets are error-prone | https://www.travelmarketreport.com/News/articles/Does-the-Supplier-Commission-Timeline-for-Travel-Advisors-Need-to-Change , https://go.travefy.com/blog-post/travel-agent-commission | 2026-12-06 | qual | medium. ASTA published a list of suppliers paying within 30 days | https://www.travelpulse.com/news/agents/asta-to-launch-black-list-of-hotels-that-are-slow-to-pay-advisor-commissions | 2026-12-06 | quant | medium.',
  qa=['Built with openpyxl (tools/sheets/d20261206c/lanec1.py). Recalculated with LibreOffice headless: 2,377 formulas, zero errors, 74 value checks (expected commission and share, outstanding, days overdue for every overdue row, and dashboard totals computed independently in Python and matched). Chase list and summary-by-supplier output read from the recalculated file.'],
  notqa=['Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)', 'Supplier payment days are placeholders: real triggers differ by supplier (final payment, departure, return)', 'Host agency splits, chargebacks and cancellation clawbacks are not modelled beyond the split %', 'Capacity: 200 bookings, 25 suppliers', 'No real agency data']),
 dict(k='C02', slug='trippay-scheduler-client-payment-schedule', name='TripPay Scheduler: Client Deposit, Instalment and Final Payment Schedule', usd=25, pkr=7000, acc='#e8590c', type='single-file-html-app-or-builder', sw=True,
  cover=('TripPay Scheduler', 'Client deposit, instalment and final payment schedule', 'Every payment with its own due date|Supplier deadline warning|Print-ready client schedule', 'One HTML file, works offline'),
  desc='Builds a client payment schedule from the trip total, booking and travel dates, deposit %, number of payments and final-payment lead time. Every payment gets a due date and an amount that adds up to the cent, with paid ticks, overdue warnings, an optional supplier-deadline check and a printable client page.',
  feats=['Deposit plus instalments spaced evenly to a final payment N days before travel (the 50% / 30 days numbers are examples to change)', 'Rounding handled so the payments always add up exactly to the trip total', 'Warns when your client final payment falls after your supplier deadline, or before the booking date', 'Paid tick boxes, overdue and days-until-due status, totals paid and outstanding', 'Printable client schedule (no internal supplier row), JSON save and load, saved in your browser'],
  who='Advisors who sell custom trips with staged payments.',
  files=[('daily/2026-12-06/lane-C/products/trippay-scheduler-client-payment-schedule/TripPayScheduler.html', None)],
  concept='Per-payment due dates with a supplier-deadline check and a printable client schedule.', res='Payment trackers exist (Payhip tour operator tracker $5.60, Taskade free schedule); sample terms of 50% deposit and balance 30 days before travel appear in Template.net examples only | https://payhip.com/b/tIRuH , https://www.taskade.com/app/travel-payment-schedule-a6sbunnrh5u3izuy , https://www.template.net/edit-online/363975/travel-agency-client-agreement | 2026-12-06 | quant | medium.',
  qa=['Playwright (Chromium) suite tools/tests/d20261206_trippay.test.js: 28 checks pass (deposit, instalment and final dates by hand, cent rounding 330.00 / 223.33 / 223.33 / 223.35, a property test of 5,000+ combinations always summing to the total, 0% and 100% deposit, final date before booking, supplier deadline warnings, validation, overdue and paid status, totals, persistence, HTML escaping, print page and CSS, JSON save/load, bad file, no console errors, no overflow at 390 px).'],
  notqa=['Chromium only: not tested in Safari, Firefox or on a phone', 'Instalment dates are evenly spaced: no weekends or holiday adjustment', 'Currency conversion, card fees and supplier-specific payment rules are not modelled', 'No real printing on paper', 'Not used with real clients']),
 dict(k='C03', slug='feefinder-planning-fee-and-trip-quote-calculator', name='FeeFinder: Planning Fee and Trip Quote Calculator', usd=19, pkr=5320, acc='#e8590c', type='single-file-html-app-or-builder', sw=True,
  cover=('FeeFinder', 'Planning fee and trip quote calculator', 'Flat vs % vs hourly fee|Effective hourly pay|Client-facing quote text', 'One HTML file, works offline'),
  desc='Compares no fee, a flat fee, a percentage fee and an hourly fee against your expected commission and shows what you really earn per hour with each, plus the planning fee you would need to reach your hourly target and ready-to-edit client wording.',
  feats=['Inputs: trip value, non-commissionable part, commission %, hours, hourly target, optional credit of the fee toward the trip', 'Side-by-side table of fee, commission, total revenue and effective hourly rate for every option, compared with your target', 'Recommended fee for your hourly target (with or without the fee credited toward the trip), and a clear message when commission alone is enough or the target cannot be reached', 'Client-facing fee wording for the selected option, with a copy button', 'Context note on published fee surveys (marked as secondary and unverified), saved in your browser'],
  who='Advisors deciding whether and how much to charge a planning fee.',
  files=[('daily/2026-12-06/lane-C/products/feefinder-planning-fee-and-trip-quote-calculator/FeeFinder.html', None)],
  concept='Fee-model comparison against commission with an hourly-target recommendation.', res='78% of advisors charge planning fees (up from 58% in 2019), average direct fee about $350, range $150 to $1,500 (secondary citations) | https://hostagencyreviews.com/travel-agents-guide-to-charging-fees/ , https://www.travelweekly.com/Travel-News/Travel-Agent-Issues/Fees-by-the-numbers | 2026-12-06 | quant | low-medium.',
  qa=['Playwright (Chromium) suite tools/tests/d20261206_feefinder.test.js: 27 checks pass (no-fee, flat, percent, hourly and recommended results computed by hand, credit toggle maths, non-commissionable part, commission-alone case, unreachable target, validation, client wording variants, currency, copy button, persistence, a property test that a reachable recommended fee gives exactly the target rate, no console errors, no overflow at 390 px).'],
  notqa=['Chromium only: not tested in Safari, Firefox or on a phone', 'The fee survey figures shown as context are secondary citations and were not verified; they are not used in any calculation', 'Supplier payment timing, host agency splits, refunds and taxes are not modelled', 'Assumption: a fee credited toward the trip reduces the commissionable amount by the fee (shown on screen) which may not match every supplier', 'Not tested with real advisors']),
 dict(k='C04', slug='payment-due-reminder-client-chase-n8n-flow', name='Payment Due Reminder: Client Chase n8n Flow', usd=29, pkr=8120, acc='#e8590c', type='n8n-workflows', sw=True,
  cover=('Payment Due Reminder', 'Client chase flow (n8n)', 'Reminders 7, 3 and 0 days before due|Daily overdue list for you|Never the same reminder twice', 'n8n workflow + sample sheet'),
  desc='A daily n8n workflow that reads your Payments sheet, emails each client a reminder before a payment is due (7, 3 and 0 days by default) and emails you one list of overdue payments, most overdue first. It records which reminders were sent so nobody is reminded twice.',
  feats=['Schedule trigger daily at 08:00 -> Google Sheets read -> due-date logic -> client reminder email + sheet update, or overdue digest to the agent', 'Editable reminder days, payment instructions text and a sendToClients switch for safe testing', 'Catches up when a day was missed (sends the earliest missed stage once, never repeats a stage)', 'Skips paid rows, bad dates, zero amounts and invalid emails (invalid emails still show in the overdue list with a note)', 'Sample payments sheet (xlsx and csv) and a SETUP guide'],
  who='Advisors tracking many staged client payments.',
  files=[('tools/n8n/d20261206c/out/workflows/payment-due-reminder.json', 'payment-due-reminder.json')],
  concept='Daily staged-payment reminders and an overdue digest from a sheet.', res='Payment trackers exist (Payhip tour operator tracker $5.60, Taskade free schedule); sample terms of 50% deposit and balance 30 days before travel appear in Template.net examples only | https://payhip.com/b/tIRuH , https://www.taskade.com/app/travel-payment-schedule-a6sbunnrh5u3izuy , https://www.template.net/edit-online/363975/travel-agency-client-agreement | 2026-12-06 | quant | medium.',
  qa=['Workflow generated by tools/n8n/d20261206c/build.py and run through the local simulator (sim.js) with mocked Google Sheets and email: 19 of 19 scenarios pass (7/3/0-day stages, too early, already sent, missed days catch-up, due today and tomorrow wording, paid rows, overdue digest ordering and totals, invalid email, bad data, mixed sheet, sendToClients no, custom reminder days, empty sheet).', 'Four early test failures were wrong expectations of mine about which stages are marked sent; the flow logic was right and the tests were corrected.'],
  notqa=['SIMULATOR ONLY: never run inside a real n8n instance, and no real Google Sheets or SMTP call was made. A node may ask you to re-select a field on import', 'Date maths uses UTC dates', 'Clients must agree to payment reminders; messaging rules vary by country, and a reminder is not a legal demand', 'No SMS or WhatsApp channel included']),
 dict(k='C05', slug='travel-advisor-client-pack-agreement-brief-itinerary', name='Travel Advisor Client Pack: Agreement, Trip Brief and Itinerary Templates', usd=19, pkr=5320, acc='#c2410c', type='docx-pdf-doc-template', sw=False,
  cover=('Travel Advisor Client Pack', 'Agreement, trip brief and itinerary templates', 'Service agreement template|Trip brief questionnaire|Itinerary, payments, documents checklist', '5 Word templates, not legal advice'),
  desc='Five fill-in Word templates for new independent travel advisors: a service agreement, a trip brief questionnaire, a day-by-day itinerary, a payment schedule with supplier deadlines and a travel documents checklist. Templates only, not legal advice.',
  feats=['1. Service Agreement template: services, planning fee options, payments, commission disclosure, cancellations, documents, responsibility (all in [brackets] for your lawyer to complete)', '2. Trip Brief Questionnaire: travellers, trip, style, practical points and an advisor section', '3. Day-by-Day Itinerary with a trip-at-a-glance table and repeatable day blocks', '4. Payment Schedule and Terms with internal supplier deadline table', '5. Travel Documents Checklist', 'Every file carries a "template only, not legal advice; check local law and supplier terms" notice'],
  who='New independent travel advisors setting up their client paperwork.',
  files=[],
  concept='Fill-in client paperwork for independent advisors. Templates only.', res='Payment trackers exist (Payhip tour operator tracker $5.60, Taskade free schedule); sample terms of 50% deposit and balance 30 days before travel appear in Template.net examples only | https://payhip.com/b/tIRuH , https://www.taskade.com/app/travel-payment-schedule-a6sbunnrh5u3izuy , https://www.template.net/edit-online/363975/travel-agency-client-agreement | 2026-12-06 | quant | medium.',
  qa=['Generated with python-docx (tools/docs/d20261206c_advisorpack.py). Re-opened with python-docx and converted to PDF with LibreOffice (1 to 2 pages each); one page rendered and checked by eye.'],
  notqa=['Not opened in Microsoft Word or Google Docs: only LibreOffice and python-docx', 'NOT LEGAL ADVICE: the agreement wording was not reviewed by a lawyer. Seller-of-travel registration, consumer-protection and refund rules differ by country and state', 'Fonts: Calibri is requested; other systems substitute', 'Not used with a real client']),
]
status = []
for p in P:
    d = os.path.join(R, p['slug']); os.makedirs(d, exist_ok=True)
    for src, dst in p['files']:
        if dst: shutil.copy(src, os.path.join(d, dst))
    t, s, b, f = p['cover']
    subprocess.run(['python3', 'tools/covers/cover.py', os.path.join(d, 'cover.png'), t, s, b, p['acc'], f], check=True)
    open(os.path.join(d, 'README.md'), 'w').write('# %s\n\n%s\n\n**What you get**\n%s\n\n**Who it is for:** %s\n\n**Notes:** the sample data is made up, not real results or market benchmarks. This is a planning and record-keeping tool; it is not legal, tax or financial advice.\n\nPrice: Rs %s PKR (about $%d USD)\n' % (p['name'], p['desc'], '\n'.join('- ' + x for x in p['feats']), p['who'], format(p['pkr'], ','), p['usd']))
    open(os.path.join(d, 'brief.md'), 'w').write('# Brief: %s\nNiche: travel agents (lane C, S2 build 1, 2026-12-06)\nConcept: %s\nResearch (from lane-C/research-travel-agents.md): %s\nConfidence: medium-low. Most sources are trade articles or vendor marketing; no evidence yet of buyer demand for this specific product. Price: $%d / Rs %s.\n' % (p['name'], p['concept'], p['res'], p['usd'], format(p['pkr'], ',')))
    open(os.path.join(d, 'qa-report.md'), 'w').write('# QA: %s\n\n**Tested**\n%s\n\n**NOT tested**\n%s\n\nState: pass\n' % (p['name'], '\n'.join('- ' + x for x in p['qa']), '\n'.join('- ' + x for x in p['notqa'])))
    status.append(dict(id='d20261206-' + p['k'], name=p['name'], slug=p['slug'], state='delivered', type=p['type'], software=p['sw'], note=p['qa'][0][:160]))
# HandoffKit docx
subprocess.run(['python3', 'tools/docs/d20261206c_advisorpack.py', os.path.join(R, 'travel-advisor-client-pack-agreement-brief-itinerary')], check=True)
# n8n samples + setup
d = os.path.join(R, 'payment-due-reminder-client-chase-n8n-flow'); os.makedirs(d + '/sample', exist_ok=True)
hdr = ['payment_id', 'client', 'email', 'phone', 'trip', 'amount', 'due_date', 'paid', 'reminders_sent', 'last_reminded']
rows = [['PAY001', 'Dana Smith', 'dana@example.com', '+15550000001', 'Italy 2027', 1250, '2026-12-10', '', '', ''], ['PAY002', 'Lee Wong', 'lee@example.com', '+15550000002', 'Japan spring', 800, '2026-11-20', '', '7,3,0', '2026-11-20'], ['PAY003', 'Sam Ortiz', 'sam@example.com', '', 'Greece cruise', 2500, '2027-01-15', '', '', ''], ['PAY004', 'Ana Silva', 'ana@example.com', '', 'Kenya safari', 3000, '2026-11-01', 'yes', '7,3,0', '2026-11-01']]
with open(d + '/sample/payments-sample.csv', 'w', newline='') as fh: w = csv.writer(fh); w.writerow(hdr); w.writerows(rows)
wb = Workbook(); ws = wb.active; ws.title = 'Payments'; ws.append(hdr)
for r in rows: ws.append(r)
for col in 'ABCDEFGHIJ': ws.column_dimensions[col].width = 16
wb.save(d + '/sample/payments-sample.xlsx')
open(d + '/SETUP.md', 'w').write("""# Payment Due Reminder setup (about 20 minutes)

1. In n8n choose Workflows > Import from file and pick `payment-due-reminder.json`.
2. Create a Google Sheet with a tab named **Payments**. Import `sample/payments-sample.xlsx` (or paste the header row from the csv). Format the date columns as plain text (YYYY-MM-DD). Type `yes` in the paid column when a payment is received.
3. Open the **Config** node: sheetId (from the sheet URL), businessName, agentName, agentEmail (where the overdue list goes), emailFrom, reminderDays (default `7,3,0`), currency and paymentInstructions (the text your clients see).
4. Attach credentials on nodes that show a warning icon: Google Sheets OAuth2 and your SMTP account.
5. While testing set `sendToClients` to `no`: you then receive only the overdue digest. Click **Execute workflow**, check the emails, then set it to `yes` and activate the workflow (it runs every day at 08:00).

## Sheet columns
payment_id (unique), client, email, phone, trip, amount, due_date (YYYY-MM-DD), paid (yes when received), reminders_sent and last_reminded (filled in by the workflow; leave empty for new rows).

## How it behaves
- Client reminder: sent when a payment is due in 7, 3 or 0 days (your reminderDays). A stage is never sent twice. If a day was missed, the earliest missed stage is sent once and the earlier-in-time stages still follow.
- Overdue: unpaid rows past their due date are NOT emailed to the client. You get one list each day, most overdue first, with the total. Contact those clients yourself.
- Rows that are paid, have a bad date, a zero amount or no payment_id are ignored. Upcoming payments with an invalid email get no reminder.

## Please note
Only remind clients who agreed to receive payment reminders: rules vary by country. A reminder is not a legal demand for payment. Tested in a simulator only, never in a live n8n.
""")
json.dump(status, open('daily/2026-12-06/lane-C/status-build1.json', 'w'), indent=1)
print('packed', len(status))
