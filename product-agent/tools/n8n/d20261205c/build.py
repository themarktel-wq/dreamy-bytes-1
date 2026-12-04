# Change Request Triage (C04): bug vs feature n8n flow. Run: python3 build.py <outdir>  (then node sim.js <outdir>)
import sys, os, json
sys.path.insert(0, '..')
from g import *
import g
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
SH = lambda: {'googleSheetsOAuth2Api': {'id': '', 'name': 'Google Sheets account'}}
CFG = dict(businessName='Your Studio', builderName='Your Name', ownerEmail='you@yourdomain.com', emailFrom='you@yourdomain.com', sheetId='PASTE-YOUR-GOOGLE-SHEET-ID', autoReply='draft',
  bugKeywords="error,broken,not working,doesn't work,does not work,fails,failed,crash,crashes,crashed,broke,bug,wrong,missing,stopped,cannot,can't,won't,not sending,not loading",
  featureKeywords='add,new,can we,could you,would like,wish,feature,change,also,integrate,redesign,improve,update the design',
  estimateTable='report:4,dashboard:8,email:2,integration:6,field:1,page:5,automation:3,export:3,payment:8,login:4', defaultHours='3', hourlyRate='75', highFactor='1.3', currency='$', fixDays='5')
TRIAGE = r"""
const c = $('Config').first().json; const b = $('Webhook').first().json.body || {};
const cur = String(c.currency || '$'); const DAY = 864e5;
const list = s => String(s || '').split(',').map(x => x.trim().toLowerCase()).filter(Boolean);
const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const text = (String(b.subject || '') + ' ' + String(b.message || '')).toLowerCase();
const hit = k => new RegExp('(^|[^a-z0-9])' + esc(k) + '($|[^a-z0-9])').test(text);
const email = String(b.client_email || '').trim();
const validEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
const client = String(b.client_name || '').trim(); const pid = String(b.project_id || '').trim();
const subject = String(b.subject || '').trim() || String(b.message || '').trim().slice(0, 60);
const now = new Date(); const today = Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate()); const todayStr = new Date(today).toISOString().slice(0, 10);
if (!String(b.message || '').trim()) return [{ json: { incomplete: true, today: todayStr, to: c.ownerEmail, subject: 'Incomplete change request received', text: 'A request arrived without a message. From: ' + (client || 'unknown') + ' <' + email + '>, project ' + pid + '.' } }];
const bug = list(c.bugKeywords).filter(hit), feat = list(c.featureKeywords).filter(hit);
const type = bug.length > feat.length ? 'bug' : 'feature';
let hours = 0; const parts = [];
for (const pair of String(c.estimateTable || '').split(',')) { const [k, h] = pair.split(':').map(x => x.trim().toLowerCase()); if (k && Number(h) > 0 && hit(k)) { hours += Number(h); parts.push(k); } }
if (!hours) hours = Number(c.defaultHours) || 3;
const lo = Math.round(hours * 10) / 10, hi = Math.ceil(hours * (Number(c.highFactor) || 1.3));
const rate = Number(c.hourlyRate) || 0;
const projects = $input.all().map(i => i.json).filter(r => r && r.project_id);
const proj = projects.find(r => String(r.project_id).trim() === pid);
let warrantyEnd = null; if (proj) { const m = String(proj.warranty_end || '').trim().match(/^(\d{4})-(\d{2})-(\d{2})/); if (m) warrantyEnd = Date.UTC(+m[1], +m[2] - 1, +m[3]); }
const inWarranty = warrantyEnd !== null && today <= warrantyEnd;
const autoFix = type === 'bug' && inWarranty;
const toClient = String(c.autoReply).toLowerCase() === 'yes' && validEmail;
const first = (client || 'there').split(/\s+/)[0]; const sign = '\n\n' + c.builderName + ', ' + c.businessName;
const money = x => cur + (Math.round(x * 100) / 100).toFixed(2);
let body, subj;
if (autoFix) { subj = 'Re: ' + subject + ' (bug report received)'; body = 'Hi ' + first + ', thanks for reporting this. It looks like a bug and your project is still inside its warranty period (until ' + proj.warranty_end + '), so we will look at it at no charge. We aim to confirm or fix it within ' + c.fixDays + ' business days. If you can, reply with the steps to reproduce it and a screenshot.' + sign; }
else { subj = 'Re: ' + subject + ' (estimate)'; body = 'Hi ' + first + ', thanks for your request. We classed it as ' + (type === 'bug' ? 'a fix that is outside the warranty period' : 'a change or new feature') + '. A first estimate is ' + lo + ' to ' + hi + ' hours, about ' + money(lo * rate) + ' to ' + money(hi * rate) + ' at ' + money(rate) + ' per hour. Reply "approve" and we will schedule it, or tell us what to adjust. This is an estimate, not a fixed quote, until we confirm scope.' + sign; }
const notes = []; if (!proj) notes.push('project id not found in the Projects sheet: treated as outside warranty'); if (proj && warrantyEnd === null) notes.push('project has no valid warranty_end date'); if (!validEmail) notes.push('client email missing or invalid');
const to = toClient ? email : c.ownerEmail;
const subjectOut = (toClient ? '' : '[DRAFT for ' + (validEmail ? email : 'client') + '] ') + subj;
const bodyOut = (toClient ? '' : 'DRAFT reply: review, then send it yourself.' + (notes.length ? ' Notes: ' + notes.join('; ') + '.' : '') + '\n\n---\n') + body;
return [{ json: { incomplete: false, autoFix, type, in_warranty: inWarranty, bug_hits: bug.join('|'), feature_hits: feat.join('|'), est_parts: parts.join('+'), hours_low: lo, hours_high: hi, quote_low: lo * rate, quote_high: hi * rate, to, subject: subjectOut, text: bodyOut, client, client_email: email, project_id: pid, request: subject, today: todayStr, notes: notes.join('; ') } }];
"""
def append(name, tab, cols):
    return N(name, 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'append', 'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'}, 'sheetName': {'__rl': True, 'value': tab, 'mode': 'name'},
      'columns': {'mappingMode': 'defineBelow', 'value': {k: '={{ ' + v + ' }}' for k, v in cols.items()}, 'matchingColumns': [], 'schema': []}, 'options': {}}, SH())
LOGCOLS = {'date': '$json.today', 'client': '$json.client', 'project_id': '$json.project_id', 'request': '$json.request', 'type': '$json.type', 'in_warranty': '$json.in_warranty', 'hours_low': '$json.hours_low', 'hours_high': '$json.hours_high', 'action': "$json.autoFix ? 'fix at no charge' : 'estimate sent'", 'notes': '$json.notes'}
READ = N('Read Projects', 'n8n-nodes-base.googleSheets', 4.5, {'resource': 'sheet', 'operation': 'read', 'documentId': {'__rl': True, 'value': "={{ $('Config').first().json.sheetId }}", 'mode': 'id'}, 'sheetName': {'__rl': True, 'value': 'Projects', 'mode': 'name'}, 'options': {}}, SH())
SETUP = ['Create a Google Sheet with two tabs: Projects (header: project_id, client, project, warranty_end) and Requests (header: date, client, project_id, request, type, in_warranty, hours_low, hours_high, action, notes). Samples are in sample/. Put the sheet ID in the Config node (sheetId). warranty_end is YYYY-MM-DD, the last day of free bug fixes.',
  'In Config set your name, studio, ownerEmail and emailFrom. Edit bugKeywords, featureKeywords (comma separated) and estimateTable (keyword:hours pairs, hours are added together; unmatched requests use defaultHours), hourlyRate and highFactor.',
  'autoReply is "draft" by default: every reply is emailed to YOU as a draft to review. Set it to "yes" only when you trust the rules: replies then go straight to the client.',
  'Attach credentials on nodes with a warning icon: Google Sheets OAuth2 and your SMTP account.',
  'Copy the Production URL of the Webhook node into your request form (Tally, Typeform, Softr, Airtable automation, Zapier...) as a POST with JSON fields client_name, client_email, project_id, subject, message. Test with the sample payload in sample/request-sample.json before going live.']
A('01', 'triage', 'Change Request Triage: bug or feature, estimate and reply', 'Freelancing',
  'A client request arrives by webhook. Keyword rules label it bug or feature (default feature), an hours estimate is looked up, the project warranty window is checked, and the right reply is drafted: a free-fix acknowledgement for a bug inside warranty, otherwise an estimate. Every request is logged to a sheet.',
  ('webhook', 'change-request'),
  [cfg(**CFG), READ, code('Triage', TRIAGE),
   iff('$json.incomplete', [mail('Alert owner', '$json.to', '$json.subject', '$json.text')],
     [iff('$json.autoFix', [mail('Reply: bug in warranty', '$json.to', '$json.subject', '$json.text'), append('Log request (fix)', 'Requests', LOGCOLS)],
       [mail('Reply: estimate', '$json.to', '$json.subject', '$json.text'), append('Log request (quote)', 'Requests', LOGCOLS)])])], {}, SETUP)
os.makedirs(os.path.join(OUT, 'workflows'), exist_ok=True)
for a in g.AUTOS:
    wf = g.build(a)
    for n in wf['nodes']:
        if n['type'] == 'n8n-nodes-base.googleSheets' and n['parameters'].get('operation') == 'read': n['alwaysOutputData'] = True
        if n['type'] == 'n8n-nodes-base.webhook': n['parameters'].update({'httpMethod': 'POST', 'responseMode': 'onReceived'})
    json.dump(wf, open(os.path.join(OUT, 'workflows', 'change-request-triage.json'), 'w'), indent=1, ensure_ascii=False)
print('built')
