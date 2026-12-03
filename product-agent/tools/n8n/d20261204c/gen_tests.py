import json, sys, datetime
OUT = sys.argv[1]; today = datetime.datetime.now(datetime.timezone.utc).date()
def day(n): return (today - datetime.timedelta(days=n)).isoformat()
def row(i, age, price=40, cost=10, **kw):
    r = dict(item_id=i, item='Wool blazer ' + i, platform='eBay', list_price=price, list_date=day(age), cost=cost, status='listed', last_flagged=''); r.update(kw); return r
T = []
def t(title, rows, expect=(), notexpect=(), contains=(), cfg=None):
    T.append(dict(file='stalestock-weekly-digest.json', title=title, sample={}, query={}, cfg=cfg, mocks={'Read Listings': rows}, expect=list(expect), notexpect=list(notexpect), contains=[list(c) for c in contains], trigger='cron'))
GO = ['Predict markdown', 'Mark flagged', 'Build digest', 'Send digest']
t('35 days: 10% tier, 40.00 -> 36.00 digest and sheet update', [row('A1', 35)], expect=GO, contains=[('Send digest', '$40.00 -> $36.00'), ('Send digest', '(-10%)'), ('Mark flagged', 'A1'), ('Send digest', 'Price drop: Wool blazer A1 is now $36.00')])
t('29 days: below the first tier, nothing', [row('A2', 29)], notexpect=['Mark flagged', 'Send digest'])
t('exactly 30 days: first tier applies', [row('A3', 30)], expect=['Send digest'])
t('65 days: 20% tier, 32.00', [row('A4', 65)], expect=['Send digest'], contains=[('Send digest', '$40.00 -> $32.00')])
t('100 days: 30% tier, 28.00', [row('A5', 100)], expect=['Send digest'], contains=[('Send digest', '$40.00 -> $28.00')])
t('floor: cost 30 + profit 3 = 33.00 beats 28.00', [row('A6', 100, cost=30)], expect=['Send digest'], contains=[('Send digest', '$40.00 -> $33.00'), ('Send digest', 'held at your floor')])
t('no room: cost 39 means floor 42 is above the price', [row('A7', 100, cost=39)], expect=['Send digest'], contains=[('Send digest', 'no room to mark down'), ('Send digest', 'Bundle with another item')])
t('missing cost: markdown applied with a warning', [row('A8', 35, cost='')], expect=['Send digest'], contains=[('Send digest', 'cost missing')])
t('flagged 5 days ago: cooldown blocks it', [row('A9', 65, last_flagged=day(5))], notexpect=['Send digest', 'Mark flagged'])
t('flagged 20 days ago: flagged again', [row('A10', 65, last_flagged=day(20))], expect=['Send digest'])
t('sold, draft and blank-status rows ignored', [row('B1', 65, status='sold'), row('B2', 65, status='draft'), row('B3', 65, status='')], notexpect=['Send digest'])
t('bad date, missing price, zero price ignored', [row('B4', 65, list_date='sometime'), row('B5', 65, list_price=''), row('B6', 65, price=0)], notexpect=['Send digest'])
t('one digest for several items', [row('C1', 35), row('C2', 65), row('C3', 10), row('C4', 100)], expect=GO, contains=[('Send digest', '3 to mark down'), ('Send digest', 'C1'), ('Send digest', 'C2'), ('Send digest', 'C4')])
t('custom tiers 7:5,14:15 and minProfit 0', [row('D1', 8, price=20, cost=5), row('D2', 15, price=20, cost=5)], expect=['Send digest'], contains=[('Send digest', '$20.00 -> $19.00'), ('Send digest', '$20.00 -> $17.00')], cfg={'markdownTiers': '7:5,14:15', 'minProfit': '0'})
t('empty sheet', [{}], notexpect=['Mark flagged', 'Send digest'])
json.dump(T, open(OUT + '/tests.json', 'w'), indent=1); print(len(T), 'tests')
