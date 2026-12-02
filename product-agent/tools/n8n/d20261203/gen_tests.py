import json, sys, datetime
OUT = sys.argv[1]
today = datetime.datetime.now(datetime.timezone.utc).date()
def day(n): return (today + datetime.timedelta(days=n)).isoformat()
def row(i, left, bag=15, rate=0.25, **kw):
    # build last_purchase so that run-out is `left` days from today: last = today + left - floor(bag/rate)
    sup = int(bag // rate); r = dict(customer_id=i, customer='Dana Smith', email='dana@example.com', phone='+1 555 123 0001', pet='Biscuit', product='Adult dog food 15kg', bag_kg=bag, kg_per_day=rate, last_purchase=day(left - sup), last_reminded='', status='active')
    r.update(kw); return r
T = []
def t(title, rows, expect=(), notexpect=(), contains=(), chan=None):
    T.append(dict(file='foodrunout-reminder.json', title=title, sample={}, query={}, cfg=chan, mocks={'Read Customers': rows}, expect=list(expect), notexpect=list(notexpect), contains=[list(c) for c in contains], trigger='cron'))
SEND = ['Send email', 'Mark reminded']; WAN = 'WhatsApp send (only if channel = whatsapp)'
t('3 days left: reminder sent and sheet updated', [row('C1', 3)], expect=SEND, contains=[('Send email', 'in about 3 days'), ('Send email', 'Biscuit'), ('Mark reminded', 'C1'), ('Mark reminded', day(0))])
t('exactly 5 days left (default window): reminded', [row('C2', 5)], expect=['Send email'])
t('6 days left: too early', [row('C3', 6)], notexpect=['Send email'])
t('runs out today', [row('C4', 0)], expect=['Send email'], contains=[('Send email', 'today')])
t('1 day left says tomorrow', [row('C5', 1)], expect=['Send email'], contains=[('Send email', 'tomorrow')])
t('already ran out 5 days ago: still reminded', [row('C6', -5)], expect=['Send email'], contains=[('Send email', 'already')])
t('lapsed 30 days ago: not reminded', [row('C7', -30)], notexpect=['Send email'])
t('already reminded for this purchase', [row('C8', 3, last_reminded=day(-1))], notexpect=['Send email'])
t('reminded for an older purchase more than cooldown ago: reminded again', [row('C9', 3, last_reminded=day(-100))], expect=['Send email'])
t('inactive and paused customers skipped', [row('C10', 3, status='paused'), row('C11', 3, status='inactive')], notexpect=['Send email'])
t('bad numbers or dates skipped', [row('C12', 3, kg_per_day=0), row('C13', 3, bag_kg='abc'), row('C14', 3, last_purchase='last tuesday')], notexpect=['Send email'])
t('no email and no phone skipped', [row('C15', 3, email='', phone='')], notexpect=['Send email'])
t('email channel: phone-only customer skipped (no empty email send)', [row('C16', 3, email='')], notexpect=['Send email', 'Mark reminded', WAN])
t('whatsapp channel: phone-only customer gets WhatsApp item, not email', [row('C16', 3, email='')], expect=[WAN, 'Mark reminded (WhatsApp)'], notexpect=['Send email'], contains=[(WAN, '15551230001'), ('Mark reminded (WhatsApp)', 'C16')], chan='whatsapp')
t('whatsapp channel: customer without phone skipped', [row('C20', 3, phone='')], notexpect=[WAN, 'Send email'], chan='whatsapp')
t('several customers: only those due are processed', [row('C17', 2), row('C18', 20), row('C19', 4, customer='Lee Wong', email='lee@example.com')], expect=['Send email'], contains=[('Send email', 'lee@example.com'), ('Send email', 'dana@example.com')])
t('empty sheet', [{}], notexpect=['Send email'])
json.dump(T, open(OUT + '/tests.json', 'w'), indent=1)
print(len(T), 'tests')
