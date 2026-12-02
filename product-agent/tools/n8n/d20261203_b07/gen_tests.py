import json, sys, datetime
OUT = sys.argv[1]; N = json.load(open(OUT + '/names.json'))
today = datetime.datetime.utcnow().date()
ago = lambda d: (today - datetime.timedelta(days=d)).isoformat()
def row(i, credits, **kw):
    r = dict(client_id=i, client='Dana Smith', dog='Biscuit', email='dana@example.com', phone='+15551230001', credits_left=credits, pack_size=10, payment_link='https://pay.example.com/walks10', last_nudged='', final_sent='', last_walk=''); r.update(kw); return r
T = []
def t(slug, title, rows, sample=None, expect=(), notexpect=(), contains=()):
    T.append(dict(file=N[slug], title=title, sample=sample or {}, query={}, mocks={'Read Credits': rows}, expect=list(expect), notexpect=list(notexpect), contains=[list(c) for c in contains], trigger='x'))
W = 'walk-completed'
t(W, 'walk with 6 credits: decrement only, no message', [row('C1', 6)], {'client_id': 'C1'}, expect=['Update credits'], notexpect=['Email nudge 1', 'Email final note 1'], contains=[('Update credits', '"credits_left":5')])
t(W, 'walk with 3 credits -> 2: nudge with payment link and the new count', [row('C1', 3)], {'client_id': 'C1'}, expect=['Email nudge 1', 'Mark nudged 1'], notexpect=['Update credits', 'Email final note 1'], contains=[('Email nudge 1', 'has 2 walk(s) left'), ('Email nudge 1', 'https://pay.example.com/walks10'), ('Email nudge 1', 'Hi Dana'), ('Email nudge 1', 'Biscuit'), ('Mark nudged 1', '"credits_left":1'.replace('1', '2')), ('Mark nudged 1', '"last_nudged":"%s"' % today.isoformat())])
t(W, 'already nudged 3 days ago: no second nudge, credits still counted', [row('C1', 2, last_nudged=ago(3))], {'client_id': 'C1'}, expect=['Update credits'], notexpect=['Email nudge 1'], contains=[('Update credits', '"credits_left":1')])
t(W, 'nudged 8 days ago: nudges again', [row('C1', 2, last_nudged=ago(8))], {'client_id': 'C1'}, expect=['Email nudge 1'], contains=[('Email nudge 1', 'has 1 walk(s) left')])
t(W, 'nudged exactly 7 days ago: nudges again (boundary)', [row('C1', 2, last_nudged=ago(7))], {'client_id': 'C1'}, expect=['Email nudge 1'])
t(W, 'last credit used: final note to client and alert to owner', [row('C1', 1, last_nudged=ago(2))], {'client_id': 'C1'}, expect=['Email final note 1', 'Alert owner: pack used up 1', 'Mark final 1'], notexpect=['Email nudge 1', 'Update credits'], contains=[('Email final note 1', 'used up'), ('Email final note 1', 'https://pay.example.com/walks10'), ('Mark final 1', '"final_sent":"yes"'), ('Mark final 1', '"credits_left":0')])
t(W, 'walk with 0 credits: unpaid-walk alert, credits stay 0, no client message', [row('C1', 0, final_sent='yes')], {'client_id': 'C1'}, expect=['Alert owner: check credits'], notexpect=['Email nudge 1', 'Email final note 1', 'Update credits'], contains=[('Alert owner: check credits', 'Unpaid walk')])
t(W, 'find client by email (case-insensitive)', [row('C1', 6, email='Dana@Example.com')], {'email': 'DANA@example.com'}, expect=['Update credits'], notexpect=['Alert owner: unknown client'])
t(W, 'unknown client alerts the owner', [row('C1', 6)], {'client_id': 'C9'}, expect=['Alert owner: unknown client'], notexpect=['Update credits'], contains=[('Alert owner: unknown client', 'C9')])
t(W, 'empty request body alerts the owner', [row('C1', 6)], {}, expect=['Alert owner: unknown client'], notexpect=['Update credits'])
t(W, 'credits text is not a number: owner told, nothing changed', [row('C1', 'ten')], {'client_id': 'C1'}, expect=['Alert owner: check credits'], notexpect=['Update credits', 'Email nudge 1'], contains=[('Alert owner: check credits', 'not a number')])
t(W, 'credits typed as text "3" still works', [row('C1', '3')], {'client_id': 'C1'}, expect=['Email nudge 1'])
t(W, 'no email on file: owner alerted instead of an empty email', [row('C1', 3, email='')], {'client_id': 'C1'}, expect=['Alert owner (no email) 1', 'Mark nudged (owner) 1'], notexpect=['Email nudge 1'], contains=[('Alert owner (no email) 1', 'no email on file')])
t(W, 'two clients share a first name: only the matching client changes', [row('C1', 6), row('C2', 6, client='Dana Lee', email='lee@example.com')], {'client_id': 'C2'}, expect=['Update credits'], contains=[('Update credits', '"client_id":"C2"')])
D = 'daily-nudge'
t(D, 'low credits, never nudged: nudge', [row('C1', 2)], expect=['Email nudge 2', 'Mark nudged 2'], contains=[('Email nudge 2', 'has 2 walk(s) left'), ('Mark nudged 2', '"last_nudged":"%s"' % today.isoformat())])
t(D, 'low credits but nudged 2 days ago: nothing', [row('C1', 2, last_nudged=ago(2))], notexpect=['Email nudge 2', 'Email final note 2', 'Reset flags after top-up'])
t(D, 'healthy client: nothing', [row('C1', 8)], notexpect=['Email nudge 2', 'Email final note 2', 'Reset flags after top-up'])
t(D, 'zero credits, no final yet: final note and owner alert', [row('C1', 0)], expect=['Email final note 2', 'Alert owner: pack used up 2', 'Mark final 2'], contains=[('Mark final 2', '"final_sent":"yes"')])
t(D, 'zero credits, final already sent: nothing (no daily spam)', [row('C1', 0, final_sent='yes', last_nudged=ago(1))], notexpect=['Email final note 2', 'Email nudge 2'])
t(D, 'owner added credits after a nudge: flags reset', [row('C1', 10, last_nudged=ago(5), final_sent='yes')], expect=['Reset flags after top-up'], notexpect=['Email nudge 2', 'Email final note 2'], contains=[('Reset flags after top-up', '"last_nudged":""'), ('Reset flags after top-up', '"final_sent":""'), ('Reset flags after top-up', '"credits_left":10')])
t(D, 'several clients, each handled by its own rule', [row('C1', 2), row('C2', 0, client='Lee Wong', email='lee@example.com'), row('C3', 9), row('C4', 1, last_nudged=ago(1))], expect=['Email nudge 2', 'Email final note 2'], contains=[('Email nudge 2', 'Hi Dana'), ('Email final note 2', 'Hi Lee'), ('Mark final 2', '"client_id":"C2"'), ('Mark nudged 2', '"client_id":"C1"')])
t(D, 'no email on file: owner alert for a low-credit client', [row('C1', 1, email='')], expect=['Alert owner (no email) 2'], notexpect=['Email nudge 2'])
t(D, 'missing payment link still sends but flags owner on final', [row('C1', 0, payment_link='')], expect=['Alert owner: pack used up 2'], contains=[('Alert owner: pack used up 2', 'no valid payment_link')])
t(D, 'rows with blank client_id or non-numeric credits are skipped', [row('', 1), row('C1', 'n/a'), {}], notexpect=['Email nudge 2', 'Email final note 2', 'Reset flags after top-up'])
t(D, 'empty sheet', [{}], notexpect=['Email nudge 2'])
t(D, 'custom threshold: nudgeAt=2 default leaves 3 credits alone', [row('C1', 3)], notexpect=['Email nudge 2'])
json.dump(T, open(OUT + '/tests.json', 'w'), indent=1); print(len(T), 'tests')
