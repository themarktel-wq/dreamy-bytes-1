import json, sys
OUT = sys.argv[1]; T = []
F = 'failed-payment-nudge.json'
BODY = dict(event_id='evt_100', subscription_id='sub_100', customer_email='ana@example.com', customer_name='Ana Silva', plan='Monthly Tea Box', amount=29, currency='usd', update_url='https://billing.example.com/update/abc')
R = ['Read Recoveries (1)', 'Read Recoveries (2)', 'Read Recoveries (3)']
E = ['Send email 1', 'Send email 2', 'Send email 3']
def rows(paid_at=None, eid='evt_100'):  # paid_at = 1,2,3: that read returns paid=yes; None: still open
    m = {}
    for i, r in enumerate(R, 1): m[r] = [dict(event_id=eid, subscription_id='sub_100', paid='yes' if paid_at and i >= paid_at else '', status='open')]
    return m
def t(title, body=None, mocks=None, expect=(), notexpect=(), contains=(), waits=None, cfgset=None, **kw):
    T.append(dict(file=F, title=title, sample=dict(BODY, **(body or {})) if body != 'NONE' else {}, query={}, mocks=mocks if mocks is not None else rows(), expect=list(expect), notexpect=list(notexpect), contains=[list(c) for c in contains], waits=waits or {}, cfgset=cfgset or {}, trigger='webhook'))
ALL = ['Store event'] + E + ['Mark final notice sent']
t('unpaid all the way: event stored, three emails, final notice marked', expect=ALL, contains=[('Send email 1', 'ana@example.com'), ('Send email 1', 'Hi Ana'), ('Send email 1', 'https://billing.example.com/update/abc'), ('Send email 1', '29.00 USD'), ('Send email 1', 'Monthly Tea Box'), ('Send email 3', 'will be paused on'), ('Mark final notice sent', 'evt_100')], waits={'Wait (step 1)': 1, 'Wait (step 2)': 2, 'Wait (step 3)': 4})
t('paid before the first email: nothing sent', mocks=rows(1), expect=['Store event'], notexpect=E + ['Mark final notice sent'])
t('paid after email 1: only email 1 sent', mocks=rows(2), expect=['Send email 1'], notexpect=['Send email 2', 'Send email 3', 'Mark final notice sent'])
t('paid after email 2: emails 1 and 2 sent, no final notice', mocks=rows(3), expect=['Send email 1', 'Send email 2'], notexpect=['Send email 3', 'Mark final notice sent'])
t('row not found in the sheet counts as unpaid (emails still go)', mocks={r: [{}] for r in R}, expect=E)
t('paid flag for another event does not stop this one', mocks=rows(1, eid='evt_OTHER'), expect=E)
t('status = paid also stops the sequence', mocks={R[0]: [dict(event_id='evt_100', paid='', status='Paid')], R[1]: [{}], R[2]: [{}]}, expect=['Store event'], notexpect=E)
t('missing email: ignored, nothing stored or sent', body=dict(customer_email=''), notexpect=['Store event'] + E)
t('not a valid email: ignored', body=dict(customer_email='ana at example'), notexpect=['Store event'] + E)
t('update link not https: ignored (no unsafe links in emails)', body=dict(update_url='http://billing.example.com/u'), notexpect=['Store event'] + E)
t('javascript link ignored', body=dict(update_url='javascript:alert(1)'), notexpect=['Store event'] + E)
t('no subscription id: ignored', body=dict(subscription_id=''), notexpect=['Store event'] + E)
t('amount 0 or text: ignored', body=dict(amount='abc'), notexpect=['Store event'] + E)
t('empty body: ignored', body='NONE', notexpect=['Store event'] + E)
t('missing name and plan fall back to friendly defaults', body=dict(customer_name='', plan=''), expect=E, contains=[('Send email 1', 'Hi there'), ('Send email 1', 'for subscription')])
t('line breaks in the name cannot inject mail headers', body=dict(customer_name='Ana\r\nBcc: x@evil.com'), expect=E, contains=[('Send email 1', 'Hi Ana,')])
t('custom days 2, 5, 10 and pause on day 14', cfgset=dict(step1Days=2, step2Days=5, step3Days=10, pauseAfterDays=14), expect=E, waits={'Wait (step 1)': 2, 'Wait (step 2)': 3, 'Wait (step 3)': 5})
T[-1]['file'] = F
t('bad day order (step2 before step1) is rejected with a clear error', cfgset=dict(step1Days=5, step2Days=3), expect=[], notexpect=['Store event'])
T[-1]['expectError'] = 'day numbers must satisfy'
json.dump(T, open(OUT + '/tests.json', 'w'), indent=1); print(len(T), 'tests')
