# Lane B 2026-12-06 S4: two xlsx products. usage: python3 lane_b_s4.py <outdir>
import sys, os, json, datetime
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); D = datetime.date; meta = []
# ======================= B11 Dentist Account Statements and Aging =======================
bk = Book('d20261206-B11', 'Dentist Account Statements and Aging Sheet', '#0b7285', 25, 'Statements out on time and slow payers spotted before they hit 90 days')
bk.start('For a small dental lab: keep one account per dentist, enter invoices and payments, and the sheet shows what is current and what is 1-30, 31-60, 61-90 and over 90 days past due, the share of your receivables over 90 days against a target you set, an approximate days-sales-outstanding, a printable statement per account and three levels of reminder wording. No patient data is needed or stored.',
         ['Settings tab: set the As-Of date (leave it blank to use today), your target for the share over 90 days, and your lab name.', 'Accounts tab: one row per dentist account with payment terms in days and a credit limit.', 'Invoices tab: one row per invoice (invoice number, account, date, amount, paid amount and date, case count). Use an invoice number only; do not type patient names.', 'Aging tab and Dashboard tab update by themselves. Statements tab: pick an account to get a printable statement and a suggested reminder level. Reminders tab: copy the wording.', 'Starting data is a made-up EXAMPLE lab.'],
         ['Days past due = As-Of date minus the due date (invoice date + terms). Anything not yet due is Current.', 'DSO (approx.) = total receivables / (invoiced in the last 90 days / 90). It is a rough guide, not an accounting figure.', 'The 10% target is an editable starting point adapted from general receivables advice for dental practices, not a lab-specific standard.', 'Not accounting, tax or legal advice.'])
st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 52; st.column_dimensions['C'].width = 20
bk.banner(st, 'Settings', 'Yellow = your inputs.', 2)
bk.label(st, 6, 2, 'As-Of date (blank = use today)', bold=False); bk.inp(st, 6, 3, D(2026, 12, 6), 'yyyy-mm-dd')
bk.label(st, 7, 2, 'Date used for aging', bold=False); bk.calc(st, 7, 3, '=IF(C6="",TODAY(),C6)', 'yyyy-mm-dd')
bk.label(st, 8, 2, 'Target: share of receivables over 90 days', bold=False); bk.inp(st, 8, 3, 0.10, PCT)
bk.label(st, 9, 2, 'Your lab name (for statements)', bold=False); bk.inp(st, 9, 3, 'Example Dental Lab')
ac = bk.sheet('Accounts'); bk.banner(ac, 'Dentist accounts', 'One row per account (up to 50). Yellow = you type.', 1)
accts = [('Dr. Adams Dental', 'office@adams.example', 30, 5000), ('Bright Smile Clinic', 'ap@bright.example', 30, 8000), ('Cedar Family Dentistry', 'billing@cedar.example', 45, 4000), ('Downtown Dental Group', 'accounts@dtdg.example', 30, 10000), ('Elm Street Dentistry', 'elm@example.com', 30, 3000), ('Fairview Orthodontics', 'fv@example.com', 60, 6000), ('Garcia Dental Care', 'garcia@example.com', 30, 3500), ('Hill Dental Studio', 'hill@example.com', 30, 2500)]
bk.table(ac, 5, 1, ['Dentist account', 'Contact (email or phone)', 'Terms (days)', 'Credit limit'], [list(a) for a in accts], [32, 30, 12, 14], {2: INT, 3: MONEY0}, extra=50 - len(accts))
inv_ = bk.sheet('Invoices'); bk.banner(inv_, 'Invoices', 'One row per invoice (up to 500). Use invoice numbers only: no patient names.', 1)
import random; rnd = random.Random(61206)
ASOF = D(2026, 12, 6); rows = []; n = 1000
plan = {0: [(-5, 1), (-40, 1)], 1: [(-3, 2), (-28, 1), (-70, 2)], 2: [(-20, 1), (-55, 2), (-120, 1)], 3: [(-8, 2), (-35, 1), (-62, 1), (-95, 2), (-140, 1)], 4: [(-12, 1), (-100, 1)], 5: [(-30, 2), (-85, 1)], 6: [(-2, 1), (-47, 1), (-160, 1)], 7: [(-10, 1), (-75, 1)]}
for ai, lst in plan.items():
    for off, cases in lst:
        d = ASOF + datetime.timedelta(days=off); amt = round(cases * rnd.uniform(70, 160) + rnd.uniform(0, 60), 2); n += 1
        status = rnd.random(); paid = 0; pd = None
        if off < -90 and ai in (3, 6) and amt > 0: paid = 0
        elif off < -15 and status < .55: paid = amt; pd = d + datetime.timedelta(days=rnd.randint(18, 52))
        elif off < -25 and status < .70: paid = round(amt * .5, 2); pd = d + datetime.timedelta(days=40)
        if pd and pd > ASOF: pd = ASOF - datetime.timedelta(days=3)
        rows.append(['L-%d' % n, accts[ai][0], d, amt, paid if paid else None, pd, cases])
F = {7: '=IF(A{r}="","",D{r}-N(E{r}))', 8: '=IF(OR(A{r}="",B{r}=""),"",C{r}+INDEX(Accounts!$C$6:$C$55,MATCH(B{r},Accounts!$A$6:$A$55,0)))', 9: '=IF(OR(A{r}="",H{r}<=0.005),"",Settings!$C$7-I{r})',
     10: '=IF(A{r}="","",IF(H{r}<=0.005,"Paid",IF(J{r}<=0,"Current",IF(J{r}<=30,"1-30",IF(J{r}<=60,"31-60",IF(J{r}<=90,"61-90","90+"))))))', 11: '=IF(AND($B{r}=Statements!$C$5,$H{r}>0.005),COUNTIFS($B$6:$B{r},Statements!$C$5,$H$6:$H{r},">0.005"),"")'}
bk.table(inv_, 5, 1, ['Invoice no', 'Account', 'Invoice date', 'Amount', 'Paid amount', 'Paid date', 'Cases', 'Balance', 'Due date', 'Days past due', 'Aging bucket', 'Statement line'], rows, [12, 28, 12, 12, 12, 12, 8, 12, 12, 11, 12, 11],
         {2: 'yyyy-mm-dd', 3: MONEY, 4: MONEY, 5: 'yyyy-mm-dd', 6: INT, 7: MONEY, 8: 'yyyy-mm-dd', 9: INT}, F, extra=500 - len(rows), validations={1: 'Accounts!$A$6:$A$55'})
inv_.row_dimensions[5].height = 34; bk.cf_formula(inv_, 'K6:K505', 'OR($K6="61-90",$K6="90+")')
IR = lambda c: "Invoices!$%s$6:$%s$505" % (c, c)
ag = bk.sheet('Aging'); bk.banner(ag, 'Aging by account', 'Calculated from the Invoices tab as of the date on Settings.', 1)
bk.head(ag, 5, 1, ['Account', 'Current', '1-30 days', '31-60 days', '61-90 days', 'Over 90 days', 'Total owed', 'Share over 90 days', 'Credit limit', 'Over limit?'], [32, 12, 12, 12, 12, 12, 13, 12, 12, 11])
for k in range(50):
    r = 6 + k; c = ag.cell(r, 1, '=IF(Accounts!A%d="","",Accounts!A%d)' % (r, r)); c.border = BOX; c.fill = fill('F3F4F6'); c.font = Font(name=FONT, size=10, bold=True)
    for j, bkt in enumerate(['Current', '1-30', '31-60', '61-90', '90+']):
        x = ag.cell(r, 2 + j, '=IF($A%d="","",SUMIFS(%s,%s,$A%d,%s,"%s"))' % (r, IR('H'), IR('B'), r, IR('K'), bkt)); x.number_format = MONEY0; x.border = BOX; x.fill = fill('F3F4F6')
    for col, fx, fm in ((7, '=IF($A%d="","",SUM(B%d:F%d))' % (r, r, r), MONEY0), (8, '=IF(OR($A%d="",G%d<=0),"",F%d/G%d)' % (r, r, r, r), PCT), (9, '=IF($A%d="","",Accounts!D%d)' % (r, r), MONEY0), (10, '=IF(OR($A%d="",G%d<=I%d),"",IF(G%d>I%d,"OVER LIMIT",""))' % (r, r, r, r, r), None)):
        x = ag.cell(r, col, fx); x.border = BOX; x.fill = fill('F3F4F6')
        if fm: x.number_format = fm
ag.cell(56, 1, 'TOTAL').font = Font(name=FONT, bold=True)
for j in range(2, 8): c = ag.cell(56, j, '=SUM(%s6:%s55)' % (CL(j), CL(j))); c.number_format = MONEY0; c.font = Font(name=FONT, bold=True); c.border = BOX; c.fill = fill('F3F4F6')
c = ag.cell(56, 8, '=IF(G56>0,F56/G56,0)'); c.number_format = PCT; c.font = Font(name=FONT, bold=True); c.border = BOX
bk.cf_formula(ag, 'H6:H55', 'AND($H6<>"",$H6>Settings!$C$8)'); bk.cf_formula(ag, 'J6:J55', '$J6="OVER LIMIT"')
db = bk.sheet('Dashboard'); bk.banner(db, 'Dashboard', 'Where your receivables stand.', 1); db.column_dimensions['A'].width = 3
for k in range(2, 9): db.column_dimensions[CL(k)].width = 15
kp = [('Total receivables', '=Aging!G56', MONEY0), ('Over 90 days', '=Aging!F56', MONEY0), ('Share over 90 days', '=Aging!H56', PCT), ('Your target', '=Settings!C8', PCT), ('Status vs target', '=IF(Aging!H56>Settings!C8,"OVER TARGET","Within target")', 'General'), ('DSO (approx., days)', '=IFERROR(Aging!G56/(SUMIFS(%s,%s,">"&(Settings!C7-90),%s,"<="&Settings!C7)/90),0)' % (IR('D'), IR('C'), IR('C')), '0.0'), ('Accounts with a balance', '=COUNTIF(Aging!G6:G55,">0.005")', INT), ('Invoiced, last 90 days', '=SUMIFS(%s,%s,">"&(Settings!C7-90),%s,"<="&Settings!C7)' % (IR('D'), IR('C'), IR('C')), MONEY0), ('Accounts over credit limit', '=COUNTIF(Aging!J6:J55,"OVER LIMIT")', INT)]
for i, (lab, fx, fm) in enumerate(kp): bk.kpi(db, 5 + 3 * (i // 3), 2 + 2 * (i % 3), lab, fx, fm, span=2)
db.cell(15, 2, 'Receivables by age').font = Font(name=FONT, bold=True, size=12)
for j, (lab, col) in enumerate([('Current', 'B'), ('1-30', 'C'), ('31-60', 'D'), ('61-90', 'E'), ('Over 90', 'F')]): db.cell(16 + j, 2, lab); x = db.cell(16 + j, 3, '=Aging!%s56' % col); x.number_format = MONEY0
bk.bar(db, 'E15', 'Receivables by age', Reference(db, min_col=2, min_row=16, max_row=20), Reference(db, min_col=3, min_row=15, max_row=20), w=16, h=7)
db.cell(15, 3, 'Amount')
sm = bk.sheet('Statements'); bk.banner(sm, 'Account statement', 'Pick an account, then print this tab.', 1)
sm.column_dimensions['A'].width = 3
for k, w in enumerate([14, 30, 13, 13, 13, 13, 13, 12], start=2): sm.column_dimensions[CL(k)].width = w
bk.label(sm, 5, 2, 'Account:', bold=True); x = bk.inp(sm, 5, 3, accts[3][0]); sm.merge_cells('C5:E5')
dv = DataValidation(type='list', formula1='Accounts!$A$6:$A$55', allow_blank=False); sm.add_data_validation(dv); dv.add('C5')
bk.label(sm, 6, 2, 'Statement date:', bold=True); bk.calc(sm, 6, 3, '=Settings!C7', 'yyyy-mm-dd'); bk.label(sm, 7, 2, 'From:', bold=True); bk.calc(sm, 7, 3, '=Settings!C9')
bk.label(sm, 8, 2, 'Terms (days):', bold=True); bk.calc(sm, 8, 3, '=IFERROR(INDEX(Accounts!C6:C55,MATCH(C5,Accounts!A6:A55,0)),"")', INT)
bk.head(sm, 10, 2, ['Invoice no', 'Invoice date', 'Due date', 'Amount', 'Paid', 'Balance', 'Days past due', 'Bucket'][0:1] + ['Invoice date', 'Due date', 'Amount', 'Paid', 'Balance', 'Days past due'])
sm.cell(10, 9, 'Bucket').font = Font(name=FONT, bold=True, color='FFFFFF'); sm.cell(10, 9).fill = fill(bk.accent); sm.cell(10, 9).border = BOX
for k in range(30):
    r = 11 + k; cols = [('A', None), ('C', 'yyyy-mm-dd'), ('I', 'yyyy-mm-dd'), ('D', MONEY), ('E', MONEY), ('H', MONEY), ('J', INT), ('K', None)]
    for j, (src, fm) in enumerate(cols):
        x = sm.cell(r, 2 + j, '=IFERROR(INDEX(Invoices!$%s$6:$%s$505,MATCH(%d,Invoices!$L$6:$L$505,0)),"")' % (src, src, k + 1)); x.border = BOX; x.fill = fill('F3F4F6')
        if fm: x.number_format = fm
sm.cell(42, 5, 'Total due').font = Font(name=FONT, bold=True); x = sm.cell(42, 7, '=SUM(G11:G40)'); x.number_format = MONEY; x.font = Font(name=FONT, bold=True); x.border = BOX
sm.cell(43, 5, 'Over 90 days').font = Font(name=FONT, bold=True); x = sm.cell(43, 7, '=SUMIFS(G11:G40,I11:I40,"90+")'); x.number_format = MONEY; x.border = BOX
sm.cell(44, 5, 'Oldest (days past due)').font = Font(name=FONT, bold=True); x = sm.cell(44, 7, '=IF(COUNT(H11:H40)=0,0,MAX(H11:H40))'); x.number_format = INT; x.border = BOX
sm.cell(45, 5, 'Suggested reminder').font = Font(name=FONT, bold=True); x = sm.cell(45, 7, '=IF(G42<=0,"None: nothing due",IF(G44>60,"3: Final",IF(G44>30,"2: Firm",IF(G44>0,"1: Friendly","None: not yet due"))))'); x.border = BOX; sm.merge_cells('G45:I45')
sm.cell(47, 2, 'Thank you for your business. Please quote the invoice numbers above with your payment.').font = Font(name=FONT, italic=True, size=10)
rm = bk.sheet('Reminders'); bk.banner(rm, 'Reminder wording', 'Wording fills in for the account picked on the Statements tab. Copy and send it yourself.', 1)
rm.column_dimensions['A'].width = 3; rm.column_dimensions['B'].width = 120
tpl = [('1: Friendly (up to 30 days past due)', '="Hello, this is "&Settings!C9&". A friendly reminder that the account for "&Statements!C5&" shows a balance of "&TEXT(Statements!G42,"$#,##0.00")&" and our records show the oldest invoice is "&Statements!G44&" days past due. A statement is attached. If you have already paid, thank you and please ignore this note."'),
       ('2: Firm (31 to 60 days past due)', '="Hello, "&Settings!C9&" is following up on the account for "&Statements!C5&". The balance is "&TEXT(Statements!G42,"$#,##0.00")&" and the oldest invoice is "&Statements!G44&" days past due. Please arrange payment this week or tell us the date we can expect it. A statement is attached."'),
       ('3: Final (over 60 days past due)', '="Final notice from "&Settings!C9&": the account for "&Statements!C5&" has "&TEXT(Statements!G42,"$#,##0.00")&" outstanding, with the oldest invoice "&Statements!G44&" days past due. Please pay in full or contact us within 7 days so we can agree a plan before we pause new cases for this account."')]
for i, (h, fx) in enumerate(tpl):
    rm.cell(5 + 3 * i, 2, h).font = Font(name=FONT, bold=True, size=12, color=bk.accent); c = rm.cell(6 + 3 * i, 2, fx); c.alignment = Alignment(wrap_text=True, vertical='top'); c.border = BOX; c.fill = fill('F3F4F6'); rm.row_dimensions[6 + 3 * i].height = 62
rm.cell(15, 2, 'Check your own contract or local rules before pausing work. This is a wording aid, not legal advice.').font = Font(name=FONT, italic=True, size=10)
# --- independent expected values
terms = {a[0]: a[2] for a in accts}; bal = {}
bk_t = {'Current': 0, '1-30': 0, '31-60': 0, '61-90': 0, '90+': 0}; by_acct = {}; sales90 = 0
for r in rows:
    name, d, amt, paid = r[1], r[2], r[3], r[4] or 0; b = round(amt - paid, 2)
    if ASOF - datetime.timedelta(days=90) < d <= ASOF: sales90 += amt
    if b > 0.005:
        due = d + datetime.timedelta(days=terms[name]); dpd = (ASOF - due).days
        k = 'Current' if dpd <= 0 else '1-30' if dpd <= 30 else '31-60' if dpd <= 60 else '61-90' if dpd <= 90 else '90+'
        bk_t[k] += b; by_acct.setdefault(name, 0); by_acct[name] += b
tot = sum(bk_t.values())
bk.check('Aging', 'B56', bk_t['Current'], 0.001, 'current'); bk.check('Aging', 'C56', bk_t['1-30'], 0.001, '1-30'); bk.check('Aging', 'D56', bk_t['31-60'], 0.001, '31-60'); bk.check('Aging', 'E56', bk_t['61-90'], 0.001, '61-90'); bk.check('Aging', 'F56', bk_t['90+'], 0.001, '90+'); bk.check('Aging', 'G56', tot, 0.001, 'total AR')
bk.check('Dashboard', 'B6', tot, 0.001, 'dash total AR'); bk.check('Dashboard', 'F9', tot / (sales90 / 90), 0.001, 'DSO'); bk.check('Statements', 'G42', by_acct.get(accts[3][0], 0), 0.001, 'statement total for Downtown Dental Group')
p = bk.save(OUT); meta.append(dict(id=bk.id, title=bk.title, file=p, checks=bk.checks, na_ok=[], slug='dentist-account-statements-and-aging-sheet')); print('built', p)
# ======================= B13 Private-Pay Fee Ledger and Monthly Income =======================
b2 = Book('d20261206-B13', 'Private-Pay Fee Ledger and Monthly Income Sheet', '#2f7d6d', 19, 'Clean fee records and month-end totals with no names and no session notes')
b2.start('A fee ledger for a solo private-pay practice: record each session or fee line against a client CODE (never a name), see what is outstanding per client, monthly income and sessions, no-show fee income, and a year summary with an expenses block and a set-aside amount you choose.',
         ['Settings tab: the year to report, your set-aside % (your own number) and your lists (session types, payment methods).', 'Clients tab: one row per client CODE (for example C-001) with a rate category and standard fee. Do NOT type names, contact details or anything about sessions.', 'Ledger tab: one row per session or fee: date, client code, type, fee due, amount paid, method. Outstanding and status calculate themselves.', 'Monthly tab: 12 months of the chosen year. Year Summary tab: income, your expenses, net and the set-aside.', 'Starting data is a made-up EXAMPLE.'],
         ['This sheet is deliberately a money record only: no client names, no session content, no clinical notes. Keep those in your own secure notes system.', 'Check what record-keeping your professional body and local law require.', 'The set-aside % is a placeholder you choose with your accountant. Not tax, accounting or legal advice.'])
st = b2.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 40; st.column_dimensions['C'].width = 16
b2.banner(st, 'Settings', 'Yellow = your inputs.', 2)
b2.label(st, 6, 2, 'Year to report', bold=False); b2.inp(st, 6, 3, 2026, '0'); b2.label(st, 7, 2, 'Set-aside % of net (your own number)', bold=False); b2.inp(st, 7, 3, 0.25, PCT)
types = ['Standard session', 'Sliding-scale session', 'No-show fee', 'Late-cancel fee', 'Other']; methods = ['Cash', 'Card', 'Bank transfer', 'Other']
b2.label(st, 9, 2, 'SESSION AND FEE TYPES', color='2F7D6D', size=12)
for i, t in enumerate(types): b2.inp(st, 10 + i, 2, t)
b2.label(st, 16, 2, 'PAYMENT METHODS', color='2F7D6D', size=12)
for i, t in enumerate(methods): b2.inp(st, 17 + i, 2, t)
b2.label(st, 22, 2, 'Which types count as "no-show fee income" (rows 12 and 13 above)', bold=False)
cl = b2.sheet('Clients'); b2.banner(cl, 'Clients (codes only)', 'No names. Balance and sessions calculate from the Ledger.', 1)
codes = [('C-001', 'Standard', 90), ('C-002', 'Standard', 90), ('C-003', 'Sliding scale', 60), ('C-004', 'Standard', 90), ('C-005', 'Sliding scale', 45), ('C-006', 'Standard', 90)]
LR = lambda c: "Ledger!$%s$6:$%s$505" % (c, c)
b2.table(cl, 5, 1, ['Client code', 'Rate category', 'Standard fee', 'Total billed', 'Total paid', 'Balance owing', 'Sessions (not fee lines)'], [list(c) for c in codes], [14, 16, 13, 13, 13, 14, 16], {2: MONEY0, 3: MONEY0, 4: MONEY0, 5: MONEY0, 6: INT},
         {3: '=IF(A{r}="","",SUMIFS(%s,%s,A{r}))' % (LR('D'), LR('B')), 4: '=IF(A{r}="","",SUMIFS(%s,%s,A{r}))' % (LR('E'), LR('B')), 5: '=IF(A{r}="","",D{r}-E{r})', 6: '=IF(A{r}="","",COUNTIFS(%s,A{r})-COUNTIFS(%s,A{r},%s,Settings!$B$12)-COUNTIFS(%s,A{r},%s,Settings!$B$13))' % (LR('B'), LR('B'), LR('C'), LR('B'), LR('C'))}, extra=60 - len(codes), validations={1: ['Standard', 'Sliding scale', 'Other']})
lg = b2.sheet('Ledger'); b2.banner(lg, 'Fee ledger', 'One row per session or fee. Yellow = you type. Grey = calculated.', 1)
lrows = []; rn = random.Random(1206); months = [(2026, 9), (2026, 10), (2026, 11), (2026, 12)]
for (y, m) in months:
    for w in range(4):
        for ci, (code, cat, fee) in enumerate(codes[:5 if m > 9 else 4]):
            if rn.random() < .55:
                d = D(y, m, 1 + w * 7 + ci % 3); 
                if d > D(2026, 12, 5): continue
                due = fee; paid = due if rn.random() < .85 else (0 if rn.random() < .5 else round(due / 2, 2)); tp = 'Standard session' if cat == 'Standard' else 'Sliding-scale session'
                lrows.append([d, code, tp, due, paid if paid else None, rn.choice(['Card', 'Card', 'Bank transfer', 'Cash']) if paid else None])
for (d, code, due) in [(D(2026, 10, 14), 'C-002', 90), (D(2026, 11, 9), 'C-004', 90), (D(2026, 11, 23), 'C-002', 45)]:
    lrows.append([d, code, 'No-show fee' if due == 90 else 'Late-cancel fee', due, due if code == 'C-004' else None, 'Card' if code == 'C-004' else None])
lrows.sort(key=lambda r: r[0])
F = {6: '=IF(A{r}="","",D{r}-N(E{r}))', 7: '=IF(A{r}="","",IF(N(E{r})=0,IF(D{r}>0,"Unpaid","Paid"),IF(G{r}>0.005,"Part paid",IF(G{r}<-0.005,"Overpaid","Paid"))))', 8: '=IF(A{r}="","",YEAR(A{r})*100+MONTH(A{r}))'}
b2.table(lg, 5, 1, ['Date', 'Client code', 'Type', 'Fee due', 'Amount paid', 'Payment method', 'Outstanding', 'Status', 'Month'], lrows, [12, 13, 22, 11, 12, 15, 12, 11, 10], {0: 'yyyy-mm-dd', 3: MONEY, 4: MONEY, 6: MONEY, 8: '0000"-"00'}, F, extra=500 - len(lrows), validations={1: 'Clients!$A$6:$A$65', 2: 'Settings!$B$10:$B$14', 5: 'Settings!$B$17:$B$20'})
b2.cf_formula(lg, 'H6:H505', 'OR($H6="Unpaid",$H6="Part paid")')
mo = b2.sheet('Monthly'); b2.banner(mo, 'Monthly income', 'Months of the year on Settings.', 1)
b2.head(mo, 5, 1, ['Month', 'Sessions', 'Fees billed', 'Income received', 'Average fee per session', 'No-show and late-cancel fee income', 'Outstanding'], [12, 10, 13, 15, 16, 20, 13])
NS = 'SUMIFS(%s,%s,$A{r},%s,Settings!$B$12)+SUMIFS(%s,%s,$A{r},%s,Settings!$B$13)'
for k in range(12):
    r = 6 + k; fx = ['=Settings!$C$6*100+%d' % (k + 1), '=COUNTIFS(%s,$A%d)-COUNTIFS(%s,$A%d,%s,Settings!$B$12)-COUNTIFS(%s,$A%d,%s,Settings!$B$13)' % (LR('I'), r, LR('I'), r, LR('C'), LR('I'), r, LR('C')), '=SUMIFS(%s,%s,$A%d)' % (LR('D'), LR('I'), r), '=SUMIFS(%s,%s,$A%d)' % (LR('E'), LR('I'), r), '=IF(B%d>0,(SUMIFS(%s,%s,$A%d)-SUMIFS(%s,%s,$A%d,%s,Settings!$B$12)-SUMIFS(%s,%s,$A%d,%s,Settings!$B$13))/B%d,0)' % (r, LR('D'), LR('I'), r, LR('D'), LR('I'), r, LR('C'), LR('D'), LR('I'), r, LR('C'), r),
          '=SUMIFS(%s,%s,$A%d,%s,Settings!$B$12)+SUMIFS(%s,%s,$A%d,%s,Settings!$B$13)' % (LR('E'), LR('I'), r, LR('C'), LR('E'), LR('I'), r, LR('C')), '=C%d-D%d' % (r, r)]
    for j, f in enumerate(fx):
        x = mo.cell(r, 1 + j, f); x.border = BOX; x.fill = fill('F3F4F6'); x.number_format = ['0000"-"00', INT, MONEY0, MONEY0, MONEY, MONEY0, MONEY0][j]
mo.cell(18, 1, 'Year').font = Font(name=FONT, bold=True)
for j in range(2, 8):
    if j == 5: continue
    x = mo.cell(18, j, '=SUM(%s6:%s17)' % (CL(j), CL(j))); x.number_format = [None, INT, MONEY0, MONEY0, None, MONEY0, MONEY0][j - 1]; x.font = Font(name=FONT, bold=True); x.border = BOX
b2.bar(mo, 'I5', 'Income received by month', Reference(mo, min_col=1, min_row=6, max_row=17), Reference(mo, min_col=4, min_row=5, max_row=17), w=16, h=7.5)
ty = b2.sheet('Year Summary'); b2.banner(ty, 'Year summary', 'Totals for the year on Settings. Yellow = your expenses.', 1); ty.column_dimensions['A'].width = 40; ty.column_dimensions['B'].width = 16
ty.cell(5, 1, 'Income received').font = Font(name=FONT, bold=True); b2.calc(ty, 5, 2, '=Monthly!D18', MONEY0, bold=True)
ty.cell(6, 1, 'of which no-show and late-cancel fees'); b2.calc(ty, 6, 2, '=Monthly!F18', MONEY0)
ty.cell(8, 1, 'EXPENSES (you enter)').font = Font(name=FONT, bold=True, color='2F7D6D')
for i, (n, v) in enumerate([('Rent or room hire', 4800), ('Professional insurance', 600), ('Supervision and training', 900), ('Software and records', 300), ('Supplies and other', 250)]): ty.cell(9 + i, 1, n); b2.inp(ty, 9 + i, 2, v, MONEY0)
ty.cell(14, 1, 'Total expenses').font = Font(name=FONT, bold=True); b2.calc(ty, 14, 2, '=SUM(B9:B13)', MONEY0, bold=True)
ty.cell(16, 1, 'Net (income received - expenses)').font = Font(name=FONT, bold=True); b2.calc(ty, 16, 2, '=B5-B14', MONEY0, bold=True)
ty.cell(17, 1, 'Set-aside at your %'); b2.calc(ty, 17, 2, '=MAX(0,B16)*Settings!C7', MONEY0)
ty.cell(18, 1, 'Fees still outstanding'); b2.calc(ty, 18, 2, '=Monthly!G18', MONEY0)
ty.cell(20, 1, 'The set-aside is a placeholder percentage you choose. It is not a tax calculation.').font = Font(name=FONT, italic=True, size=10)
# expected
YEAR = 2026; billed = sum(r[3] for r in lrows if r[0].year == YEAR); recv = sum((r[4] or 0) for r in lrows if r[0].year == YEAR)
ns = sum((r[4] or 0) for r in lrows if r[0].year == YEAR and r[2] in ('No-show fee', 'Late-cancel fee')); sess = sum(1 for r in lrows if r[0].year == YEAR and r[2] not in ('No-show fee', 'Late-cancel fee'))
b2.check('Monthly', 'B18', sess, 0.001, 'sessions'); b2.check('Monthly', 'C18', billed, 0.001, 'billed'); b2.check('Monthly', 'D18', recv, 0.001, 'received'); b2.check('Monthly', 'F18', ns, 0.001, 'no-show income'); b2.check('Monthly', 'G18', billed - recv, 0.001, 'outstanding')
b2.check('Year Summary', 'B16', recv - 6850, 0.001, 'net'); b2.check('Year Summary', 'B17', max(0, recv - 6850) * .25, 0.001, 'set-aside')
c2 = {}; 
for r in lrows: c2[r[1]] = c2.get(r[1], 0) + r[3] - (r[4] or 0)
b2.check('Clients', 'F6', c2.get('C-001', 0), 0.001, 'C-001 balance'); b2.check('Clients', 'F8', c2.get('C-003', 0), 0.001, 'C-003 balance')
mrec = {}
for r in lrows: mrec[r[0].month] = mrec.get(r[0].month, 0) + (r[4] or 0)
b2.check('Monthly', 'D15', mrec.get(10, 0), 0.001, 'October received'); b2.check('Monthly', 'D16', mrec.get(11, 0), 0.001, 'November received')
p = b2.save(OUT); meta.append(dict(id=b2.id, title=b2.title, file=p, checks=b2.checks, na_ok=[], slug='private-pay-fee-ledger-and-monthly-income-sheet')); print('built', p)
json.dump(meta, open('meta.json', 'w'), default=str, indent=1)
