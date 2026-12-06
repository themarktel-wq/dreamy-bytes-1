import json, sys, datetime
OUT = sys.argv[1]; N = json.load(open('names.json')); today = datetime.datetime.now(datetime.timezone.utc).date()
def day(n): return (today - datetime.timedelta(days=n)).isoformat()
def row(i, pick_ago=3, status='awaiting ticket', **kw):
    r = dict(rental_id=i, customer='Alvarez Roofing', email='a@example.com', size='20 yard', delivery_date=day(pick_ago + 7), pickup_date=day(pick_ago), status=status, included_days=7, daily_fee=20, included_tons=2, overage_rate=80, base_price=450, last_reminded=''); r.update(kw); return r
T = []
def t(slug, title, rows, sample=None, expect=(), notexpect=(), contains=(), cfg=None, trig='cron'):
    T.append(dict(file=N[slug], title=title, sample=sample or {}, query={}, cfg=cfg, mocks={'Read Rentals': rows}, expect=list(expect), notexpect=list(notexpect), contains=[list(c) for c in contains], trigger=trig))
R = 'ticket-reminder'; GO = ['Find stale tickets', 'Mark reminded', 'Build digest', 'Email office reminder']
t(R, 'awaiting ticket 3 days: digest and sheet update', [row('R1', 3)], expect=GO, contains=[('Email office reminder', 'R1'), ('Email office reminder', '3 days ago'), ('Mark reminded', 'R1'), ('Email office reminder', 'office@yourdomain.com')])
t(R, 'exactly staleDays (2): included', [row('R2', 2)], expect=GO)
t(R, '1 day: too early', [row('R3', 1)], notexpect=GO[1:])
t(R, 'other statuses ignored', [row('R4', 5, status='out'), row('R5', 5, status='ticket received'), row('R6', 5, status='invoiced')], notexpect=GO[1:])
t(R, 'status match is case-insensitive and partial', [row('R7', 4, status='Awaiting Ticket (landfill)')], expect=GO)
t(R, 'reminded yesterday: cooldown blocks', [row('R8', 5, last_reminded=day(1))], notexpect=GO[1:])
t(R, 'reminded 3 days ago: reminded again', [row('R9', 5, last_reminded=day(3))], expect=GO)
t(R, 'bad pickup date or missing id ignored', [row('R10', 5, pickup_date='soon'), dict(customer='x', status='awaiting', pickup_date=day(5))], notexpect=GO[1:])
t(R, 'digest lists the oldest first and counts rentals', [row('R11', 3), row('R12', 9, customer='Bright Builders')], expect=GO, contains=[('Email office reminder', '2 rentals'), ('Email office reminder', '- R12')])
t(R, 'custom staleDays 5', [row('R13', 4), row('R14', 6)], expect=GO, contains=[('Email office reminder', 'R14')], cfg={'staleDays': '5'})
t(R, 'empty sheet', [{}], notexpect=GO[1:])
I = 'ticket-invoice'; OK = ['Compute overage', 'Update rental row', 'Email invoice draft']; BAD = ['Alert office (problem)']
body = lambda **k: dict(rental_id='R1', tons=3.4, ticket_no='T-77', **k)
t(I, 'on time, 1.4 tons over at 80: overage 112.00, total 562.00', [row('R1', 3)], sample=body(), expect=OK, notexpect=BAD, contains=[('Email invoice draft', '1.4 tons over'), ('Email invoice draft', '$112.00'), ('Email invoice draft', 'TOTAL: $562.00'), ('Email invoice draft', 'within included days'), ('Update rental row', 'ticket received'), ('Email invoice draft', 'DRAFT')], trig='webhook')
t(I, 'within included tons: no overage line charge', [row('R1', 3)], sample=dict(rental_id='R1', tons=2, ticket_no='T-1'), expect=OK, contains=[('Email invoice draft', 'within included tons'), ('Email invoice draft', 'TOTAL: $450.00')], trig='webhook')
t(I, 'overdue 5 days x 20 plus overage', [row('R1', 3, delivery_date=day(15), pickup_date=day(3))], sample=body(), expect=OK, contains=[('Email invoice draft', '5 overdue days x $20.00 = $100.00'), ('Email invoice draft', 'TOTAL: $662.00')], trig='webhook')
t(I, 'exactly the included days: no overdue', [row('R1', 3, delivery_date=day(10), pickup_date=day(3))], sample=body(), expect=OK, contains=[('Email invoice draft', 'within included days')], trig='webhook')
t(I, 'zero tons is valid', [row('R1', 3)], sample=dict(rental_id='R1', tons=0), expect=OK, trig='webhook')
t(I, 'unknown rental: alert, no sheet change', [row('R1', 3)], sample=dict(rental_id='NOPE', tons=1), expect=BAD, notexpect=['Update rental row', 'Email invoice draft'], contains=[('Alert office (problem)', 'was not found')], trig='webhook')
t(I, 'missing tons: alert', [row('R1', 3)], sample=dict(rental_id='R1'), expect=BAD, notexpect=['Update rental row'], contains=[('Alert office (problem)', 'tons is missing')], trig='webhook')
t(I, 'non-numeric tons: alert', [row('R1', 3)], sample=dict(rental_id='R1', tons='heavy'), expect=BAD, notexpect=['Update rental row'], trig='webhook')
t(I, 'negative tons: alert', [row('R1', 3)], sample=dict(rental_id='R1', tons=-1), expect=BAD, notexpect=['Update rental row'], trig='webhook')
t(I, 'missing rental id: alert', [row('R1', 3)], sample=dict(tons=2), expect=BAD, contains=[('Alert office (problem)', 'rental_id is missing')], trig='webhook')
t(I, 'rental without a pickup date: alert', [row('R1', 3, pickup_date='')], sample=body(), expect=BAD, notexpect=['Update rental row'], contains=[('Alert office (problem)', 'valid delivery_date and pickup_date')], trig='webhook')
t(I, 'pickup before delivery: alert', [row('R1', 3, delivery_date=day(1), pickup_date=day(5))], sample=body(), expect=BAD, trig='webhook')
t(I, 'blank contract columns default sensibly (7 days, 0 tons)', [row('R1', 3, included_days='', included_tons='', daily_fee='', overage_rate=80)], sample=dict(rental_id='R1', tons=1), expect=OK, contains=[('Email invoice draft', '1 tons over x $80.00 = $80.00')], trig='webhook')
t(I, 'the customer is never emailed: only the office address is used', [row('R1', 3)], sample=body(), expect=OK, contains=[('Email invoice draft', 'office@yourdomain.com')], trig='webhook')
json.dump(T, open(OUT + '/tests.json', 'w'), indent=1); print(len(T), 'tests')
