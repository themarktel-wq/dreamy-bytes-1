import json, sys, datetime
OUT = sys.argv[1]; N = json.load(open('names.json'))
now = datetime.datetime.now(datetime.timezone.utc)
def row(i, hrs, **kw):
    t = now + datetime.timedelta(hours=hrs)
    r = dict(interview_id=i, candidate='Dana Smith', phone='+15551230001', email='dana@example.com', role='Account Manager', company='Acme', date=t.strftime('%Y-%m-%d'), time=t.strftime('%H:%M'), status='scheduled', confirm48_sent='', confirm4_sent='', checkin_sent='', noreply_flag='', reply=''); r.update(kw); return r
T = []
def t(slug, title, rows, sample=None, query=None, expect=(), notexpect=(), contains=()):
    T.append(dict(file=N[slug], title=title, sample=sample or {}, query=query or {}, mocks={'Read Interviews': rows}, expect=list(expect), notexpect=list(notexpect), contains=[list(c) for c in contains], trigger='x'))
M = 'timed-messages'
t(M, '40 hours before: confirmation with links and prep', [row('I1', 40)], expect=['Send email', 'Mark sent (email)'], notexpect=['Alert recruiter', 'Send SMS'], contains=[('Send email', 'Please confirm your interview'), ('Send email', 'candidate-reply?id=I1&a=yes'), ('Send email', 'a=no'), ('Send email', 'arrive or log in 5 minutes early'), ('Send email', 'Account Manager at Acme'), ('Mark sent (email)', '"confirm48_sent":"yes"')])
t(M, '60 hours before: too early', [row('I2', 60)], notexpect=['Send email', 'Alert recruiter'])
t(M, 'already confirmed 48h message not repeated', [row('I3', 40, confirm48_sent='yes')], notexpect=['Send email'])
t(M, 'no reply 20 hours before: recruiter alert, no message to the candidate', [row('I4', 20, confirm48_sent='yes')], expect=['Alert recruiter', 'Mark flag (owner)'], notexpect=['Send email', 'Send SMS'], contains=[('Alert recruiter', 'has not confirmed'), ('Mark flag (owner)', '"noreply_flag":"yes"')])
t(M, 'no reply alert only once', [row('I5', 20, confirm48_sent='yes', noreply_flag='yes')], notexpect=['Alert recruiter', 'Send email'])
t(M, 'confirmed candidate gets no no-reply alert', [row('I6', 20, status='confirmed', confirm48_sent='yes')], notexpect=['Alert recruiter', 'Send email'])
t(M, '3 hours before, not confirmed: second confirmation request', [row('I7', 3, confirm48_sent='yes')], expect=['Send email'], notexpect=['Alert recruiter'], contains=[('Send email', 'is today'), ('Send email', 'Please confirm you are still on'), ('Mark sent (email)', '"confirm4_sent":"yes"')])
t(M, '3 hours before, confirmed: short reminder with prep (no confirm links)', [row('I8', 3, status='confirmed', confirm48_sent='yes')], expect=['Send email'], contains=[('Send email', 'quick reminder'), ('Send email', 'arrive or log in 5 minutes early')])
t(M, '25 hours after: check-in message', [row('I9', -25, status='confirmed', confirm48_sent='yes', confirm4_sent='yes')], expect=['Send email'], contains=[('Send email', 'How did your interview go'), ('Mark sent (email)', '"checkin_sent":"yes"')])
t(M, '10 hours after: too early for the check-in', [row('I10', -10, status='confirmed', confirm4_sent='yes')], notexpect=['Send email'])
t(M, 'check-in only once', [row('I11', -30, status='confirmed', checkin_sent='yes')], notexpect=['Send email'])
t(M, 'declined, cancelled, done and unknown statuses are ignored', [row('I12', 40, status='declined'), row('I13', 3, status='cancelled'), row('I14', -30, status='done'), row('I15', 40, status='')], notexpect=['Send email', 'Alert recruiter'])
t(M, 'bad date and no contact details are skipped', [row('I16', 40, date='tomorrow'), row('I17', 40, email='', phone='')], notexpect=['Send email', 'Send SMS'])
t(M, 'phone-only candidate gets SMS', [row('I18', 40, email='')], expect=['Send SMS', 'Mark sent (sms)'], notexpect=['Send email'], contains=[('Send SMS', '+15551230001')])
t(M, 'empty sheet', [{}], notexpect=['Send email'])
L = 'reply-link'
sch = [row('L1', 30), row('L2', 30, status='declined'), row('L3', 30, status='confirmed')]
t(L, 'YES link confirms and shows a thank-you page', sch, query={'id': 'L1', 'a': 'yes'}, expect=['Mark confirmed (link)', 'Page: confirmed'], notexpect=['Page: invalid', 'Mark declined (link)'], contains=[('Mark confirmed (link)', '"status":"confirmed"'), ('Page: confirmed', 'you are confirmed for')])
t(L, 'NO link declines, emails the recruiter and thanks the candidate', sch, query={'id': 'L1', 'a': 'no'}, expect=['Mark declined (link)', 'Candidate cannot attend', 'Page: declined'], notexpect=['Mark confirmed (link)'], contains=[('Mark declined (link)', '"status":"declined"'), ('Candidate cannot attend', 'Time to reschedule')])
t(L, 'link for a declined interview is rejected', sch, query={'id': 'L2', 'a': 'yes'}, expect=['Page: invalid'], notexpect=['Mark confirmed (link)'], contains=[('Page: invalid', 'can no longer be changed')])
t(L, 'unknown id and bad answer are rejected', sch, query={'id': 'ZZ', 'a': 'yes'}, expect=['Page: invalid'], notexpect=['Mark confirmed (link)'], contains=[('Page: invalid', 'not valid')])
t(L, 'bad answer value is rejected', sch, query={'id': 'L1', 'a': 'maybe'}, expect=['Page: invalid'], notexpect=['Mark confirmed (link)', 'Mark declined (link)'])
S = 'sms-reply'
ph = [row('S1', 30, phone='+1 (555) 123-0001'), row('S2', 100, phone='+15559990000')]
t(S, 'YES by SMS confirms', ph, sample={'From': '+15551230001', 'Body': ' yes '}, expect=['Mark confirmed (sms)', 'Thank you SMS'], notexpect=['Mark declined (sms)'], contains=[('Mark confirmed (sms)', '"status":"confirmed"')])
t(S, 'NO by SMS declines and emails the recruiter', ph, sample={'From': '+15551230001', 'Body': "Can't make it"}, expect=['Mark declined (sms)', 'Candidate declined by SMS'], notexpect=['Mark confirmed (sms)'])
t(S, 'other text forwarded to the recruiter', ph, sample={'From': '+15551230001', 'Body': 'Can we move to Friday?'}, expect=['Forward reply'], notexpect=['Mark confirmed (sms)', 'Mark declined (sms)'], contains=[('Forward reply', 'Can we move to Friday?')])
t(S, 'unknown number', ph, sample={'From': '+15550001111', 'Body': 'YES'}, expect=['Unmatched reply'], notexpect=['Mark confirmed (sms)'])
json.dump(T, open(OUT + '/tests.json', 'w'), indent=1); print(len(T), 'tests')
