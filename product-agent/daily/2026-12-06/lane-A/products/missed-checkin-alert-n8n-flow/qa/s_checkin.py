from g import *
import datetime
S = SETUP_STD
CLASSIFY = open('classify.js').read()
t = datetime.date.today()
def d(off): return (t + datetime.timedelta(days=off)).isoformat()
def cl(name, email, active='Y', last='', start=''): return {'name': name, 'email': email, 'active': active, 'last_nudge_date': last, 'start_date': start}
def rs(email, off): return {'timestamp': d(off) + ' 09:30:00', 'client_email': email}
MOCK = {'Read clients': [cl('Sample Ana', 'ana@sample.example'), cl('Sample Ben', 'ben@sample.example'), cl('Sample Cy', 'cy@sample.example', last=d(-2)), cl('Sample Dee', 'dee@sample.example', 'N'), cl('Sample Eli', 'not-an-email')],
        'Read responses': [rs('ben@sample.example', -1), rs('ana@sample.example', -9), rs('cy@sample.example', -20), rs('eli@sample.example', -3)]}
A('01', 'missed-checkin-alert', 'Missed check-in alert: nudge drafts and coach digest', 'Fitness and habit coaches', 'Once a week, at your check-in cut-off, reads your Clients and Responses tabs, finds active clients with no check-in in the last 7 days, counts how many weeks in a row they have been quiet and creates one friendly Gmail DRAFT per quiet client (it never sends). A cooldown stops repeat nudges, each nudge is logged in a Nudge Log tab and Last Nudge is updated. You get a digest email listing who is quiet. The messages contain no health or nutrition content.',
 weekly(1, 9), [cfg(ownerEmail='you@yourdomain.com', coachName='Your Name', businessName='Your Coaching', formLink='', cooldownDays='5', lookbackWeeks='8', testToday=''),
  sheet_read('Read clients', 'Clients'), sheet_read('Read responses', 'Responses'), code('Classify', CLASSIFY),
  iff('!$json.none', [iff("$json.kind === 'draft'", [N('Create Gmail draft', 'n8n-nodes-base.gmail', 2.1, {'resource': 'draft', 'operation': 'create', 'subject': '={{ $json.subject }}', 'message': '={{ $json.body }}', 'emailType': 'text', 'options': {'toList': '={{ [$json.to] }}'}}, {'gmailOAuth2': {'id': '', 'name': 'Gmail account'}}),
    code('Row: last nudge', "return $('Classify').all().filter(i => i.json.kind === 'draft').map(i => ({ json: i.json.updateRow }));"),
    N('Update last nudge', 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'update', 'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'}, 'sheetName': {'__rl': True, 'value': 'Clients', 'mode': 'name'}, 'columns': {'mappingMode': 'autoMapInputData', 'value': {}, 'matchingColumns': ['email'], 'schema': []}, 'options': {}}, {'googleSheetsOAuth2Api': {'id': '', 'name': 'Google Sheets account'}}),
    code('Row: nudge log', "return $('Classify').all().filter(i => i.json.kind === 'draft').map(i => ({ json: i.json.logRow }));"), sheet_append('Append nudge log', 'Nudge Log')],
   [mail('Email digest to coach', '$json.to', '$json.subject', '$json.body')])])],
 {}, ['Clients tab columns: name, email, active (Y/N), last_nudge_date (leave blank), start_date (optional). Responses tab columns: timestamp, client_email (a Google Form linked to the sheet writes the timestamp for you; use ISO dates like 2026-12-01 or US dates like 12/1/2026). Nudge Log tab columns: logged_at, client, email, consecutive_misses, note.', 'The cut-off day and time are set on the Schedule node (default Monday 09:00). The workflow looks at the 7 days ending on the day it runs.'] + S[1:], MOCK, ['Create Gmail draft', 'Row: last nudge', 'Update last nudge', 'Append nudge log', 'Email digest to coach'])
emit()
