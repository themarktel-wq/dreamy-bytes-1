from t4 import *
def items_n(n, k): return [n['items'][i % len(n['items'])] for i in range(k)]
CL = lambda n: n['client'].title()
# ---------- invoices, quotes, sales (Pakistan small business) ----------
@reg('invoice-simple', 'xlsx')
def _(n):
    rows = [[i + 1, it, 1 + i % 4, amt(n, i, 500, 12000, 50), None] for i, it in enumerate(items_n(n, 8))]
    return dict(sheet='Invoice', howto=['1. Type your business name and the customer in the first rows of this sheet, or add them above when you print.', '2. List each item or service, quantity and rate; the amount is calculated.', '3. Enter a discount % and a tax % in the yellow cells below the table (leave 0 if not charged). Grand total is calculated.', '4. Save a copy per invoice number. This is a simple billing sheet, not a tax invoice for any authority.'],
        cols=[('No', 'int'), ('Item / service', 'text'), ('Qty', 'int'), ('Rate Rs', 'money'), ('Amount Rs', 'f', '=IF({Item / service}="","",{Qty}*{Rate Rs})', 'money')], rows=rows, blanks=12, widths={'Item / service': 40}, totals={'Amount Rs': 'sum'},
        after=[('Subtotal Rs', '=SUM({Amount Rs})'), ('Discount %', 0), ('Tax %', 0), ('Grand total Rs', '=@0*(1-@1)*(1+@2)'), ('Advance received Rs', 0), ('Balance due Rs', '=@3-@4')])
@reg('quotation-estimate', 'xlsx')
def _(n):
    rows = [[it, 'job', 1 + i % 3, amt(n, i, 1000, 30000, 100), amt(n, i + 4, 200, 6000, 50), None] for i, it in enumerate(items_n(n, 8))]
    return dict(sheet='Quotation', howto=['1. One line per item or service: quantity, rate and material or extra cost.', '2. Line total is calculated; put the validity days and your terms in the yellow cells.', '3. Send as PDF (File > Download). A quotation is an offer, not a contract.'],
        cols=[('Item / service', 'text'), ('Unit', 'text'), ('Qty', 'int'), ('Rate Rs', 'money'), ('Materials / extra Rs', 'money'), ('Line total Rs', 'f', '=IF({Item / service}="","",{Qty}*{Rate Rs}+{Materials / extra Rs})', 'money')], rows=rows, blanks=12, widths={'Item / service': 40}, totals={'Line total Rs': 'sum'},
        after=[('Quote total Rs', '=SUM({Line total Rs})'), ('Advance required %', 0.5), ('Advance Rs', '=@0*@1'), ('Valid for (days)', 7)])
@reg('order-tracker', 'xlsx')
def _(n):
    st = ['New', 'Confirmed', 'Packed', 'Dispatched', 'Delivered', 'Returned']
    rows = [[f'#{1001 + i}', dt(i), nm(n, i), f'0300-4{i}5{i}67{i}', cyc(n['items'], i), 1 + i % 3, amt(n, i, 800, 9000, 50), cyc(['COD', 'Bank transfer', 'JazzCash/Easypaisa'], i), cyc(st, i), None] for i in range(10)]
    return dict(sheet='Orders', howto=['1. One row per order; fill customer and phone.', '2. Update status as the order moves; the Cash to collect column shows COD amounts still outstanding.', '3. Use the Summary sheet for counts and totals.'],
        cols=[('Order', 'text'), ('Date', 'date'), (CL(n), 'text'), ('Phone', 'text'), ('Product / service', 'list', n['items']), ('Qty', 'int'), ('Amount Rs', 'money'), ('Payment', 'list', ['COD', 'Bank transfer', 'JazzCash/Easypaisa']), ('Status', 'list', st), ('Cash to collect Rs', 'f', '=IF({Order}="","",IF(AND({Payment}="COD",{Status}<>"Delivered",{Status}<>"Returned"),{Amount Rs},0))', 'money')],
        rows=rows, blanks=60, totals={'Amount Rs': 'sum', 'Cash to collect Rs': 'sum'}, extra_sheets=[('Summary', [(s, '=COUNTIF({Status},"%s")' % s) for s in st] + [('Total order value Rs', '=SUM({Amount Rs})')])])
@reg('cod-reconciliation', 'xlsx')
def _(n):
    rows = [[f'TRK{5000 + i}', dt(i), nm(n, i), amt(n, i, 1000, 8000, 50), cyc(['Delivered', 'Delivered', 'Returned', 'Delivered', 'In transit'], i), amt(n, i, 1000, 8000, 50) if i % 5 not in (2, 4) else 0, dt(i + 6) if i % 5 not in (2, 4) else None, None] for i in range(10)]
    return dict(sheet='COD', howto=['1. One row per COD parcel with the tracking number.', '2. Enter the amount the courier should collect and the amount actually received from the courier statement.', '3. The Gap column shows what is still missing; the Summary sheet totals it. Compare with your courier settlement weekly.'],
        cols=[('Tracking', 'text'), ('Dispatch date', 'date'), (CL(n), 'text'), ('COD amount Rs', 'money'), ('Courier status', 'list', ['Delivered', 'Returned', 'In transit', 'Lost']), ('Received from courier Rs', 'money'), ('Received on', 'date'), ('Gap Rs', 'f', '=IF({Tracking}="","",IF({Courier status}="Delivered",{COD amount Rs}-{Received from courier Rs},0))', 'money')],
        rows=rows, blanks=60, totals={'COD amount Rs': 'sum', 'Received from courier Rs': 'sum', 'Gap Rs': 'sum'}, extra_sheets=[('Summary', [('Delivered parcels', '=COUNTIF({Courier status},"Delivered")'), ('Returned parcels', '=COUNTIF({Courier status},"Returned")'), ('Return rate', '=IFERROR(COUNTIF({Courier status},"Returned")/COUNTA({Tracking}),0)'), ('Cash still owed by courier Rs', '=SUM({Gap Rs})')])])
@reg('customer-database', 'xlsx')
def _(n):
    rows = [[nm(n, i) + ' ' + cyc(['Khan', 'Ahmed', 'Malik', 'Sheikh', 'Butt'], i), f'0321-9{i}0{i}55{i}', cyc(['Lahore', 'Karachi', 'Islamabad', 'Faisalabad', 'Multan'], i), dt(-120 + i * 9), cyc(n['items'], i), amt(n, i, 1000, 20000, 500), dt(-5 - i * 3), dt(i * 20 - 100), None] for i in range(10)]
    return dict(sheet='Customers', howto=['1. One row per customer; update last order and total spent when they buy again.', '2. Days since last order is calculated; customers silent for 60+ days are marked "Message them".', '3. Filter by city or product to send offers. Ask permission before messaging and keep their details private.'],
        cols=[(CL(n), 'text'), ('Phone', 'text'), ('City', 'text'), ('First order', 'date'), ('Usually buys', 'list', n['items']), ('Total spent Rs', 'money'), ('Last order', 'date'), ('Birthday / date to remember', 'date'), ('Follow-up', 'f', '=IF({%s}="","",IF(TODAY()-{Last order}>60,"Message them","OK"))' % CL(n))],
        rows=rows, blanks=100, totals={'Total spent Rs': 'sum'}, widths={CL(n): 26})
@reg('weekly-sales-summary', 'xlsx')
def _(n):
    rows = [[dt(i), cyc(['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], i), amt(n, i, 4000, 60000, 500), amt(n, i + 3, 1000, 25000, 500), amt(n, i + 7, 200, 5000, 100), None, None] for i in range(10)]
    return dict(sheet='Daily sales', howto=['1. One row per trading day: cash sales, online sales, and the day\'s expenses.', '2. Net for the day is calculated; the Summary sheet shows average, best and worst day.', '3. Compare weeks to see which days you should staff or stock for.'],
        cols=[('Date', 'date'), ('Day', 'text'), ('Cash sales Rs', 'money'), ('Online / card Rs', 'money'), ('Expenses Rs', 'money'), ('Total sales Rs', 'f', '=IF({Date}="","",{Cash sales Rs}+{Online / card Rs})', 'money'), ('Net for day Rs', 'f', '=IF({Date}="","",{Total sales Rs}-{Expenses Rs})', 'money')],
        rows=rows, blanks=40, totals={'Total sales Rs': 'sum', 'Expenses Rs': 'sum', 'Net for day Rs': 'sum'}, extra_sheets=[('Summary', [('Average daily sales Rs', '=IFERROR(AVERAGE({Total sales Rs}),0)'), ('Best day Rs', '=MAX({Total sales Rs})'), ('Worst day Rs', '=IFERROR(SMALL({Total sales Rs},1),0)'), ('Total net Rs', '=SUM({Net for day Rs})')])])
@reg('returns-log', 'xlsx')
def _(n):
    rows = [[dt(i * 2), f'#{2001 + i}', cyc(n['items'], i), cyc(['Wrong size', 'Damaged', 'Not as described', 'Changed mind', 'Late delivery'], i), amt(n, i, 500, 6000, 50), cyc(['Yes', 'No'], i), cyc(['Refund', 'Exchange', 'Store credit'], i)] for i in range(10)]
    return dict(sheet='Returns', howto=['1. Log every return the day it arrives.', '2. Say whether the item went back to stock and what you gave the customer.', '3. The Summary sheet counts reasons so you can fix the cause (sizing, packing, descriptions).'],
        cols=[('Date', 'date'), ('Order', 'text'), ('Item', 'list', n['items']), ('Reason', 'list', ['Wrong size', 'Damaged', 'Not as described', 'Changed mind', 'Late delivery', 'Other']), ('Value Rs', 'money'), ('Back in stock?', 'list', ['Yes', 'No']), ('Resolution', 'list', ['Refund', 'Exchange', 'Store credit'])],
        rows=rows, blanks=60, totals={'Value Rs': 'sum'}, extra_sheets=[('Summary', [(r_, '=COUNTIF({Reason},"%s")' % r_) for r_ in ['Wrong size', 'Damaged', 'Not as described', 'Changed mind', 'Late delivery', 'Other']] + [('Total value returned Rs', '=SUM({Value Rs})')])])
@reg('sales-log-commission', 'xlsx')
def _(n):
    rows = [[dt(i), nm(n, i + 3), cyc(n['items'], i), amt(n, i, 5000, 90000, 500), [0.02, 0.03, 0.05][i % 3], None] for i in range(10)]
    return dict(sheet='Sales', howto=['1. One row per sale with the person who made it.', '2. Set the commission rate per row (a % you agree in advance).', '3. The By person sheet totals what each person is owed.'],
        cols=[('Date', 'date'), ('Sold by', 'text'), ('Item / deal', 'list', n['items']), ('Sale amount Rs', 'money'), ('Commission %', 'pct'), ('Commission Rs', 'f', '=IF({Sold by}="","",{Sale amount Rs}*{Commission %})', 'money')],
        rows=rows, blanks=60, totals={'Sale amount Rs': 'sum', 'Commission Rs': 'sum'}, extra_sheets=[('By person', [(nm(n, i + 3), '=SUMIF({Sold by},"%s",{Commission Rs})' % nm(n, i + 3)) for i in range(5)])])
@reg('staff-leave-tracker', 'xlsx')
def _(n):
    rows = [[nm(n, i), cyc(['Cashier', 'Helper', 'Cook', 'Supervisor', 'Driver'], i), 12, 10, i % 5, dt(i * 4), None] for i in range(8)]
    return dict(sheet='Leave', howto=['1. One row per staff member; set annual leave days allowed.', '2. Enter days taken so far; balance is calculated.', '3. Edit the allowed days to your own policy. This is a tracker, not a legal leave policy.'],
        cols=[('Staff', 'text'), ('Role', 'text'), ('Annual leave days', 'int'), ('Sick leave days', 'int'), ('Leave taken', 'int'), ('Last leave', 'date'), ('Balance', 'f', '=IF({Staff}="","",{Annual leave days}-{Leave taken})', 'int')],
        rows=rows, blanks=30, totals={'Leave taken': 'sum'})
@reg('job-card', 'doc')
def _(n):
    return [('p', 'One job per card. Fill it at intake and again at handover so there is no dispute later.'), ('fields', ['Job no.', 'Date in', f'{CL(n)} name', 'Phone', 'Promised date']), ('h', 'Work requested'), ('check', n['items']), ('h', 'Fault / details noted at intake'), ('lines', 2),
            ('table', ['Parts / materials', 'Qty', 'Rate Rs', 'Amount Rs'], [['', '', '', '']] * 4, [0.5, 0.1, 0.2, 0.2]), ('table', ['Labour / service', 'Amount Rs'], [['', ''], ['Total', ''], ['Advance', ''], ['Balance', '']], [0.7, 0.3]), ('fields', ['Delivered on', 'Customer signature']), ('note', ' | '.join(n['tips']))], False, ['Intake and handover fields', 'Work tick list from your own items', 'Parts, labour and balance tables']
@reg('tenant-record', 'xlsx')
def _(n):
    rows = [[f'Unit {i + 1}', nm(n, i), f'0333-1{i}2{i}34{i}', dt(-200 + i * 20), amt(n, i, 12000, 60000, 1000), amt(n, i + 2, 24000, 120000, 1000), dt(130 + i * 12), None] for i in range(8)]
    return dict(sheet='Tenants', howto=['1. One row per unit or room: tenant, rent and advance held.', '2. Enter the agreement end date; the flag shows renewals due in 60 days.', '3. Keep signed agreements and ID copies in a safe place; this sheet is only an index.'],
        cols=[('Unit', 'text'), ('Tenant', 'text'), ('Phone', 'text'), ('Move-in', 'date'), ('Monthly rent Rs', 'money'), ('Advance held Rs', 'money'), ('Agreement ends', 'date'), ('Renewal flag', 'f', '=IF({Tenant}="","",IF({Agreement ends}<TODAY(),"Expired",IF({Agreement ends}-TODAY()<=60,"Renew soon","Active")))')],
        rows=rows, blanks=30, totals={'Monthly rent Rs': 'sum', 'Advance held Rs': 'sum'}, disclaimer='Sample data only. Not legal advice; use a proper agreement and follow local rental law.')
@reg('rent-receipt', 'doc')
def _(n):
    rec = [('table', ['Receipt no. ______', 'Date ______'], [['Received from', ''], ['Unit / property', ''], ['For the month of', ''], ['Amount Rs', ''], ['Mode (cash / bank)', ''], ['Balance due Rs', ''], ['Received by (signature)', '']], [0.4, 0.6]), ('p', ' ')]
    return [('p', 'Cut each receipt apart. Make a copy for the tenant and keep the counterfoil.')] + rec * 3, False, ['Three receipts per page with number, month, amount, balance', 'Signature line', 'Print, cut and keep a copy']
@reg('occupancy-sheet', 'xlsx')
def _(n):
    rows = [[f'Room {101 + i}', cyc(['Single', 'Double', 'Triple'], i), amt(n, i, 8000, 25000, 500), 'Yes' if i % 4 else 'No', nm(n, i) if i % 4 else '', dt(i * 3 - 6) if i % 4 else None, 'Yes' if i % 3 else 'No', None] for i in range(10)]
    return dict(sheet='Rooms', howto=['1. One row per room or bed.', '2. Mark occupied and rent received; income expected and shortfall are calculated.', '3. See the Summary sheet for occupancy % and rent not yet received.'],
        cols=[('Room / bed', 'text'), ('Type', 'list', ['Single', 'Double', 'Triple', 'Dorm bed']), ('Monthly rent Rs', 'money'), ('Occupied?', 'list', ['Yes', 'No']), (CL(n), 'text'), ('Since', 'date'), ('Rent received?', 'list', ['Yes', 'No']), ('Rent due Rs', 'f', '=IF({Room / bed}="","",IF(AND({Occupied?}="Yes",{Rent received?}="No"),{Monthly rent Rs},0))', 'money')],
        rows=rows, blanks=40, totals={'Monthly rent Rs': 'sum', 'Rent due Rs': 'sum'}, extra_sheets=[('Summary', [('Rooms', '=COUNTA({Room / bed})'), ('Occupied', '=COUNTIF({Occupied?},"Yes")'), ('Occupancy', '=IFERROR(COUNTIF({Occupied?},"Yes")/COUNTA({Room / bed}),0)'), ('Rent not yet received Rs', '=SUM({Rent due Rs})')])])
# ---------- home / family ----------
@reg('committee-tracker', 'xlsx')
def _(n):
    mem = [nm(n, i) + ' ' + cyc(['K.', 'A.', 'S.'], i) for i in range(10)]
    return dict(sheet='Committee', howto=['1. Set the monthly instalment and put each member\'s name and payout month (turn).', '2. Type "Paid" under each month as instalments arrive; the sheet counts who is still due.', '3. Write the agreement (amount, turns, rules) on paper and have members acknowledge it; this sheet is a record, not a guarantee.'],
        cols=[('Member', 'text'), ('Turn (payout month)', 'int'), ('Instalment Rs', 'money')] + [(m, 'list', ['Paid', 'Late']) for m in ['M1', 'M2', 'M3', 'M4', 'M5', 'M6']] + [('Paid count', 'f', '=IF({Member}="","",COUNTIF({M1}:{M6},"Paid"))', 'int'), ('Still due Rs', 'f', '=IF({Member}="","",(6-COUNTIF({M1}:{M6},"Paid"))*{Instalment Rs})', 'money')],
        rows=[[mem[i], i + 1, 5000] + ['Paid' if (j + i) % 5 else '' for j in range(6)] + [None, None] for i in range(10)], blanks=20, totals={'Instalment Rs': 'sum', 'Still due Rs': 'sum'}, widths={'Member': 24, 'Turn (payout month)': 12})
@reg('household-budget', 'xlsx')
def _(n):
    cats = n['costs'] + ['Rent / home loan', 'Savings', 'Medical', 'Education']
    rows = [[c, amt(n, i, 2000, 70000, 500), amt(n, i + 20, 1500, 70000, 500), None, None] for i, c in enumerate(cats)]
    return dict(sheet='Family budget', howto=['1. Type this month\'s income on the Summary sheet (B1).', '2. List planned and actual for each category.', '3. Difference and an over/under check are calculated per line.'],
        cols=[('Category', 'text'), ('Planned Rs', 'money'), ('Actual Rs', 'money'), ('Difference Rs', 'f', '=IF({Category}="","",{Planned Rs}-{Actual Rs})', 'money'), ('Check', 'f', '=IF({Category}="","",IF({Actual Rs}>{Planned Rs},"Over","OK"))')], rows=rows, blanks=10, totals={'Planned Rs': 'sum', 'Actual Rs': 'sum'},
        extra_sheets=[('Summary', [('Monthly income Rs (type here)', 120000), ('Total planned Rs', '=SUM({Planned Rs})'), ('Total actual Rs', '=SUM({Actual Rs})'), ('Left over Rs', '=B1-B3')])])
@reg('remittance-tracker', 'xlsx')
def _(n):
    rows = [[dt(i * 30 - 270), amt(n, i, 800, 3000, 50), amt(n, i + 3, 270, 295, 1), 25 + i % 3 * 5, cyc(['Parents', 'Spouse', 'Siblings', 'Savings account'], i), cyc(['Household', 'School fees', 'Medical', 'Savings', 'Rent'], i), None] for i in range(10)]
    return dict(sheet='Transfers', howto=['1. One row per transfer: amount sent in foreign currency, the rate you got, and the fee.', '2. Rs received is calculated (amount x rate), and cost percentage shows what fees cost you.', '3. Compare channels and rates before sending; the rates here are examples only.'],
        cols=[('Date', 'date'), ('Amount sent (foreign)', 'num'), ('Rate Rs per unit', 'num'), ('Fee (foreign)', 'num'), ('Receiver', 'text'), ('Purpose', 'list', ['Household', 'School fees', 'Medical', 'Savings', 'Rent']), ('Rs received', 'f', '=IF({Date}="","",{Amount sent (foreign)}*{Rate Rs per unit})', 'money')],
        rows=rows, blanks=40, totals={'Rs received': 'sum', 'Fee (foreign)': 'sum'})
@reg('emergency-contacts', 'doc')
def _(n):
    return [('p', 'Fill once, print, and stick on the fridge or keep in your wallet. Update every six months.'), ('table', ['Who', 'Name', 'Phone'], [[w, '', ''] for w in ['Doctor / clinic', 'Nearest hospital', 'Police / emergency', 'Family contact 1', 'Family contact 2', 'Neighbour', 'School / workplace', 'Electrician', 'Plumber', 'Gas / utility emergency']], [0.3, 0.4, 0.3]),
            ('h', 'Important household info'), ('fields', ['Blood groups (if you wish)', 'Allergies / conditions', 'Insurance number', 'Spare key location']), ('note', 'Keep private info off shared walls. ' + n['tips'][0])], False, ['Ten contact lines', 'Household info fields', 'Print-ready A4']
@reg('pet-care-log', 'xlsx')
def _(n):
    rows = [[dt(i * 14 - 60), cyc(['Vaccination', 'Vet check', 'Grooming', 'Deworming', 'Food purchase', 'Medicine'], i), cyc(['Annual shots', 'Routine', 'Bath and trim', 'Monthly', 'Dry food 5kg', 'As advised by vet'], i), amt(n, i, 500, 8000, 50), dt(i * 14 + 160), None] for i in range(10)]
    return dict(sheet='Pet care', howto=['1. Log every vet visit, vaccine, grooming and big purchase.', '2. Enter the next due date from your vet\'s advice; the flag shows what is coming up.', '3. Costs are totalled so you can plan a pet budget. Follow your vet for medical advice.'],
        cols=[('Date', 'date'), ('Type', 'list', ['Vaccination', 'Vet check', 'Grooming', 'Deworming', 'Food purchase', 'Medicine', 'Other']), ('Details', 'text'), ('Cost Rs', 'money'), ('Next due', 'date'), ('Flag', 'f', '=IF({Next due}="","",IF({Next due}<TODAY(),"Overdue",IF({Next due}-TODAY()<=30,"Due soon","OK")))')],
        rows=rows, blanks=40, totals={'Cost Rs': 'sum'})
# ---------- study / career ----------
@reg('syllabus-tracker', 'xlsx')
def _(n):
    rows = []
    for si, s in enumerate(n['items'][:4]):
        for t in range(3): rows.append([s, f'Chapter {t + 1}', cyc(['Not started', 'Learning', 'Revised', 'Mastered'], si + t * 2), None])
    return dict(sheet='Syllabus', howto=['1. One row per chapter or topic; add as many as your syllabus has.', '2. Update the stage as you go: Not started, Learning, Revised, Mastered.', '3. The Progress sheet shows the percent per stage and overall.'],
        cols=[('Subject', 'list', n['items'][:8]), ('Chapter / topic', 'text'), ('Stage', 'list', ['Not started', 'Learning', 'Revised', 'Mastered']), ('Score', 'f', '=IF({Subject}="","",IF({Stage}="Mastered",3,IF({Stage}="Revised",2,IF({Stage}="Learning",1,0))))', 'int')], rows=rows, blanks=100,
        extra_sheets=[('Progress', [(s, '=COUNTIF({Stage},"%s")' % s) for s in ['Not started', 'Learning', 'Revised', 'Mastered']] + [('Overall mastery %', '=IFERROR(SUM({Score})/(3*COUNTA({Subject})),0)')])], widths={'Subject': 22})
@reg('scholarship-tracker', 'xlsx')
def _(n):
    names = ['Merit scholarship', 'HEC / government scheme', 'University need-based aid', 'Foreign scholarship', 'Company scholarship', 'Local trust award', 'Online programme', 'Fellowship']
    rows = [[names[i], cyc(['Documents', 'Statement', 'Recommendations', 'Test', 'Interview'], i), dt(10 + i * 11), cyc(['Not started', 'In progress', 'Submitted', 'Waiting'], i), amt(n, i, 0, 5000, 500), None] for i in range(8)]
    return dict(sheet='Scholarships', howto=['1. One row per scholarship; set the deadline and what is still needed.', '2. The Days left column warns you of closing dates.', '3. Never pay an agent to apply for a free scholarship; check the official website for requirements.'],
        cols=[('Scholarship', 'text'), ('Next thing needed', 'list', ['Documents', 'Statement', 'Recommendations', 'Test', 'Interview']), ('Deadline', 'date'), ('Status', 'list', ['Not started', 'In progress', 'Submitted', 'Waiting']), ('Fees paid Rs', 'money'), ('Days left', 'f', '=IF({Deadline}="","",IF({Status}="Submitted","Submitted",{Deadline}-TODAY()))', 'int')], rows=rows, blanks=30, totals={'Fees paid Rs': 'sum'}, widths={'Scholarship': 30})
@reg('mistake-notebook', 'doc')
def _(n):
    return [('p', 'Write each mistake once, with the fix. Review the page every weekend; mistakes you can name are mistakes you can stop.'), ('table', ['Date', 'Subject / topic', 'What I got wrong', 'Why', 'Correct method', 'Fix by'], [[''] * 6 for _ in range(10)], [0.1, 0.17, 0.23, 0.15, 0.25, 0.1]),
            ('h', 'Subjects to watch'), ('check', [f'{s}: top 3 repeated mistakes' for s in n['items'][:5]]), ('note', ' | '.join(n['tips']))], True, ['Ten-row mistake table', 'Subject watch list from your own subjects', 'Landscape A4 print']
@reg('flashcard-sheet', 'doc')
def _(n):
    return [('p', 'Print, fold or cut along the lines. Write the question or term on the left, the answer on the right.'), ('table', ['Front (question / term)', 'Back (answer)'], [[s + ': ', ''] for s in n['items'][:8]] + [['', '']] * 4, [0.5, 0.5]), ('note', n['tips'][0])], False, ['12 flashcard rows seeded with your subjects', 'Cut-and-fold layout']
@reg('skills-inventory', 'doc')
def _(n):
    return [('p', 'List skills with proof. Use this later to write your CV and answer interview questions.'), ('table', ['Skill', 'Level (1-5)', 'Proof: project, job, result', 'Used in the last'], [[x, '', '', ''] for x in n['items'][:6]] + [['', '', '', '']] * 3, [0.25, 0.12, 0.43, 0.2]), ('h', 'Achievements with numbers'), ('lines', 4), ('h', 'Skills I want to add this year'), ('check', n['tasks'][:3]), ('note', ' | '.join(n['tips']))], False, ['Skill proof table', 'Achievements prompts', 'Skills-to-add list']
@reg('cover-letter-frame', 'doc')
def _(n):
    return [('p', 'Fill the brackets. Keep it to one page. Change the company name and one specific detail every time.'), ('p', 'Dear [Name or Hiring Team],'), ('p', f"I am writing to apply for the [position] role at [company]. I am a {n['aud'][:-1].lower()} with experience in [your main skill]."), ('p', 'In [last job or project] I [what you did] which led to [result, with a number if you can].'),
            ('p', 'I would like to work at [company] because [one specific reason about the company]. I can help with [the problem the role solves].'), ('p', 'I would be glad to discuss this further. My phone is [number]. Thank you for your time.'), ('p', 'Sincerely, [Your name]'), ('h', 'Check before sending'), ('check', ['Company and role names correct', 'No spelling mistakes', 'One page', 'Attached the right CV']), ('note', ' | '.join(n['tips']))], False, ['Paragraph-by-paragraph frame', 'Send-check list']
@reg('networking-tracker', 'xlsx')
def _(n):
    rows = [[nm(n, i) + ' ' + cyc(['R.', 'M.', 'T.'], i), cyc(['HR manager', 'Senior engineer', 'Classmate', 'Alumnus', 'Recruiter'], i), cyc(['Event', 'LinkedIn', 'Referral', 'Class'], i), dt(-30 + i * 3), dt(i * 5), cyc(['Ask about role', 'Send CV', 'Thank them', 'Coffee call'], i), None] for i in range(10)]
    return dict(sheet='Contacts', howto=['1. Add people you meet and how you met.', '2. Set the next follow-up date; the flag shows who to contact today.', '3. Give before you ask: share useful information first.'],
        cols=[('Name', 'text'), ('Role / company', 'text'), ('Met via', 'list', ['Event', 'LinkedIn', 'Referral', 'Class', 'Other']), ('Last contact', 'date'), ('Follow up on', 'date'), ('Next step', 'text'), ('Flag', 'f', '=IF({Name}="","",IF({Follow up on}<=TODAY(),"Follow up now","Wait"))')], rows=rows, blanks=50)
@reg('salary-negotiation-prep', 'xlsx')
def _(n):
    rows = [['Monthly salary Rs', 5, 90000, 105000, 80000], ['Transport / allowance Rs', 3, 10000, 5000, 15000], ['Medical / insurance (value Rs)', 3, 5000, 10000, 0], ['Commute (hours/day, lower is better; enter score 1-5)', 4, 3, 4, 2], ['Growth / learning (score 1-5)', 5, 4, 3, 5], ['Job security (score 1-5)', 4, 3, 5, 3], ['Work-life balance (score 1-5)', 4, 4, 3, 5], ['Remote / flexibility (score 1-5)', 3, 2, 1, 5]]
    return dict(no_value_chart=True, sheet='Compare', howto=['1. Rename Offer A/B/C to the companies. Weight (1-5) is how much each factor matters to YOU.', '2. Enter money values in Rs and other factors as a score 1-5.', '3. The weighted score is only a thinking aid: it does not decide for you. All numbers here are examples.'],
        cols=[('Factor', 'text'), ('Weight 1-5', 'int'), ('Offer A', 'num'), ('Offer B', 'num'), ('Offer C', 'num'), ('Best offer', 'f', '=IF({Factor}="","",IF(MAX({Offer A},{Offer B},{Offer C})={Offer A},"A",IF(MAX({Offer A},{Offer B},{Offer C})={Offer B},"B","C")))')], rows=rows, blanks=6, widths={'Factor': 46}, disclaimer='Sample offers only. A thinking aid, not career or financial advice.')
@reg('govt-job-prep', 'xlsx')
def _(n):
    rows = [[s, cyc(['Past paper', 'Notes', 'MCQs', 'Mock test'], i), dt(i * 3), 20 + i * 3, 12 + i * 2 + i % 3, None, cyc(['Weak', 'OK', 'Strong'], i)] for i, s in enumerate(n['items'][:8])]
    return dict(sheet='Test prep', howto=['1. Log each practice session: subject, what you did, questions attempted and correct.', '2. Accuracy is calculated; mark each subject Weak / OK / Strong honestly.', '3. Check official advertisements for the real syllabus and test pattern.'],
        cols=[('Subject', 'text'), ('Activity', 'list', ['Past paper', 'Notes', 'MCQs', 'Mock test']), ('Date', 'date'), ('Attempted', 'int'), ('Correct', 'int'), ('Accuracy', 'f', '=IF({Attempted}="","",IF({Attempted}=0,0,{Correct}/{Attempted}))', 'pct'), ('Level', 'list', ['Weak', 'OK', 'Strong'])], rows=rows, blanks=60, totals={'Attempted': 'sum', 'Correct': 'sum'})
# ---------- events / content ----------
@reg('seating-plan', 'xlsx')
def _(n):
    rows = [[f'Table {1 + i // 4}', nm(n, i), cyc(['Bride side', 'Groom side', 'Friends', 'Elders'], i), 1 + i % 3, None] for i in range(12)]
    return dict(sheet='Seating', howto=['1. Set the seats per table on the Summary sheet (B1).', '2. For each guest or family, write the table and number of seats needed.', '3. The Summary sheet shows seats used per table and tables over capacity.'],
        cols=[('Table', 'text'), ('Guest / family', 'text'), ('Group', 'list', ['Bride side', 'Groom side', 'Friends', 'Elders', 'VIP', 'Kids']), ('Seats needed', 'int'), ('Note', 'text')], rows=rows, blanks=80, totals={'Seats needed': 'sum'},
        extra_sheets=[('Summary', [('Seats per table (type here)', 10)] + [(f'Table {t} seats used', '=SUMIF({Table},"Table %d",{Seats needed})' % t) for t in range(1, 9)] + [('Over capacity (tables)', '=SUMPRODUCT(--(B2:B9>B1))')])])
@reg('gift-register', 'xlsx')
def _(n):
    rows = [[nm(n, i) + ' family', cyc(['Cash', 'Cash', 'Suit set', 'Jewellery', 'Cash', 'Utensils'], i), amt(n, i, 1000, 25000, 500), cyc(['Mehndi', 'Barat', 'Walima', 'Engagement'], i), cyc(['Yes', 'No'], i), dt(i), ''] for i in range(10)]
    return dict(sheet='Gifts', howto=['1. Write who gave what, for which function, and the value in Rs.', '2. Mark whether a return gift or thank-you has been done.', '3. Total value is calculated; keep this record private.'],
        cols=[('From', 'text'), ('Gift', 'text'), ('Value Rs', 'money'), ('Function', 'list', ['Mehndi', 'Barat', 'Walima', 'Engagement', 'Other']), ('Thanked?', 'list', ['Yes', 'No']), ('Date', 'date'), ('Note', 'text')], rows=rows, blanks=60, totals={'Value Rs': 'sum'})
@reg('catering-quantity', 'xlsx')
def _(n):
    d = [('Biryani / pulao', 0.25, 'kg rice'), ('Chicken korma', 0.2, 'kg'), ('Mutton karahi', 0.15, 'kg'), ('Naan / roti', 1.5, 'pieces'), ('Raita', 0.1, 'kg'), ('Salad', 0.08, 'kg'), ('Dessert', 0.12, 'kg'), ('Cold drinks', 1.0, 'bottles')]
    rows = [[a, b, c, None, None] for a, b, c in d]
    return dict(sheet='Quantities', howto=['1. Type the guest count on the Guests sheet (cell B1) and a buffer multiplier in B2.', '2. The "per head" values are EXAMPLES; replace them with the amounts you actually use.', '3. Quantity needed = guests x per head x buffer %. Round up and confirm with your cook.'],
        cols=[('Dish / item', 'text'), ('Per head', 'num'), ('Unit', 'text'), ('Qty for guests', 'f', "=IF({Dish / item}=\"\",\"\",{Per head}*'Guests'!$B$1*'Guests'!$B$2)", 'num'), ('Cost per unit Rs', 'money')], rows=rows, blanks=10,
        extra_sheets=[('Guests', [('Guest count (type here)', 300), ('Buffer multiplier (1.1 = 10% extra)', 1.1)])], disclaimer='Per-head amounts are examples only; use your own experience.')
@reg('party-planner', 'doc')
def _(n):
    return [('fields', ['Child / host name', 'Date and time', 'Venue', 'Guest count', 'Budget Rs']), ('h', 'Plan'), ('table', ['Item', 'Who', 'Cost Rs', 'Done'], [[x, '', '', ''] for x in ['Invitations', 'Cake', 'Food', 'Decor', 'Games / entertainer', 'Return gifts', 'Photographer']], [0.4, 0.25, 0.2, 0.15]),
            ('h', 'Games and timeline'), ('table', ['Time', 'Activity'], [['', '']] * 5, [0.2, 0.8]), ('h', 'Allergies / special notes'), ('lines', 2), ('note', n['tips'][0])], False, ['Plan table with owner, cost, done', 'Timeline and notes']
@reg('bridal-appointment-sheet', 'doc')
def _(n):
    return [('fields', ['Client name', 'Phone', 'Event date', 'Venue and city']), ('h', 'Services'), ('check', n['items']), ('h', 'Schedule'), ('table', ['Step', 'Date', 'Time', 'Notes'], [['Trial', '', '', ''], ['Advance', '', '', ''], ['Final look / day-of', '', '', ''], ['Travel / address', '', '', '']], [0.3, 0.2, 0.2, 0.3]),
            ('table', ['Payment', 'Amount Rs', 'Date'], [['Total', '', ''], ['Advance', '', ''], ['Balance', '', '']], [0.4, 0.3, 0.3]), ('h', 'Preferences / allergies'), ('lines', 2), ('note', n['tips'][0])], False, ['Service tick list from your own items', 'Trial, advance, final look schedule', 'Payments table']
@reg('hashtag-sheet', 'xlsx')
def _(n):
    import re as _re; t = [_re.sub('[^a-z0-9]', '', n['items'][i % len(n['items'])].lower()) for i in range(10)]; tag = _re.sub('[^a-z0-9]', '', n['aud'].lower())
    rows = [[f'Group {i + 1}: {n["items"][i % len(n["items"])]}', '#' + t[i] + ' #' + tag + ' #pakistan' + (' #lahore' if i % 2 else ' #karachi'), 0, ''] for i in range(10)]
    return dict(no_value_chart=True, sheet='Hashtags', howto=['1. Each row is a reusable group of hashtags for one topic; edit the text to what fits you.', '2. Add 1 to "Times used" when you use a group so you rotate them.', '3. Keep tags relevant; do not copy huge lists.'], cols=[('Topic', 'text'), ('Hashtags', 'text'), ('Times used', 'int'), ('Notes', 'text')], rows=rows, blanks=20, widths={'Topic': 34, 'Hashtags': 70})
@reg('brand-guide-1page', 'doc')
def _(n):
    return [('p', 'One page to keep your look and tone the same everywhere.'), ('fields', ['Business / page name', 'Tagline (one line)', 'Main colour (hex or name)', 'Second colour', 'Font for headings', 'Font for text']), ('h', 'Voice'), ('check', ['Friendly', 'Professional', 'Fun', 'Simple Urdu / English mix', 'Always polite']),
            ('h', 'Always include'), ('check', ['Logo / name', 'Phone / WhatsApp', 'City or delivery area']), ('h', 'Never do'), ('lines', 2), ('h', 'Topics I post about'), ('bullets', n['items'][:5]), ('note', ' | '.join(n['tips']))], False, ['Colours, fonts, voice fields', 'Always/never lists', f"Topics seeded for {n['aud'].lower()}"]
@reg('collab-tracker', 'xlsx')
def _(n):
    br = ['Brand A', 'Brand B', 'Brand C', 'Brand D', 'Brand E', 'Brand F', 'Brand G', 'Brand H']
    rows = [[br[i], cyc(['Reel', 'Post + story', '2 stories', 'Video review', 'Live mention'], i), amt(n, i, 5000, 80000, 1000), dt(i * 4), cyc(['Pitched', 'Agreed', 'Delivered', 'Paid'], i), cyc(['Yes', 'No', 'Yes', 'Yes'], i)] for i in range(8)]
    return dict(sheet='Collabs', howto=['1. One row per brand deal: what you deliver, the fee, due date.', '2. Move the status as it progresses; the Unpaid column shows what to chase.', '3. Get the agreement and deliverables in writing. Disclose paid partnerships as required by the platform.'],
        cols=[('Brand', 'text'), ('Deliverable', 'list', ['Reel', 'Post + story', '2 stories', 'Video review', 'Live mention', 'Other']), ('Fee Rs', 'money'), ('Due', 'date'), ('Status', 'list', ['Pitched', 'Agreed', 'Delivered', 'Paid']), ('Contract in writing?', 'list', ['Yes', 'No']), ('Unpaid Rs', 'f', '=IF({Brand}="","",IF(AND({Status}<>"Paid",{Status}<>"Pitched"),{Fee Rs},0))', 'money')], rows=rows, blanks=40, totals={'Fee Rs': 'sum', 'Unpaid Rs': 'sum'})
@reg('launch-content-plan', 'xlsx')
def _(n):
    beats = ['Teaser', 'Problem', 'Behind the scenes', 'Reveal', 'Offer details', 'Proof / sample', 'FAQ', 'Reminder', 'Last chance', 'Thank you']
    rows = [[f'Day {i + 1}', beats[i], cyc(['Reel', 'Post', 'Story', 'Carousel'], i), f'{beats[i]}: {n["items"][i % len(n["items"])]}', cyc(['Idea', 'Drafted', 'Scheduled'], i)] for i in range(10)]
    return dict(sheet='Launch plan', howto=['1. Set your launch date; days run from Day 1 to the last day.', '2. Replace the example ideas with your real product or offer.', '3. Mark status as you go.'], cols=[('Day', 'text'), ('Stage', 'list', beats), ('Format', 'list', ['Reel', 'Post', 'Story', 'Carousel', 'Live']), ('Idea', 'text'), ('Status', 'list', ['Idea', 'Drafted', 'Scheduled', 'Posted'])], rows=rows, blanks=10, widths={'Idea': 50})
