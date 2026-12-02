# Lane B S4 packaging (2026-12-03). Run from repo root: python3 product-agent/daily/2026-12-03/lane-B/tests/package_s4.py
import os, json, shutil, subprocess
R = 'product-agent'; L = R + '/daily/2026-12-03/lane-B'; P = L + '/products'
plan = {x['id']: x for x in json.load(open(L + '/plan.json'))['products']}
price = lambda x: 'Price: Rs {:,} PKR (about ${} USD)'.format(x['price_pkr'], x['price_usd'])
def brief(x, main): return '# Brief: %s\n\nID: %s | Niche: %s | Type: %s\n\nUnique concept: %s\n\nPersona: %s\n\nPain points: %s\n\nPitch points: %s\n\n%s\n\nMain file: %s\n' % (x['name'], x['id'], x['niche'], x['type'], x['unique_concept'], x['persona'], x['pain_points'], x['pitch_points'], price(x), main)
def cover(d, title, sub, bullets, acc, foot): subprocess.check_call(['python3', R + '/tools/covers/cover.py', d + '/cover.png', title, sub, bullets, acc, foot])
w = lambda p, s: open(p, 'w').write(s)
I = {
 'd20261203-B11': dict(slug='vaccinegate-boarding-vaccine-and-stay-checker', main='VaccineGate.html', title='VaccineGate', sub='Boarding vaccine and stay checker', bullets='Checks vaccines cover the whole stay|Flags too-recent shots and late records|Daily chase list with message', acc='#2b5fa8', foot='Your policy, your rules. Not veterinary or legal advice.',
  readme="""# VaccineGate: Boarding Vaccine and Stay Checker

A single-file tool for small kennels and daycares that checks every reservation against the vaccine rules you set, so nobody is turned away at the door and you know who to chase today.

**What you get**
- Editable rules: which vaccines are required, how many months each is valid, and how many days before arrival a shot must be given (for example 14 for Bordetella), plus the hour deadline for records
- Dogs with the date each vaccine was given; reservations with arrival and departure
- Per reservation status: OK, EXPIRES DURING STAY, TOO RECENT, MISSING RECORD or RECORDS LATE, with the date it is fixed or becomes eligible
- Dashboard counts, next-14-days view, filter by status and a chase list with a message you can edit and copy
- CSV export of the check, JSON backup and import, print sign-off line, 5 example dogs with a Reset button

**Who it is for:** Owners and managers of small kennels, boarding and daycare businesses.

**Notes**
- Single HTML file. Data stays in this browser: back up with Export JSON.
- The default rules are examples. Requirements differ by kennel, insurer and state or local law. Confirm yours with your vet and local rules.
- A record-keeping aid, not veterinary or legal advice.

%s
""", qa="""# QA: VaccineGate

Tested (Playwright, Chromium, mocked date 2026-12-03, 28 checks pass):
- All five statuses on sample data; expiry on the departure day counts as OK, expiry the day before departure is flagged
- Edge case: shot given exactly 14 days before arrival is OK, 13 days is TOO RECENT; editing the lead-days rule flips the result
- Record deadline hours (72 vs 24) flips RECORDS LATE vs MISSING RECORD; making an optional vaccine required adds missing records
- Status filters, chase message names the dog and vaccine, add dog and reservation, CSV content, JSON export and import, bad file rejected, persistence after reload, print view, no horizontal overflow at 390 px

NOT tested:
- Safari/Firefox, real phones, hundreds of reservations
- Any real kennel's rules, insurer or state requirement; the default rules are examples

Test script: tests/test_vaccinegate.js (outside the product folder)

State: pass
"""),
 'd20261203-B12': dict(slug='roundboard-daily-feeding-medication-and-incident-board', main='RoundBoard.html', title='RoundBoard', sub='Daily feeding, medication and incident board', bullets='One board every shift reads|Feeding and medication check-offs|Incident log and medication record', acc='#8a4b12', foot='Check your own state rules. Not veterinary or legal advice.',
  readme="""# RoundBoard: Daily Feeding, Medication and Incident Board

A single-file board for kennels and boarding shifts: every dog in residence with feeding and medication tasks by time slot, check-offs with initials and time, an incident log and print sheets.

**What you get**
- Dogs in residence with run, arrival and departure, food and amount, feed times, notes and emergency contact
- Medications with name, strength, dose, route, time slots and start and end dates
- Today view grouped by AM feed, midday, PM feed and bedtime; check off with your initials; overdue tasks highlighted (due times and grace minutes are editable)
- Shift handoff note per day
- Incident log: date and time, dog, type (escape, injury needing vet, illness, death, other), what happened, action, vet, owner informed, reported to authority
- Printable shift sheet and medication record; JSON backup and import; 6 example dogs with a Reset button

**Who it is for:** Kennel owners and shift leads at small boarding and daycare businesses.

**Notes**
- Single HTML file. Data stays in this browser: back up with Export JSON.
- Record requirements vary by state and local authority (some states require specific medication and incident fields). The fields here are common ones: check what applies to you.
- A record-keeping aid, not veterinary or legal advice.

%s
""", qa="""# QA: RoundBoard

Tested (Playwright, Chromium, mocked date 2026-12-03 and time 13:30, 29 checks pass):
- Task counts for the sample (16 tasks, 7 overdue); a dog arriving later is not shown today
- Check-off is refused without initials; with initials the time and initials are recorded and persist after reload; unchecking restores overdue
- Overdue logic with grace minutes (60 and 240), past days all overdue, future days none
- Handoff note persistence, add dog and medication (new tasks appear), incident log add, medication record lists doses given
- Shift sheet and medication record print views, JSON export and import, bad file rejected, reset, no horizontal overflow at 390 px

NOT tested:
- Safari/Firefox, real phones, tablets used as wall boards, many dogs (50 or more)
- Any specific state's record-keeping rule; the fields are common examples

Test script: tests/test_roundboard.js (outside the product folder)

State: pass
"""),
 'd20261203-B13': dict(slug='holiday-peak-booking-and-deposit-planner', main='Holiday-Peak-Booking-and-Deposit-Planner.xlsx', title='Holiday Peak Booking and Deposit Planner', sub='Spreadsheet for kennels and boarding', bullets='Model each peak date and cancel risk|Compare no deposit, flat and 50%|Waitlist refill and net revenue at risk', acc='#c2410c', foot='Example numbers only. Not legal or financial advice.',
  readme="""# Holiday Peak Booking and Deposit Planner

A spreadsheet for kennel and boarding owners to plan Thanksgiving, Christmas and summer peaks with numbers: runs booked, waitlist, expected late cancels, the deposit held, what your policy keeps and the revenue still at risk.

**What you get**
- Setup tab: runs and nightly rates by size, holiday premium, deposit mode (flat, percent or none), minimum nights, refund window, late-cancel fee, waitlist refill rate
- Calendar tab: one row per peak date (50 rows) with stay revenue, deposit, expected cancels, revenue lost, kept by policy, refilled from waitlist and net revenue at risk
- Revenue tab: totals and a chart of net revenue at risk by date
- Policy Compare tab: three policies side by side on the same calendar, with your own cancel-rate assumptions
- Checklist tab: items to settle before publishing a policy
- Works in Excel, Google Sheets and LibreOffice; no macros; labeled example data

**Who it is for:** Owners of small kennels and boarding businesses planning holiday and summer policies.

**Notes:** the cancel-rate effect of a deposit is your own assumption: no published number is applied. Example data is made up. Not legal, tax or financial advice.

%s
""", qa="""# QA: Holiday Peak Booking and Deposit Planner

Tested:
- Built with openpyxl; recalculated in LibreOffice (headless): zero formula errors across 937 formulas
- 11 value checks against an independent Python model all match: stay revenue booked, deposits held, expected cancels, revenue lost, kept by policy, refilled from waitlist, net revenue at risk, and the net at risk for each of the three compared policies

NOT tested:
- Microsoft Excel itself, Google Sheets import, phone apps
- Real kennel data; the example cancel rates and deposit effects are made up
- Whether a given deposit or fee is allowed where the business operates

State: pass
"""),
 'd20261203-B14': dict(slug='kennel-run-profit-and-add-on-mix-sheet', main='Kennel-Run-Profit-and-Add-On-Mix-Sheet.xlsx', title='Kennel Run Profit and Add-On Mix Sheet', sub='Spreadsheet for kennels and boarding', bullets='Profit per run and break-even occupancy|Counts your own owner hours|What-if on price, add-ons, occupancy', acc='#0f766e', foot='Example numbers only. Not tax or financial advice.',
  readme="""# Kennel Run Profit and Add-On Mix Sheet

A spreadsheet that shows whether your boarding business really makes money: yearly profit, profit per run and the occupancy you must hit to break even, with your own hours counted at an owner wage and your add-on menu included.

**What you get**
- Inputs tab: runs and nightly rates by size, occupancy by season, add-on menu with price, your cost and the share of stays that buy it
- Labor tab: staff hours, wages and payroll burden, plus owner hours at an owner wage
- Costs tab: monthly fixed costs
- P&L tab: revenue, costs, profit, margin, profit per run, break-even occupancy
- What-if tab: price +5% and +10%, add-on buy-rate +10 points, occupancy 60, 70 and 75 percent, and a combined case
- Dashboard tab with headline numbers and a chart
- Works in Excel, Google Sheets and LibreOffice; no macros; labeled example data

**Who it is for:** Owners of kennels, boarding and daycare businesses.

**Notes:** labor is treated as fixed in the break-even calculation. Example data is made up. Not tax, legal or accounting advice.

%s
""", qa="""# QA: Kennel Run Profit and Add-On Mix Sheet

Tested:
- Built with openpyxl; recalculated in LibreOffice (headless): zero formula errors across 86 formulas
- 6 value checks against an independent Python model match: revenue, profit, break-even occupancy, base what-if equals P&L, price +5% and occupancy 60% scenarios

NOT tested:
- Microsoft Excel itself, Google Sheets import, phone apps
- Real kennel data; all inputs are examples
- Seasonal staffing changes (labor is modelled as fixed)

State: pass
"""),
}
status = []
for id_, it in I.items():
    x = plan[id_]; d = P + '/' + it['slug']; os.makedirs(d, exist_ok=True)
    if it['main'].endswith('.xlsx'):
        shutil.copy('/tmp/claude-0/kb_out/%s.xlsx' % id_, d + '/' + it['main'])
    cover(d, it['title'], it['sub'], it['bullets'], it['acc'], it['foot'])
    w(d + '/README.md', it['readme'].replace('%s', price(x))); w(d + '/brief.md', brief(x, it['main'])); w(d + '/qa-report.md', it['qa'])
    status.append(dict(id=id_, name=x['name'], slug=it['slug'], state='delivered', type=x['type'], software=x['software'], note='QA pass; see qa-report.md'))
json.dump(status, open(L + '/status-build3.json', 'w'), indent=1); print(len(status), 'packaged')
