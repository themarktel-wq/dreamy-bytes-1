import json, sys, datetime
OUT = sys.argv[1]
today = datetime.datetime.now(datetime.timezone.utc).date()
def day(n): return (today + datetime.timedelta(days=n)).isoformat()
def st(plant, qty, price='', link=''): return dict(plant=plant, qty=qty, price=price, link=link)
def wl(i, plant, email='dana@example.com', customer='Dana Smith', req=-10, **kw):
    r = dict(request_id=i, customer=customer, email=email, plant=plant, requested_date=day(req), notified='', notified_date='', opt_out=''); r.update(kw); return r
FIG, MON, PHI = st('Fiddle Leaf Fig', 5, '39.00', 'https://shop.example/fig'), st('Monstera deliciosa', 3, '28.00'), st('Philodendron Pink Princess', 0, '65.00')
T = []
SEND = 'Send email'; MARK = 'Mark notified'; LOGN = 'Log notification'
def t(title, stock, wait, expect=(), notexpect=(), contains=(), counts=None, cfg=None):
    T.append(dict(file='back-in-stock-waitlist.json', title=title, sample={}, query={}, cfgset=cfg or {}, mocks={'Read Stock': stock, 'Read Waitlist': wait}, expect=list(expect), notexpect=list(notexpect), contains=[list(c) for c in contains], counts=counts or {}, trigger='cron'))
t('plant back in stock: one email, request marked notified and logged', [FIG, PHI], [wl('W1', 'Fiddle Leaf Fig')], expect=[SEND, MARK, LOGN], counts={SEND: 1, MARK: 1},
  contains=[(SEND, 'Fiddle Leaf Fig is back in stock at Your Plant Shop'), (SEND, 'Hi Dana'), (SEND, '$39.00'), (SEND, 'https://shop.example/fig'), (SEND, 'reply STOP'), (MARK, 'W1'), (MARK, day(0)), (LOGN, 'dana@example.com')])
t('plant still out of stock (qty 0): nobody emailed', [FIG, PHI], [wl('W2', 'Philodendron Pink Princess')], notexpect=[SEND, MARK])
t('already notified: not emailed again', [FIG], [wl('W3', 'Fiddle Leaf Fig', notified='yes', notified_date=day(-3))], notexpect=[SEND])
t('opt-out values (yes, STOP, y) all respected', [FIG], [wl('W4', 'Fiddle Leaf Fig', opt_out='yes'), wl('W5', 'Fiddle Leaf Fig', email='b@example.com', opt_out='STOP'), wl('W6', 'Fiddle Leaf Fig', email='c@example.com', opt_out='Y')], notexpect=[SEND])
t('opt-out on any row of a customer stops all their notes', [FIG, MON], [wl('W7', 'Fiddle Leaf Fig'), wl('W8', 'Monstera deliciosa', opt_out='yes')], notexpect=[SEND])
t('one customer waiting for two plants gets ONE email listing both', [FIG, MON], [wl('W9', 'Fiddle Leaf Fig'), wl('W10', 'monstera  DELICIOSA ')], counts={SEND: 1, MARK: 2},
  contains=[(SEND, '2 plants you asked about'), (SEND, 'Fiddle Leaf Fig'), (SEND, 'Monstera deliciosa'), (MARK, 'W9'), (MARK, 'W10')])
t('same customer, email in different case, grouped into one note', [FIG], [wl('W11', 'Fiddle Leaf Fig', email='Dana@Example.com'), wl('W12', 'Fiddle Leaf Fig', email='dana@example.com ')], counts={SEND: 1, MARK: 2})
t('only waiting customers of the restocked plant are emailed', [FIG, PHI], [wl('W13', 'Fiddle Leaf Fig', email='a@example.com', customer='Ann Lee'), wl('W14', 'Philodendron Pink Princess', email='b@example.com', customer='Bo Ray')], counts={SEND: 1}, contains=[(SEND, 'a@example.com')])
t('daily cap of 2: only the 2 longest-waiting customers get a note', [FIG], [wl('W15', 'Fiddle Leaf Fig', email='new@example.com', req=-1), wl('W16', 'Fiddle Leaf Fig', email='old@example.com', req=-30), wl('W17', 'Fiddle Leaf Fig', email='mid@example.com', req=-5)],
  counts={SEND: 2, MARK: 2}, contains=[(SEND, 'old@example.com'), (SEND, 'mid@example.com'), (MARK, 'W16'), (MARK, 'W17')], cfg={'dailyCap': 2})
t('cap counts customers already emailed today', [FIG], [wl('W18', 'Fiddle Leaf Fig', email='x@example.com', notified='yes', notified_date=day(0)), wl('W19', 'Fiddle Leaf Fig', email='y@example.com'), wl('W20', 'Fiddle Leaf Fig', email='z@example.com')], counts={SEND: 1}, cfg={'dailyCap': 2})
t('cap already used up today: nobody more is emailed', [FIG], [wl('W21', 'Fiddle Leaf Fig', email='x@example.com', notified='yes', notified_date=day(0)), wl('W22', 'Fiddle Leaf Fig', email='y@example.com')], notexpect=[SEND], cfg={'dailyCap': 1})
t('notified yesterday does not use up today\'s cap', [FIG], [wl('W23', 'Fiddle Leaf Fig', email='x@example.com', notified='yes', notified_date=day(-1)), wl('W24', 'Fiddle Leaf Fig', email='y@example.com')], counts={SEND: 1}, cfg={'dailyCap': 1})
t('invalid email, blank plant and unknown plant are skipped', [FIG], [wl('W25', 'Fiddle Leaf Fig', email='not-an-email'), wl('W26', ''), wl('W27', 'Rare Unlisted Plant')], notexpect=[SEND, MARK])
t('minimum qty setting: qty 2 with minimum 3 is not "in stock"', [st('Fiddle Leaf Fig', 2)], [wl('W28', 'Fiddle Leaf Fig')], notexpect=[SEND], cfg={'notifyMinQty': 3})
t('minimum qty setting: qty 3 with minimum 3 is emailed', [st('Fiddle Leaf Fig', 3)], [wl('W29', 'Fiddle Leaf Fig')], expect=[SEND], cfg={'notifyMinQty': 3})
t('blank, text or negative qty is not treated as stock', [st('Fiddle Leaf Fig', ''), st('Monstera deliciosa', 'soon'), st('Hoya', -2)], [wl('W30', 'Fiddle Leaf Fig'), wl('W31', 'Monstera deliciosa'), wl('W32', 'Hoya')], notexpect=[SEND])
t('empty waitlist sheet', [FIG], [{}], notexpect=[SEND, MARK])
t('empty stock sheet', [{}], [wl('W33', 'Fiddle Leaf Fig')], notexpect=[SEND])
t('no price or link: email has no empty brackets', [st('Fiddle Leaf Fig', 4)], [wl('W34', 'Fiddle Leaf Fig', customer='')], expect=[SEND], contains=[(SEND, 'Hi there'), (SEND, '- Fiddle Leaf Fig\\n')])
t('first come first served ordering by requested date', [FIG], [wl('W35', 'Fiddle Leaf Fig', email='late@example.com', req=-2), wl('W36', 'Fiddle Leaf Fig', email='early@example.com', req=-20)], counts={SEND: 1}, contains=[(SEND, 'early@example.com')], cfg={'dailyCap': 1})
json.dump(T, open(OUT + '/tests.json', 'w'), indent=1)
print(len(T), 'tests')
