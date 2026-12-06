# Lane B S4 packaging (2026-12-06). Run from repo root.
import os, json, shutil, subprocess
R = 'product-agent'; L = R + '/daily/2026-12-06/lane-B'; P = L + '/products'
plan = {x['id']: x for x in json.load(open(L + '/plan.json'))['products']}
price = lambda x: 'Price: Rs {:,} PKR (about ${} USD)'.format(x['price_pkr'], x['price_usd'])
def brief(x, main): return '# Brief: %s\n\nID: %s | Niche: %s | Type: %s | Confidence: %s\n\nUnique concept: %s\n\nPersona: %s\n\nPain points: %s\n\nPitch points: %s\n\n%s\n\nMain file: %s\n' % (x['name'], x['id'], x['niche'], x['type'], x['confidence'], x['unique_concept'], x['persona'], x['pain_points'], x['pitch_points'], price(x), main)
def cover(d, title, sub, bullets, acc, foot): subprocess.check_call(['python3', R + '/tools/covers/cover.py', d + '/cover.png', title, sub, bullets, acc, foot])
w = lambda p, s: open(p, 'w').write(s)
I = {
 'd20261206-B11': dict(slug='dentist-account-statements-and-aging-sheet', main='Dentist-Account-Statements-and-Aging-Sheet.xlsx', src='/tmp/claude-0/s4_out/d20261206-B11.xlsx', title='Dentist Account Statements and Aging', sub='Spreadsheet for small dental labs', bullets='Aging buckets per dentist account|Share over 90 days vs your target|Printable statements and reminders', acc='#0b7285', foot='Example data only. Not accounting or legal advice.',
  readme="""# Dentist Account Statements and Aging Sheet

A spreadsheet for small dental labs to see which dentist accounts owe what, how old it is, and who to chase, with a printable statement per account and three levels of reminder wording. No patient data is needed or stored.

**What you get**
- Settings tab: As-Of date (blank uses today), your target for the share of receivables over 90 days, your lab name
- Accounts tab: up to 50 dentist accounts with terms in days and a credit limit
- Invoices tab: up to 500 invoices (invoice number, account, date, amount, paid amount and date, cases); balance, due date, days past due and aging bucket calculate themselves
- Aging tab: per account Current, 1-30, 31-60, 61-90 and over 90 days, total, share over 90 days, over-credit-limit flag
- Dashboard tab: total receivables, share over 90 days against your target, approximate DSO, accounts over limit, chart
- Statements tab: pick an account, print a statement (up to 30 open invoices) and see the suggested reminder level
- Reminders tab: friendly, firm and final wording that fills in the account
- Works in Excel, Google Sheets and LibreOffice; no macros; made-up example data

**Who it is for:** Owners and bookkeepers of small dental laboratories.

**Notes:** the 10% starting target is adapted from general dental-practice receivables advice, not a lab-specific standard: set your own. DSO is a rough guide. Example data is made up. Not accounting, tax or legal advice.

%s
""", qa="""# QA: Dentist Account Statements and Aging Sheet

Tested:
- Built with openpyxl; recalculated in LibreOffice (headless) with a fixed As-Of date of 2026-12-06: zero formula errors across 3,272 formulas
- 9 value checks against an independent Python model all match: the five aging buckets, total receivables, dashboard total, DSO, and the printed statement total for one account

NOT tested:
- Microsoft Excel itself, Google Sheets import, phone apps
- Real lab data; all accounts and invoices are made up
- Leaving the As-Of date blank (uses TODAY(); the formula is simple but only the fixed date was verified)
- More than 50 accounts or 500 invoices (not supported)

Plan note: confidence low-medium (no lab-specific receivables guide was found; the 10% target is adapted from dental-practice advice).

State: pass
"""),
 'd20261206-B12': dict(slug='no-show-policy-builder-and-cost-calculator', main='NoShowPolicyBuilder.html', title='No-Show Policy Builder', sub='Cancellation policy and cost calculator', bullets='Plain-English policy from your choices|Client acknowledgement line|Yearly cost of missed sessions', acc='#3b6e6a', foot='Admin only. Not legal or clinical advice.',
  readme="""# No-Show Policy Builder and Cost Calculator

A single-file tool for private-practice counsellors: choose your own cancellation terms and get a plain-English policy, a client acknowledgement line for your intake pack and a short reminder text, then see what missed sessions cost you in a year.

**What you get**
- Your choices: notice hours, fee type (full, percent or flat), fee amount, exceptions (illness, emergency, technology failure, first late cancellation waived), how fees are collected, telehealth line, editable insurance note
- Three ready-to-copy texts: the policy, the acknowledgement line and a short reminder
- Cost calculator: sessions per week, no-show rate, weeks worked, share of fees you collect: missed sessions, yearly loss, recovered amount and what is still lost
- Copy buttons, print view, settings saved in your browser, Reset to example

**Who it is for:** Solo counsellors and therapists in private practice (administration only).

**Notes**
- Admin tool, not legal or clinical advice. Check your professional body's code and local law, and have clients agree in writing at intake.
- The insurance wording is an editable placeholder: change it to match your own situation.
- Single HTML file; nothing is sent anywhere.

%s
""", qa="""# QA: No-Show Policy Builder and Cost Calculator

Tested (Playwright, Chromium, 27 checks pass):
- Cost maths against hand calculations: 20 sessions x 46 weeks x 8% = 73.6 missed; loss, fee per missed session and recovered amount for percent, full and flat fee types; flat fee capped at the session fee; 0% rate gives zero
- Policy text variants: notice hours, each exception, none chosen, only first-waived, card on file, zero notice, telehealth and insurance toggles
- Acknowledgement and reminder text names the practice and notice; copy button; settings persist after reload; Reset; print view hides inputs; disclaimer visible
- Bug found and fixed: a denied clipboard permission caused an uncaught error; the fallback copy path now handles it quietly

NOT tested:
- Safari/Firefox, real phones
- Whether any wording meets a given professional body's or country's requirements (it does not claim to)

State: pass
"""),
 'd20261206-B13': dict(slug='private-pay-fee-ledger-and-monthly-income-sheet', main='Private-Pay-Fee-Ledger-and-Monthly-Income-Sheet.xlsx', src='/tmp/claude-0/s4_out/d20261206-B13.xlsx', title='Private-Pay Fee Ledger', sub='Spreadsheet for solo private-pay practices', bullets='Fees by client code, no names|Monthly income and outstanding|Year summary and set-aside', acc='#2f7d6d', foot='Example data only. Not tax or accounting advice.',
  readme="""# Private-Pay Fee Ledger and Monthly Income Sheet

A fee ledger for a solo private-pay practice. It holds money records only: client codes, fees and payments, with no names, no contact details and no session content.

**What you get**
- Settings tab: year to report, your set-aside %, your lists of session types and payment methods
- Clients tab: client codes with rate category, standard fee, total billed, total paid, balance owing and number of sessions
- Ledger tab: up to 500 rows (date, client code, type, fee due, amount paid, method); outstanding, status and month calculate themselves
- Monthly tab: 12 months of sessions, fees billed, income received, average fee, no-show and late-cancel fee income, outstanding, with a chart
- Year Summary tab: income, your expenses block, net, a set-aside amount at your own percentage, fees still outstanding
- Instructions on keeping names and notes out of the sheet
- Works in Excel, Google Sheets and LibreOffice; no macros; made-up example data

**Who it is for:** Solo private-pay counsellors and other self-employed practitioners.

**Notes:** the set-aside % is a placeholder you choose with your accountant. Example data is made up. Check the record-keeping your professional body and local law require. Not tax, accounting or legal advice.

%s
""", qa="""# QA: Private-Pay Fee Ledger and Monthly Income Sheet

Tested:
- Built with openpyxl; recalculated in LibreOffice (headless): zero formula errors across 1,835 formulas
- 11 value checks against an independent Python model all match: sessions (fee lines excluded), fees billed, income received, no-show and late-cancel fee income, outstanding, two monthly totals, two client balances, net and set-aside
- Bugs found and fixed during QA: the Monthly tab pointed at the wrong Ledger column; the month key is now numeric so SUMIFS cannot read it as a date

NOT tested:
- Microsoft Excel itself, Google Sheets import, phone apps
- Real practice data; all rows are made up
- Years other than the example year; more than 500 ledger rows or 60 client codes (not supported)

Plan note: confidence low-medium.

State: pass
"""),
 'd20261206-B14': dict(slug='retreat-alumni-rebooking-tracker', main='RetreatAlumniTracker.html', title='Retreat Alumni Rebooking Tracker', sub='Know your repeat rate and fill the next retreat', bullets='Your own repeat-guest rate|Feedback score per retreat|Invite list with English and Roman Urdu', acc='#7a4e9b', foot='Keep minimal data. Only message guests who consented.',
  readme="""# Retreat Alumni Rebooking Tracker

A single-file tool for retreat hosts to remember past guests, record feedback, measure your own repeat rate and build the invite list for the next retreat.

**What you get**
- Retreats list and guests with contact, retreats attended, a 1-5 feedback score per retreat, best thing, what to improve, rebook interest (yes, maybe, no), preferred months, tags, waitlist flag and a marketing-consent flag
- Metrics: unique guests, repeat guests, repeat rate (repeat / unique x 100), average score overall and per retreat, rebook counts, waitlist count
- Invite list for the next retreat with filters (rebook interest, minimum score, month, tag, waitlist) that shows only guests who gave marketing consent
- Message template in English or Roman Urdu with the guest's name, retreat and best thing filled in (you send it yourself), Mark contacted, and next-touch reminders
- CSV export and import (your backup), print view, example data with Reset

**Who it is for:** Retreat hosts with two or more past retreats.

**Notes**
- Privacy: store minimal data and ask for consent before marketing. Data stays in this browser: export CSV regularly.
- Public repeat-rate figures vary widely (roughly 15% to nearly half); this tool measures your own.
- Single HTML file; nothing is sent anywhere. Example guests are made up.

%s
""", qa="""# QA: Retreat Alumni Rebooking Tracker

Tested (Playwright, Chromium, mocked date 2026-12-06, 31 checks pass):
- Metrics on the example data against hand calculation: 6 unique, 3 repeat, 50% repeat rate, average score 3.9, per-retreat table, rebook counts
- Invite list filters (consent required, yes or maybe, minimum score, month, tag, waitlist), message merge in English and Roman Urdu
- Mark contacted sets last contacted today and next touch +30 days; reminders list; add guest with per-retreat scores updates the rate to 57.1%; a guest with no retreats is not counted as attended; add retreat; edit guest
- CSV export and import roundtrip keeps the metrics; a wrong file is rejected without losing data; persistence after reload; print view hides the form

NOT tested:
- Safari/Firefox, real phones, hundreds of guests
- Real guest data or the Roman Urdu wording with native-speaker review (wording is simple and editable)

State: pass
"""),
}
status = []
for id_, it in I.items():
    x = plan[id_]; d = P + '/' + it['slug']; os.makedirs(d, exist_ok=True)
    if it.get('src'): shutil.copy(it['src'], d + '/' + it['main'])
    cover(d, it['title'], it['sub'], it['bullets'], it['acc'], it['foot'])
    w(d + '/README.md', it['readme'].replace('%s', price(x))); w(d + '/brief.md', brief(x, it['main'])); w(d + '/qa-report.md', it['qa'])
    status.append(dict(id=id_, name=x['name'], slug=it['slug'], state='delivered', type=x['type'], software=x['software'], note='QA pass; see qa-report.md'))
json.dump(status, open(L + '/status-build3.json', 'w'), indent=1); print(len(status), 'packaged')
