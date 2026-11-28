import json, sys, datetime
OUT = sys.argv[1]; N = json.load(open('names.json'))
today = datetime.datetime.now(datetime.timezone.utc).date(); ago = lambda n: (today - datetime.timedelta(days=n)).isoformat(); tds = today.isoformat()
def row(i, age, **kw):
    r = dict(ticket_id=i, customer='Dana Smith', phone='+15551230001', email='dana@example.com', device='iPhone 12', ready_date=ago(age), status='ready', reminders_sent=0, last_reminder='', contact_log=''); r.update(kw); return r
T = []
def t(slug, title, rows, expect=(), notexpect=(), contains=(), extra=None):
    m = {'Read Tickets': rows}; T.append(dict(file=N[slug], title=title, sample={}, query={}, mocks=m, expect=list(expect), notexpect=list(notexpect), contains=[list(c) for c in contains], trigger='x'))
D = 'daily-reminders'
t(D, 'day 1: first reminder by email', [row('T1', 1)], ['Send email', 'Mark sent (email)'], ['Send SMS', 'Alert owner'], [('Send email', 'is ready for collection'), ('Send email', '555-0100'), ('Mark sent (email)', '"reminders_sent":1'), ('Mark sent (email)', '"status":"ready"'), ('Mark sent (email)', 'reminder 1 via email')])
t(D, 'day 0: nothing yet', [row('T2', 0)], notexpect=['Send email', 'Send SMS'])
t(D, 'day 2 after reminder 1: waits for day 3', [row('T3', 2, reminders_sent=1)], notexpect=['Send email'])
t(D, 'day 3 after reminder 1: second reminder', [row('T4', 3, reminders_sent=1)], ['Send email'], [], [('Mark sent (email)', '"reminders_sent":2')])
t(D, 'day 15 with 3 sent: fourth reminder', [row('T5', 15, reminders_sent=3)], ['Send email'], [], [('Mark sent (email)', '"reminders_sent":4')])
t(D, 'day 20 with all 4 sent: quiet until the final notice', [row('T6', 20, reminders_sent=4)], notexpect=['Send email'])
t(D, 'day 31: final notice with owner storage text and abandoned date', [row('T7', 31, reminders_sent=4)], ['Send email'], [], [('Send email', 'Final notice'), ('Send email', 'collect it by ' + (today - datetime.timedelta(days=31) + datetime.timedelta(days=60)).isoformat()), ('Mark sent (email)', '"status":"final-notice-sent"'), ('Mark sent (email)', 'final notice via email')])
t(D, 'workflow was off: day 40 with 0 sent jumps to final notice', [row('T8', 40)], ['Send email'], [], [('Send email', 'Final notice')])
t(D, 'final notice sent, day 45: nothing', [row('T9', 45, status='final-notice-sent', reminders_sent=4)], notexpect=['Send email', 'Alert owner'])
t(D, 'final notice sent, day 61: owner review only, no customer message', [row('T10', 61, status='final-notice-sent', reminders_sent=4, contact_log='x')], ['Alert owner', 'Mark abandoned-review'], ['Send email', 'Send SMS'], [('Alert owner', 'does not dispose of anything'), ('Mark abandoned-review', '"status":"abandoned-review"'), ('Mark abandoned-review', 'x | ' + tds)])
t(D, 'collected, abandoned-review and unknown statuses are ignored', [row('T11', 5, status='collected'), row('T12', 70, status='abandoned-review'), row('T13', 5, status='')], notexpect=['Send email', 'Alert owner'])
t(D, 'no duplicate on the same day', [row('T14', 3, reminders_sent=1, last_reminder=tds)], notexpect=['Send email'])
t(D, 'bad date and no contact details are skipped', [row('T15', 5, ready_date='soon'), row('T16', 5, email='', phone='')], notexpect=['Send email', 'Send SMS'])
t(D, 'phone-only customer gets SMS', [row('T17', 1, email='')], ['Send SMS', 'Mark sent (sms)'], ['Send email'], [('Send SMS', '+15551230001')])
t(D, 'two tickets same action', [row('T18', 1), row('T19', 1, customer='Lee Park', email='lee@example.com')], ['Send email'], [], [('Send email', 'Lee'), ('Send email', 'Dana')])
t(D, 'empty sheet', [{}], notexpect=['Send email', 'Alert owner'])
W = 'weekly-digest'
t(W, 'digest: near the date, waiting count and review list', [row('D1', 50, status='final-notice-sent', reminders_sent=4), row('D2', 10), row('D3', 65, status='abandoned-review', customer='Lee Park', device='Pixel 7')], ['Email digest'], [], [('Email digest', 'Devices waiting for collection: 2'), ('Email digest', 'Dana Smith, iPhone 12 (ticket D1): 50 days waiting'), ('Email digest', 'Lee Park, Pixel 7 (ticket D3)'), ('Email digest', '1 near your date, 1 to review')])
t(W, 'digest sends nothing when nothing needs attention', [row('D4', 10), row('D5', 5, status='collected')], notexpect=['Email digest'])
json.dump(T, open(OUT + '/tests.json', 'w'), indent=1); print(len(T), 'tests')
