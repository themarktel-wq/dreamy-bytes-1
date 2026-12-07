import json, sys, datetime
OUT = sys.argv[1]; today = datetime.datetime.now(datetime.timezone.utc).date()
def day(n): return (today + datetime.timedelta(days=n)).isoformat()
def row(i, due, amt=500, **kw):
    r = dict(payment_id=i, client='Dana Smith', email='dana@example.com', phone='+15550001', trip='Italy 2027', amount=amt, due_date=day(due), paid='', reminders_sent='', last_reminded=''); r.update(kw); return r
T = []
def t(title, rows, expect=(), notexpect=(), contains=(), cfg=None):
    T.append(dict(file='payment-due-reminder.json', title=title, sample={}, query={}, cfg=cfg, mocks={'Read Payments': rows}, expect=list(expect), notexpect=list(notexpect), contains=[list(c) for c in contains], trigger='cron'))
CL = ['Email client reminder', 'Mark reminded']; DG = ['Email overdue list to agent']
t('due in 7 days: stage 7 reminder, sheet updated with only 7 marked', [row('A1', 7)], expect=CL, notexpect=DG, contains=[('Email client reminder', 'in about') if False else ('Email client reminder', 'in 7 days'), ('Email client reminder', '$500.00'), ('Mark reminded', 'A1'), ('Mark reminded', '"reminders_sent":"7"')])
t('due in 8 days: too early', [row('A2', 8)], notexpect=CL + DG)
t('due in 3 days with 7 already sent: stage 3', [row('A3', 3, reminders_sent='7')], expect=CL, contains=[('Email client reminder', 'in 3 days'), ('Mark reminded', '"reminders_sent":"7,3"')])
t('due in 3 days, stage 3 already sent: nothing', [row('A4', 3, reminders_sent='7,3,0')], notexpect=CL)
t('due today: stage 0 says today', [row('A5', 0, reminders_sent='7,3')], expect=CL, contains=[('Mark reminded', '"reminders_sent":"7,3,0"'), ('Email client reminder', 'is due today'), ('Email client reminder', 'due today)')])
t('due tomorrow wording', [row('A6', 1, reminders_sent='7')], expect=CL, contains=[('Email client reminder', 'tomorrow')])
t('missed days: due in 6 days and nothing sent yet gets the 7-day reminder once', [row('A7', 6)], expect=CL, contains=[('Mark reminded', '"reminders_sent":"7"')])
t('missed days: due in 2 days, 7 sent, gets stage 3 and stage 3 is marked', [row('A8', 2, reminders_sent='7')], expect=CL, contains=[('Mark reminded', '"reminders_sent":"7,3"')])
t('paid rows ignored (yes / paid / true)', [row('B1', 3, paid='yes'), row('B2', 3, paid='Paid'), row('B3', 0, paid='TRUE')], notexpect=CL + DG)
t('overdue: digest to the agent, no client email', [row('C1', -5), row('C2', -40, client='Lee Wong', amount=1200)], expect=DG, notexpect=CL, contains=[('Email overdue list to agent', '2 ('), ('Email overdue list to agent', '$1700.00'), ('Email overdue list to agent', '40 days overdue'), ('Email overdue list to agent', 'you@yourdomain.com')])
t('digest lists the most overdue first', [row('C3', -2, client='Zed'), row('C4', -20, client='Amy')], expect=DG, contains=[('Email overdue list to agent', '- Amy')])
t('overdue with invalid email is still listed with a note', [row('C5', -3, email='nope')], expect=DG, notexpect=CL, contains=[('Email overdue list to agent', 'no valid email')])
t('upcoming payment with invalid email: no client email', [row('D1', 3, email='')], notexpect=CL)
t('bad date, zero amount, missing id ignored', [row('E1', 3, due_date='soon'), row('E2', 3, amount=0), dict(client='x', email='x@y.com', due_date=day(3), amount=5)], notexpect=CL + DG)
t('mixed sheet: client reminder and digest in one run', [row('F1', 3), row('F2', -10), row('F3', 20), row('F4', 0, paid='yes')], expect=CL + DG)
t('sendToClients no: only the digest', [row('G1', 3), row('G2', -10)], expect=DG, notexpect=CL, cfg={'sendToClients': 'no'})
t('custom reminderDays 14,2', [row('H1', 14), row('H2', 10, reminders_sent='14')], expect=CL, contains=[('Mark reminded', '14')], cfg={'reminderDays': '14,2'})
t('custom reminderDays: 10 days left, 14 not yet sent -> stage 14', [row('H3', 10)], expect=CL, contains=[('Mark reminded', '14')], cfg={'reminderDays': '14,2'})
t('empty sheet', [{}], notexpect=CL + DG)
json.dump(T, open(OUT + '/tests.json', 'w'), indent=1); print(len(T), 'tests')
