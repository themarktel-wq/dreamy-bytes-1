from g import *
import datetime
S = SETUP_STD
CLASSIFY = open('classify.js').read()
t = datetime.date.today()
def d(off): return (t + datetime.timedelta(days=off)).isoformat()
def rw(client, sup, conf, end, exp, rec, pay, status='booked', notes=''):
    return {'client': client, 'supplier': sup, 'confirmation': conf, 'travel_start': d(end - 7), 'travel_end': d(end), 'booking_value': round(exp * 10, 2), 'commission_pct': 10, 'expected_commission': exp, 'status': status, 'expected_pay_date': d(pay), 'received': rec, 'received_date': d(pay + 3) if rec else '', 'outstanding': round(exp - rec, 2), 'days_overdue': 0, 'shortfall': 0, 'notes': notes}
MOCK = {'Read commissions': [rw('Sample Client A', 'Sample Hotels', 'CONF-1001', -40, 120, 0, -10), rw('Sample Client B', 'Sample Hotels', 'CONF-1002', -35, 200, 150, -5), rw('Sample Client C', 'Sample Cruises', 'CONF-2001', -20, 300, 0, -3), rw('Sample Client D', 'Sample Tours', 'CONF-3001', 30, 80, 0, 40), rw('Sample Client E', 'Sample Hotels', 'CONF-1003', -60, 90, 90, -30, 'paid'), rw('Sample Client F', 'Unlisted Supplier', 'CONF-4001', -50, 75, 0, -20)],
        'Read chase log': [{'logged_at': d(-3), 'supplier': 'Sample Cruises', 'confirmation': 'CONF-2001', 'client': 'Sample Client C', 'outstanding': 300, 'attempt_no': 1, 'next_follow_up': d(4)}],
        'Read suppliers': [{'supplier': 'Sample Hotels', 'email': 'commissions@sample-hotels.example', 'contact': 'Sample Accounts'}, {'supplier': 'Sample Cruises', 'email': 'ar@sample-cruises.example', 'contact': ''}, {'supplier': 'Sample Tours', 'email': 'pay@sample-tours.example', 'contact': ''}]}
A('01', 'commission-chaser', 'Commission Chaser: supplier follow-up drafts', 'Travel advisors', 'Every morning scans your commission sheet (same columns as the CommissionTrail CSV) for overdue or short-paid commissions, groups them by supplier and creates one Gmail DRAFT per supplier (it never sends). Each attempt is logged in a Chase Log tab so follow-ups are spaced out, and you get a summary email.',
 cron(8, 30), [cfg(ownerEmail='you@yourdomain.com', yourName='Your Name', businessName='Your Agency', currencySymbol='$', graceDays='2', followUpDays='7', shortTolerance='1', defaultLagDays='45', digestWeekday='1', testToday=''),
  sheet_read('Read commissions', 'Commissions'), sheet_read('Read chase log', 'Chase Log'), sheet_read('Read suppliers', 'Suppliers'), code('Classify', CLASSIFY),
  iff('!$json.none', [iff("$json.kind === 'draft'", [N('Create Gmail draft', 'n8n-nodes-base.gmail', 2.1, {'resource': 'draft', 'operation': 'create', 'subject': '={{ $json.subject }}', 'message': '={{ $json.body }}', 'emailType': 'text', 'options': {'toList': '={{ [$json.to] }}'}}, {'gmailOAuth2': {'id': '', 'name': 'Gmail account'}}),
    code('Row: chase log', "return $input.all().flatMap(i => i.json.logRows.map(r => ({ json: r })));"), sheet_append('Append chase log', 'Chase Log')],
   [mail('Email summary to owner', '$json.to', '$json.subject', '$json.body')])])],
 {}, ['Commissions tab: paste the CommissionTrail CSV export (columns client, supplier, confirmation, travel_start, travel_end, booking_value, commission_pct, expected_commission, status, expected_pay_date, received, received_date, outstanding, days_overdue, shortfall, notes).', 'Suppliers tab: supplier, email, contact (supplier name must match the Commissions tab). Chase Log tab: logged_at, supplier, confirmation, client, outstanding, attempt_no, next_follow_up, note.'] + S[1:], MOCK, ['Create Gmail draft', 'Append chase log', 'Email summary to owner'])
