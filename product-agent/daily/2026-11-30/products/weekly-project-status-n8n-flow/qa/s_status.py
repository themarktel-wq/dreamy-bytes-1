from g import *
import datetime
S = SETUP_STD
CLASSIFY = open('classify.js').read()
t = datetime.date.today()
def d(off): return (t + datetime.timedelta(days=off)).isoformat()
def o(project, item, vendor, status, eta='', ordered='', lead='', tracking=''):
    return {'project': project, 'client': 'Sample Client', 'item': item, 'vendor': vendor, 'po': 'PO-1', 'status': status, 'ordered': ordered, 'lead_weeks': lead, 'eta': eta, 'state': '', 'days_late': '', 'tracking': tracking, 'total': 1000, 'deposit': 0, 'deposit_paid': 'no', 'balance_paid': 'no', 'outstanding': 0}
MOCK = {'Read orders': [o('Sample Living Room', 'Sofa', 'Sample Furniture Co', 'ordered', d(21)), o('Sample Living Room', 'Rug', 'Sample Rugs', 'shipped', d(5), tracking='TRK123'), o('Sample Living Room', 'Floor lamp', 'Sample Lighting', 'ordered', d(-6)), o('Sample Living Room', 'Side table', 'Sample Furniture Co', 'received'), o('Sample Living Room', 'Curtains', 'Sample Textiles', 'ordered'), o('Sample Living Room', 'Art', 'Sample Gallery', 'planned'), o('Sample Living Room', 'Old chair', 'Sample', 'cancelled', d(2)),
        o('Sample Kitchen', 'Pendant lights', 'Sample Lighting', 'received'), o('Sample Kitchen', 'Stools', 'Sample Furniture Co', 'received'), o('Sample Office', 'Desk', 'Sample Furniture Co', 'ordered', ordered=d(-14), lead=4)],
        'Read projects': [{'project': 'Sample Living Room', 'client': 'Sample Client A', 'client_email': 'client.a@example.com', 'contact_name': 'Sample'}, {'project': 'Sample Kitchen', 'client': 'Sample Client B', 'client_email': 'client.b@example.com', 'contact_name': ''}],
        'Read status log': []}
A('01', 'weekly-project-status', 'Weekly project status drafts', 'Interior designers', 'Every Monday reads your order sheet (same columns as the Procurement Tracker CSV), groups the orders by project and creates one Gmail DRAFT per project: what has arrived, what is on the way, what is running late, and what is waiting for a date. It never sends. You also get a summary of late items to chase with vendors.',
 weekly(1, 8), [cfg(ownerEmail='you@yourdomain.com', yourName='Your Name', skipUnchanged='no', testToday=''),
  sheet_read('Read orders', 'Orders'), sheet_read('Read projects', 'Projects'), sheet_read('Read status log', 'Status Log'), code('Classify', CLASSIFY),
  iff('!$json.none', [iff("$json.kind === 'draft'", [N('Create Gmail draft', 'n8n-nodes-base.gmail', 2.1, {'resource': 'draft', 'operation': 'create', 'subject': '={{ $json.subject }}', 'message': '={{ $json.body }}', 'emailType': 'text', 'options': {'toList': '={{ $json.to ? [$json.to] : [] }}'}}, {'gmailOAuth2': {'id': '', 'name': 'Gmail account'}}),
    code('Row: status log', "return $input.all().map(i => ({ json: i.json.logRow }));"), sheet_append('Append status log', 'Status Log')],
   [mail('Email summary to owner', '$json.to', '$json.subject', '$json.body')])])],
 {}, ['Orders tab: paste the Procurement Tracker CSV export (project, client, item, vendor, po, status, ordered, lead_weeks, eta, state, days_late, tracking, total, deposit, deposit_paid, balance_paid, outstanding). Status words used: planned, ordered, shipped, received, cancelled.', 'Projects tab: project, client, client_email, contact_name (project name must match the Orders tab). Status Log tab: logged_at, project, client, open_items, late_items, signature.'] + S[1:], MOCK, ['Create Gmail draft', 'Append status log', 'Email summary to owner'])
