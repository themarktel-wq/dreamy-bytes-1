import json, sys, datetime
OUT = sys.argv[1]; today = datetime.datetime.now(datetime.timezone.utc).date()
def day(n): return (today + datetime.timedelta(days=n)).isoformat()
PROJ = lambda we='': [dict(project_id='P1', client='Acme', project='Portal', warranty_end=we or day(10)), dict(project_id='P2', client='Beta', project='Site', warranty_end=day(-5)), dict(project_id='P3', client='Gamma', project='App', warranty_end=day(0)), dict(project_id='P4', client='Delta', project='CRM', warranty_end=day(-1)), dict(project_id='P5', client='Eps', project='Hub', warranty_end='')]
T = []
def t(title, msg, pid='P1', email='dana@example.com', subject='', cfg=None, projects=None, expect=(), notexpect=(), contains=(), client='Dana Smith'):
    T.append(dict(file='change-request-triage.json', title=title, sample=dict(client_name=client, client_email=email, project_id=pid, subject=subject, message=msg), query={}, cfg=cfg, mocks={'Read Projects': projects or PROJ()}, expect=list(expect), notexpect=list(notexpect), contains=[list(c) for c in contains], trigger='webhook'))
FIX = ['Reply: bug in warranty', 'Log request (fix)']; QUO = ['Reply: estimate', 'Log request (quote)']
t('bug inside warranty: free fix acknowledgement, logged', 'The signup form is broken and the confirmation email is not sending', expect=FIX, notexpect=QUO, contains=[('Reply: bug in warranty', 'at no charge'), ('Reply: bug in warranty', '[DRAFT for dana@example.com]'), ('Log request (fix)', 'fix at no charge')])
t('bug outside warranty: estimate email, not a free fix', 'The signup form is broken', pid='P2', expect=QUO, notexpect=FIX, contains=[('Reply: estimate', 'outside the warranty period')])
t('feature request inside warranty is still quoted', 'Can we add a new report with an export button?', expect=QUO, notexpect=FIX, contains=[('Reply: estimate', 'a change or new feature')])
t('no keywords: defaults to feature with default hours (3h -> 3 to 4)', 'Please look at this', expect=QUO, contains=[('Reply: estimate', '3 to 4 hours'), ('Reply: estimate', '$225.00 to $300.00')])
t('estimate lookup: dashboard = 8h -> 8 to 11 hours at $75', 'We would like a dashboard', expect=QUO, contains=[('Reply: estimate', '8 to 11 hours'), ('Reply: estimate', '$600.00 to $825.00')])
t('estimate lookup adds matches: report 4 + export 3 = 7h', 'add a report and an export', expect=QUO, contains=[('Reply: estimate', '7 to 10 hours')])
t('word boundary: "address" does not trigger the add keyword, "dashboards" does not match dashboard', 'Our address changed', expect=QUO, contains=[('Reply: estimate', '3 to 4 hours')])
t('more bug words than feature words: bug', 'The page is broken, the export fails and it crashed', expect=FIX)
t('tie goes to feature (default)', 'It is broken and we would like a new look', expect=QUO)
t('warranty last day is inclusive', 'It crashed', pid='P3', expect=FIX)
t('warranty ended yesterday', 'It crashed', pid='P4', expect=QUO)
t('unknown project id: treated as outside warranty with a note', 'It crashed', pid='NOPE', expect=QUO, contains=[('Reply: estimate', 'project id not found')])
t('project without a warranty date: outside warranty with a note', 'It crashed', pid='P5', expect=QUO, contains=[('Reply: estimate', 'no valid warranty_end')])
t('invalid client email: draft goes to the owner with a note', 'It crashed', email='not-an-email', expect=FIX, contains=[('Reply: bug in warranty', 'you@yourdomain.com'), ('Reply: bug in warranty', 'client email missing or invalid')])
t('autoReply yes with a valid email: reply goes to the client, no DRAFT prefix', 'It crashed', cfg={'autoReply': 'yes'}, expect=FIX, contains=[('Reply: bug in warranty', 'dana@example.com')], notexpect=[])
t('autoReply yes but invalid email: still a draft to the owner', 'It crashed', email='x', cfg={'autoReply': 'yes'}, expect=FIX, contains=[('Reply: bug in warranty', 'DRAFT reply')])
t('empty message: alert to the owner, nothing logged, no client reply', '   ', expect=['Alert owner'], notexpect=FIX + QUO)
t('custom keyword lists and estimate table', 'zorp needed', cfg={'featureKeywords': 'zorp', 'estimateTable': 'zorp:10', 'hourlyRate': '100'}, expect=QUO, contains=[('Reply: estimate', '10 to 13 hours'), ('Reply: estimate', '$1000.00 to $1300.00')])
t('empty projects sheet', 'It crashed', projects=[{}], expect=QUO)
json.dump(T, open(OUT + '/tests.json', 'w'), indent=1); print(len(T), 'tests')
