import json, sys, datetime
OUT = sys.argv[1]; N = json.load(open('names.json'))
today = datetime.datetime.now(datetime.timezone.utc).date(); tds = today.isoformat()
due = lambda off: (today - datetime.timedelta(days=off)).isoformat()   # off = days past due (negative = future)
def row(i, past, **kw):
    r = dict(invoice_id=i, client='Dana Smith', email='dana@example.com', amount=1250, due_date=due(past), status='unpaid', reminder_stage=0, last_reminder='', reminder_log='', invoice_ref='INV-' + i); r.update(kw); return r
T = []
def t(slug, title, rows, expect=(), notexpect=(), contains=()):
    T.append(dict(file=N[slug], title=title, sample={}, query={}, mocks={'Read Invoices': rows}, expect=list(expect), notexpect=list(notexpect), contains=[list(c) for c in contains], trigger='x'))
D = 'daily-reminders'
t(D, 'due in 3 days: friendly heads-up drafted in Gmail (default mode)', [row('A1', -3)], ['Create Gmail draft', 'Mark drafted'], ['Send reminder'], [('Create Gmail draft', 'is due on'), ('Create Gmail draft', '$1250.00'), ('Create Gmail draft', 'friendly heads-up'), ('Mark drafted', '"reminder_stage":1'), ('Mark drafted', 'heads-up')])
t(D, 'due in 4 days: too early', [row('A2', -4)], notexpect=['Create Gmail draft', 'Send reminder'])
t(D, 'due today: due-today note (stage 2)', [row('A3', 0, reminder_stage=1)], ['Create Gmail draft'], [], [('Create Gmail draft', 'ignore this note'), ('Mark drafted', '"reminder_stage":2')])
t(D, '7 days overdue: firmer note (stage 3)', [row('A4', 7, reminder_stage=2)], ['Create Gmail draft'], [], [('Create Gmail draft', '7 days overdue'), ('Create Gmail draft', 'Overdue: invoice INV-A4'), ('Mark drafted', '"reminder_stage":3')])
t(D, '14 days overdue: final reminder (stage 4)', [row('A5', 14, reminder_stage=3)], ['Create Gmail draft'], [], [('Create Gmail draft', 'Final reminder'), ('Mark drafted', '"reminder_stage":4')])
t(D, 'all four stages sent: nothing more', [row('A6', 40, reminder_stage=4)], notexpect=['Create Gmail draft', 'Send reminder'])
t(D, 'catch-up: 20 days overdue with no reminders sends the final tone once, not four emails', [row('A7', 20)], ['Create Gmail draft'], [], [('Create Gmail draft', 'Final reminder'), ('Mark drafted', '"reminder_stage":4')])
t(D, 'between stages: 3 days overdue after the due-day note waits for +7', [row('A8', 3, reminder_stage=2)], notexpect=['Create Gmail draft'])
t(D, 'paid, disputed and unknown statuses never get reminders', [row('A9', 20, status='paid'), row('A10', 20, status='disputed'), row('A11', 20, status='Paid ')], notexpect=['Create Gmail draft', 'Send reminder'])
t(D, 'no duplicate on the same day', [row('A12', 7, reminder_stage=2, last_reminder=tds)], notexpect=['Create Gmail draft'])
t(D, 'bad due date and missing email are skipped', [row('A13', 10, due_date='soon'), row('A14', 10, email='')], notexpect=['Create Gmail draft'])
t(D, 'two invoices', [row('A15', 7, reminder_stage=2), row('A16', 7, reminder_stage=2, client='Lee Park', email='lee@example.com', amount=300.5)], ['Create Gmail draft'], [], [('Create Gmail draft', 'Lee'), ('Create Gmail draft', '$300.50'), ('Create Gmail draft', 'Dana')])
t(D, 'empty sheet', [{}], notexpect=['Create Gmail draft'])
W = 'weekly-summary'
t(W, 'summary: totals and ageing buckets, largest overdue first, paid excluded', [row('W1', -10, amount=1000), row('W2', 5, amount=500), row('W3', 20, amount=2000, client='Lee Park'), row('W4', 45, amount=800), row('W5', 50, amount=9999, status='paid')], ['Email summary'], [], [('Email summary', 'Outstanding: $4300.00 across 4 invoices'), ('Email summary', 'Not yet due: $1000.00 (1)'), ('Email summary', 'Overdue 1-14 days: $500.00 (1)'), ('Email summary', 'Overdue 15-30 days: $2000.00 (1)'), ('Email summary', 'Overdue 31+ days: $800.00 (1)'), ('Email summary', 'Lee Park INV-W3: $2000.00, 20 days overdue')])
t(W, 'nothing outstanding: no email', [row('W6', 5, status='paid')], notexpect=['Email summary'])
json.dump(T, open(OUT + '/tests.json', 'w'), indent=1); print(len(T), 'tests')
