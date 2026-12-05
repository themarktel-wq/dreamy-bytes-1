# Lane D 2026-12-06 build3 spreadsheet: D12 Fee Separation and Receipt Ledger. usage: python3 laneD_s4.py <absolute outdir>  (writes meta.json in cwd)
import sys, os, json, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from xl import *
from openpyxl.styles import Protection
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
def dv_num(ws, rng, lo=0, hi=None):
    v = DataValidation(type='decimal', operator='between' if hi is not None else 'greaterThanOrEqual', formula1=str(lo), formula2=str(hi) if hi is not None else None, allow_blank=True)
    v.error = 'Enter a number'; v.showErrorMessage = True; ws.add_data_validation(v); v.add(rng)
def dv_list(ws, rng, src):
    v = DataValidation(type='list', formula1=src, allow_blank=True); v.error = 'Pick a value from the list'; v.showErrorMessage = True; ws.add_data_validation(v); v.add(rng)
def lock(bk):
    for ws in bk.wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if c.fill and c.fill.fgColor and c.fill.fgColor.rgb in ('00FFF4C2', 'FFFFF4C2'): c.protection = Protection(locked=False)
        ws.protection.sheet = True; ws.protection.formatColumns = False; ws.protection.formatRows = False
def widths(ws, w):
    for k, v in w.items(): ws.column_dimensions[k].width = v
def note(ws, r, c, t): ws.cell(r, c, t).font = Font(name=FONT, size=9, italic=True, color='6B7280')
NUM2 = '#,##0.00;[Red]-#,##0.00'
CASES, PAYS, REFS = 40, 150, 30
bk = Book('d20261206-D12', 'Fee Separation and Receipt Ledger', '#0F766E', '$15', 'Official fees, your service fee and add-ons on separate lines, with numbered receipts and a clear balance.')
bk.start('Keep official or embassy fees (passed on to the authority), your own service fee and optional add-ons on separate lines for every client. Issue numbered receipts, track installments, balances and overdue amounts, log refunds against the policy you wrote, and close the day with a cash-up and a monthly summary.',
  ['Settings: type your desk name, contact line, receipt prefix and your own refund and complaint policy text. Set the As-of date to today (or type =TODAY()).',
   'Cases: one row per client case. Enter the official fee, your service fee, add-ons (courier, photos, translation, other), any discount on your service fee and up to three installment dates and amounts.',
   'Payments: one row per payment received. Choose the case ID, the amount and how that amount is split between the official fee, your service fee and add-ons (the split must equal the amount). A receipt number is created for you.',
   'Receipt: pick a receipt number and print it. The refund policy text from Settings is printed on it.',
   'Refunds: log any refund with the reason and the policy clause you applied. Day End and Monthly: cash-up for the day and the month by category. Overdue: cases behind on installments.'],
  ['This is a record-keeping workbook. It does not say what fees you may charge, whether you need a licence or registration, or what a receipt must contain where you work. Check your local rules. Some places regulate visa or immigration consultants.',
   'If you refund a fee because part of the service is cancelled, also reduce that fee on the Cases sheet so the balance stays right. Refunds are logged separately and do not reopen a balance.',
   'The Refunds sheet warns if you refund an official fee that you marked as already paid to the authority. Check how your authority treats fees already paid.',
   'Sample clients and amounts are fictional. Use the same currency for every amount. The label on Settings is printed on receipts.'])
# ---------- Settings
st = bk.sheet('Settings'); widths(st, {'A': 3, 'B': 40, 'C': 70}); bk.banner(st, 'Settings', 'Yellow = you type.', 2, 2)
SET = [('Desk name', 'Sample Travel and Visa Help Desk', None), ('Address and contact line', '12 Example Road, Sample City   Tel 000-0000000', None), ('Receipt prefix', 'RCT-', None), ('First receipt number', 1, '0'), ('Refund number prefix', 'REF-', None),
       ('As-of date (type =TODAY() for live)', dt.date(2026, 12, 1), DATE), ('Currency label', 'PKR', None),
       ('Your refund and complaint policy (printed on receipts)', 'Example only: replace with your own written policy. Official fees already paid to the authority: describe here what happens. Service fee refunds: describe here when and how much. Complaints: contact [name / phone].', None)]
for i, (lab, v, f) in enumerate(SET):
    r = 6 + i; bk.label(st, r, 2, lab, bold=False); c = bk.inp(st, r, 3, v, f); c.alignment = Alignment(wrap_text=True, vertical='top')
st.row_dimensions[13].height = 80
S = {'desk': 'Settings!$C$6', 'addr': 'Settings!$C$7', 'pre': 'Settings!$C$8', 'first': 'Settings!$C$9', 'rpre': 'Settings!$C$10', 'asof': 'Settings!$C$11', 'cur': 'Settings!$C$12', 'pol': 'Settings!$C$13'}
# ---------- Cases
KEYS = ['id', 'name', 'phone', 'service', 'dest', 'opened', 'off', 'svc', 'cour', 'photo', 'trans', 'oth', 'disc', 'total', 'pta', 'i1d', 'i1a', 'i2d', 'i2a', 'i3d', 'i3a', 'paid', 'p_off', 'p_svc', 'p_add', 'refd', 'ref_off', 'balance', 'off_bal', 'due_td', 'overdue', 'next', 'status', 'ovidx']
L = {k: CL(2 + i) for i, k in enumerate(KEYS)}
cs = bk.sheet('Cases'); bk.banner(cs, 'Cases', 'One row per client case. Yellow = you type. Grey columns are formulas.', 2, 34)
HEAD = ['Case ID', 'Client', 'Phone', 'Service', 'Destination', 'Opened', 'Official fee (pass-through)', 'Service fee', 'Courier', 'Photos', 'Translation', 'Other add-ons', 'Discount on service fee', 'TOTAL DUE', 'Official fee paid to authority?', 'Inst. 1 due', 'Inst. 1 amount', 'Inst. 2 due', 'Inst. 2 amount', 'Inst. 3 due', 'Inst. 3 amount', 'Paid so far', 'Paid to official fee', 'Paid to service fee', 'Paid to add-ons', 'Refunded', 'of which official fee', 'BALANCE DUE', 'Official fee still to collect', 'Due to date (installments)', 'OVERDUE', 'Next installment due', 'Status', 'Overdue #']
bk.head(cs, 5, 2, HEAD)
for k in KEYS: cs.column_dimensions[L[k]].width = 14
widths(cs, {'A': 3, L['name']: 22, L['service']: 26, L['dest']: 16, L['status']: 15})
cs.row_dimensions[5].height = 45
for c in cs[5]: c.alignment = Alignment(wrap_text=True, vertical='center', horizontal='center')
CD = [  # id, name, phone, service, dest, opened, off, svc, cour, photo, trans, oth, disc, pta, i1d,i1a,i2d,i2a,i3d,i3a
 ('C001', 'Amina Khan', '0300-1110001', 'Visit visa support', 'UAE', d(2026, 11, 2), 350, 60, 10, 5, 0, 0, 0, 'Yes', d(2026, 11, 2), 225, d(2026, 11, 20), 200, None, None),
 ('C002', 'Bilal Ahmed', '0300-1110002', 'Appointment and form help', 'Schengen', d(2026, 11, 10), 90, 80, 10, 0, 25, 0, 10, 'No', d(2026, 11, 10), 100, d(2026, 12, 10), 95, None, None),
 ('C003', 'Sara Malik', '0300-1110003', 'Document check', 'Student visa', d(2026, 10, 15), 160, 120, 0, 5, 40, 0, 0, 'Yes', d(2026, 10, 15), 125, d(2026, 11, 15), 100, d(2026, 12, 15), 100),
 ('C004', 'Omar Raza', '0300-1110004', 'Visit visa support', 'UK', d(2026, 9, 20), 200, 50, 10, 0, 0, 0, 0, 'Yes', d(2026, 9, 20), 100, d(2026, 10, 20), 160, None, None),
 ('C005', 'Hina Qureshi', '0300-1110005', 'Tourist visa support', 'Turkey', d(2026, 11, 25), 180, 70, 10, 5, 0, 0, 0, 'No', d(2026, 12, 20), 265, None, None, None, None)]
INK = ['id', 'name', 'phone', 'service', 'dest', 'opened', 'off', 'svc', 'cour', 'photo', 'trans', 'oth', 'disc', 'pta', 'i1d', 'i1a', 'i2d', 'i2a', 'i3d', 'i3a']
FM = {'opened': DATE, 'off': NUM2, 'svc': NUM2, 'cour': NUM2, 'photo': NUM2, 'trans': NUM2, 'oth': NUM2, 'disc': NUM2, 'i1d': DATE, 'i1a': NUM2, 'i2d': DATE, 'i2a': NUM2, 'i3d': DATE, 'i3a': NUM2}
PR = lambda col: 'Payments!$%s$6:$%s$%d' % (col, col, 5 + PAYS); RR = lambda col: 'Refunds!$%s$6:$%s$%d' % (col, col, 5 + REFS)
for n in range(CASES):
    r = 6 + n; v = CD[n] if n < len(CD) else (None,) * 20
    for k, val in zip(INK, v): bk.inp(cs, r, 2 + KEYS.index(k), val, FM.get(k))
    c = lambda k: '%s%d' % (L[k], r); idc = c('id')
    def F(k, fx, fmt=NUM2, bold=False): bk.calc(cs, r, 2 + KEYS.index(k), fx, fmt, bold=bold)
    F('total', '=IF(%s="","",%s+%s+%s+%s+%s+%s-%s)' % (idc, c('off'), c('svc'), c('cour'), c('photo'), c('trans'), c('oth'), c('disc')), bold=True)
    F('paid', '=IF(%s="","",SUMIF(%s,%s,%s))' % (idc, PR('D'), idc, PR('F')))
    F('p_off', '=IF(%s="","",SUMIF(%s,%s,%s))' % (idc, PR('D'), idc, PR('G'))); F('p_svc', '=IF(%s="","",SUMIF(%s,%s,%s))' % (idc, PR('D'), idc, PR('H'))); F('p_add', '=IF(%s="","",SUMIF(%s,%s,%s))' % (idc, PR('D'), idc, PR('I')))
    F('refd', '=IF(%s="","",SUMIF(%s,%s,%s))' % (idc, RR('D'), idc, RR('F')))
    F('ref_off', '=IF(%s="","",SUMIFS(%s,%s,%s,%s,"Official fee"))' % (idc, RR('F'), RR('D'), idc, RR('G')))
    F('balance', '=IF(%s="","",ROUND(%s-%s,2))' % (idc, c('total'), c('paid')), bold=True)
    F('off_bal', '=IF(%s="","",ROUND(%s-(%s-%s),2))' % (idc, c('off'), c('p_off'), c('ref_off')))
    dd = '+'.join('IF(AND(ISNUMBER(%s),%s<=%s),N(%s),0)' % (c('i%dd' % i), c('i%dd' % i), S['asof'], c('i%da' % i)) for i in (1, 2, 3))
    F('due_td', '=IF(%s="","",%s)' % (idc, dd))
    F('overdue', '=IF(%s="","",IF(%s<=0.005,0,MAX(0,ROUND(%s-%s,2))))' % (idc, c('balance'), c('due_td'), c('paid')), bold=True)
    nx = ','.join('IF(AND(ISNUMBER(%s),%s>%s),%s,9E+99)' % (c('i%dd' % i), c('i%dd' % i), S['asof'], c('i%dd' % i)) for i in (1, 2, 3))
    F('next', '=IF(%s="","",IF(%s<=0.005,"",IF(MIN(%s)>=9E+99,"",MIN(%s))))' % (idc, c('balance'), nx, nx), DATE)
    F('status', '=IF(%s="","",IF(%s=0,"No fees entered",IF(%s<=0.005,"Paid in full",IF(%s>0,"Overdue","Open"))))' % (idc, c('total'), c('balance'), c('overdue')), None)
    F('ovidx', '=IF(%s="","",IF(%s>0,COUNTIF($%s$6:%s,">0"),""))' % (idc, c('overdue'), L['overdue'], c('overdue')), '0')
dv_num(cs, '%s6:%s%d' % (L['off'], L['disc'], 5 + CASES), 0); dv_list(cs, '%s6:%s%d' % (L['pta'], L['pta'], 5 + CASES), '"Yes,No"')
bk.cf_formula(cs, '%s6:%s%d' % (L['status'], L['status'], 5 + CASES), '%s6="Overdue"' % L['status']); cs.freeze_panes = 'D6'
# ---------- Payments
py = bk.sheet('Payments'); widths(py, {'A': 3, 'B': 13, 'C': 13, 'D': 10, 'E': 22, 'F': 13, 'G': 13, 'H': 13, 'I': 13, 'J': 18, 'K': 15, 'L': 26}); bk.banner(py, 'Payments', 'One row per payment. The split must equal the amount. Receipt numbers are automatic.', 2, 11)
bk.head(py, 5, 2, ['Receipt no.', 'Date', 'Case ID', 'Client', 'Amount received', 'to Official fee', 'to Service fee', 'to Add-ons', 'Split check', 'Method', 'Note'])
PD = [(d(2026, 9, 20), 'C004', 100, 100, 0, 0, 'Cash'), (d(2026, 10, 15), 'C003', 125, 125, 0, 0, 'Cash'), (d(2026, 10, 25), 'C004', 80, 60, 20, 0, 'Bank transfer'), (d(2026, 11, 2), 'C001', 225, 200, 20, 5, 'Cash'),
      (d(2026, 11, 10), 'C002', 100, 90, 10, 0, 'Card'), (d(2026, 11, 20), 'C001', 200, 150, 40, 10, 'Bank transfer'), (d(2026, 11, 20), 'C003', 50, 35, 15, 0, 'Bank transfer'), (d(2026, 11, 25), 'C005', 65, 0, 50, 15, 'Cash')]
for n in range(PAYS):
    r = 6 + n; v = PD[n] if n < len(PD) else (None,) * 7
    bk.calc(py, r, 2, '=IF(D%d="","",%s&TEXT(%s+ROW()-6,"00000"))' % (r, S['pre'], S['first']))
    bk.inp(py, r, 3, v[0], DATE); bk.inp(py, r, 4, v[1])
    bk.calc(py, r, 5, '=IF(D%d="","",IFERROR(INDEX(Cases!$%s$6:$%s$%d,MATCH(D%d,Cases!$B$6:$B$%d,0)),"Case not found"))' % (r, L['name'], L['name'], 5 + CASES, r, 5 + CASES))
    bk.inp(py, r, 6, v[2], NUM2); bk.inp(py, r, 7, v[3], NUM2); bk.inp(py, r, 8, v[4], NUM2); bk.inp(py, r, 9, v[5], NUM2)
    bk.calc(py, r, 10, '=IF(D%d="","",IF(ABS(N(G%d)+N(H%d)+N(I%d)-N(F%d))<0.005,"OK","Split <> amount"))' % (r, r, r, r, r)); bk.inp(py, r, 11, v[6]); bk.inp(py, r, 12, None)
dv_list(py, 'D6:D%d' % (5 + PAYS), '=Cases!$B$6:$B$%d' % (5 + CASES)); dv_list(py, 'K6:K%d' % (5 + PAYS), '"Cash,Card,Bank transfer,Other"'); dv_num(py, 'F6:I%d' % (5 + PAYS), 0)
bk.cf_formula(py, 'J6:J%d' % (5 + PAYS), 'AND(J6<>"",J6<>"OK")'); bk.cf_formula(py, 'E6:E%d' % (5 + PAYS), 'E6="Case not found"'); py.freeze_panes = 'C6'
# ---------- Refunds
rf = bk.sheet('Refunds'); widths(rf, {'A': 3, 'B': 12, 'C': 13, 'D': 10, 'E': 22, 'F': 13, 'G': 15, 'H': 15, 'I': 30, 'J': 22, 'K': 16, 'L': 42}); bk.banner(rf, 'Refunds', 'Log every refund with its reason and the clause of YOUR policy you applied.', 2, 11)
bk.head(rf, 5, 2, ['Refund no.', 'Date', 'Case ID', 'Client', 'Amount refunded', 'Refund of', 'Method', 'Reason', 'Policy clause applied', 'Approved by', 'Check'])
RD = [(d(2026, 11, 5), 'C004', 20, 'Service fee', 'Cash', 'Part of service not completed', 'Clause 3', 'Owner'), (d(2026, 11, 25), 'C001', 25, 'Official fee', 'Bank transfer', 'Duplicate payment by client', 'Clause 4', 'Owner')]
CAT = {'Official fee': 'p_off', 'Service fee': 'p_svc', 'Add-ons': 'p_add'}
for n in range(REFS):
    r = 6 + n; v = RD[n] if n < len(RD) else (None,) * 8
    bk.calc(rf, r, 2, '=IF(D%d="","",%s&TEXT(ROW()-5,"0000"))' % (r, S['rpre'])); bk.inp(rf, r, 3, v[0], DATE); bk.inp(rf, r, 4, v[1])
    bk.calc(rf, r, 5, '=IF(D%d="","",IFERROR(INDEX(Cases!$%s$6:$%s$%d,MATCH(D%d,Cases!$B$6:$B$%d,0)),"Case not found"))' % (r, L['name'], L['name'], 5 + CASES, r, 5 + CASES))
    bk.inp(rf, r, 6, v[2], NUM2); bk.inp(rf, r, 7, v[3]); bk.inp(rf, r, 8, v[4]); bk.inp(rf, r, 9, v[5]); bk.inp(rf, r, 10, v[6]); bk.inp(rf, r, 11, v[7])
    m = 'MATCH(D%d,Cases!$B$6:$B$%d,0)' % (r, 5 + CASES)
    paidcat = 'IF(G%d="Official fee",INDEX(Cases!$%s$6:$%s$%d,%s),IF(G%d="Service fee",INDEX(Cases!$%s$6:$%s$%d,%s),INDEX(Cases!$%s$6:$%s$%d,%s)))' % (r, L['p_off'], L['p_off'], 5 + CASES, m, r, L['p_svc'], L['p_svc'], 5 + CASES, m, L['p_add'], L['p_add'], 5 + CASES, m)
    bk.calc(rf, r, 12, '=IF(D%d="","",IF(ISNA(%s),"Case not found",IF(OR(G%d="",F%d=""),"Enter amount and what was refunded",IF(SUMIFS($F$6:$F$%d,$D$6:$D$%d,D%d,$G$6:$G$%d,G%d)-%s>0.005,"Refund exceeds amount paid for this item",IF(AND(G%d="Official fee",INDEX(Cases!$%s$6:$%s$%d,%s)="Yes"),"Check: official fee marked as already paid to authority","OK")))))' % (r, m, r, r, 5 + REFS, 5 + REFS, r, 5 + REFS, r, paidcat, r, L['pta'], L['pta'], 5 + CASES, m))
dv_list(rf, 'D6:D%d' % (5 + REFS), '=Cases!$B$6:$B$%d' % (5 + CASES)); dv_list(rf, 'G6:G%d' % (5 + REFS), '"Official fee,Service fee,Add-ons"'); dv_list(rf, 'H6:H%d' % (5 + REFS), '"Cash,Card,Bank transfer,Other"'); dv_num(rf, 'F6:F%d' % (5 + REFS), 0)
bk.cf_formula(rf, 'L6:L%d' % (5 + REFS), 'AND(L6<>"",L6<>"OK")')
# ---------- Receipt
rc = bk.sheet('Receipt'); widths(rc, {'A': 3, 'B': 46, 'C': 30, 'D': 22}); bk.banner(rc, 'Receipt', 'Pick a receipt number, then print this sheet.', 2, 3)
bk.label(rc, 5, 2, 'Receipt number'); bk.inp(rc, 5, 3, 'RCT-00006'); dv_list(rc, 'C5', '=Payments!$B$6:$B$%d' % (5 + PAYS))
M = 'MATCH($C$5,Payments!$B$6:$B$%d,0)' % (5 + PAYS)
PX = lambda col: 'IFERROR(INDEX(Payments!$%s$6:$%s$%d,%s),"")' % (col, col, 5 + PAYS, M)
CM = lambda k: 'IFERROR(INDEX(Cases!$%s$6:$%s$%d,MATCH(%s,Cases!$B$6:$B$%d,0)),"")' % (L[k], L[k], 5 + CASES, PX('D'), 5 + CASES)
RCR = [('Desk', '=%s' % S['desk'], None), ('Contact', '=%s' % S['addr'], None), ('Receipt no.', '=IFERROR(INDEX(Payments!$B$6:$B$%d,%s),"Not found")' % (5 + PAYS, M), None), ('Date', '=%s' % PX('C'), DATE), ('Received from', '=%s' % PX('E'), None), ('Case ID', '=%s' % PX('D'), None),
       ('Service', '=%s' % CM('service'), None), ('Destination', '=%s' % CM('dest'), None), ('Amount received', '=%s' % PX('F'), NUM2), ('  applied to official fee (passed to authority)', '=%s' % PX('G'), NUM2), ('  applied to service fee', '=%s' % PX('H'), NUM2),
       ('  applied to add-ons', '=%s' % PX('I'), NUM2), ('Payment method', '=%s' % PX('K'), None), ('Currency', '=%s' % S['cur'], None), ('', None, None), ('Case total due', '=%s' % CM('total'), NUM2), ('Paid to date (all receipts)', '=%s' % CM('paid'), NUM2), ('Balance still due', '=%s' % CM('balance'), NUM2)]
for i, (lab, fx, f) in enumerate(RCR):
    r = 7 + i
    if lab: bk.label(rc, r, 2, lab, bold=not lab.startswith(' '))
    if fx: bk.calc(rc, r, 3, fx, f, bold=lab in ('Amount received', 'Balance still due'))
bk.label(rc, 26, 2, 'Refund and complaint policy'); pc = bk.calc(rc, 27, 2, '=%s' % S['pol']); rc.merge_cells('B27:D27'); pc.alignment = Alignment(wrap_text=True, vertical='top'); rc.row_dimensions[27].height = 90
rc.cell(29, 2, 'Received by: ____________________      Client: ____________________').font = Font(name=FONT, size=11)
note(rc, 31, 2, 'A record of money received, not a guarantee of any outcome.')
rc.print_area = 'B2:D31'; rc.fit_one = True
# ---------- Day End
de = bk.sheet('Day End'); widths(de, {'A': 3, 'B': 32, 'C': 16, 'D': 16, 'E': 16}); bk.banner(de, 'Day End', 'Cash-up for one day.', 2, 4)
bk.label(de, 5, 2, 'Date'); bk.inp(de, 5, 3, d(2026, 11, 2), DATE); bk.label(de, 6, 2, 'Opening cash float'); bk.inp(de, 6, 3, 100, NUM2)
bk.head(de, 8, 2, ['Method', 'Payments', 'Refunds paid out', 'Net'])
for i, mth in enumerate(['Cash', 'Card', 'Bank transfer', 'Other']):
    r = 9 + i; bk.label(de, r, 2, mth, bold=False)
    bk.calc(de, r, 3, '=SUMIFS(%s,%s,$C$5,%s,B%d)' % (PR('F'), PR('C'), PR('K'), r), NUM2); bk.calc(de, r, 4, '=SUMIFS(%s,%s,$C$5,%s,B%d)' % (RR('F'), RR('C'), RR('H'), r), NUM2); bk.calc(de, r, 5, '=C%d-D%d' % (r, r), NUM2)
bk.label(de, 13, 2, 'Total', bold=True)
for j, col in enumerate('CDE'): bk.calc(de, 13, 3 + j, '=SUM(%s9:%s12)' % (col, col), NUM2, bold=True)
bk.label(de, 15, 2, 'Receipts issued today'); bk.calc(de, 15, 3, '=COUNTIFS(%s,$C$5,%s,">0")' % (PR('C'), PR('F')), INT)
bk.label(de, 16, 2, 'Expected cash in drawer'); bk.calc(de, 16, 3, '=C6+E9', NUM2, bold=True)
bk.label(de, 17, 2, 'Cash counted'); bk.inp(de, 17, 3, 325, NUM2)
bk.label(de, 18, 2, 'Difference (counted - expected)'); bk.calc(de, 18, 3, '=C17-C16', NUM2, bold=True); bk.cf_neg(de, 'C18')
# ---------- Monthly
mo = bk.sheet('Monthly'); widths(mo, {'A': 3, 'B': 14, 'C': 15, 'D': 15, 'E': 15, 'F': 15, 'G': 15, 'H': 15, 'I': 12}); bk.banner(mo, 'Monthly summary', 'Collected by category, refunds and net, for the year you type.', 2, 8)
bk.label(mo, 5, 2, 'Year'); bk.inp(mo, 5, 3, 2026, '0')
bk.head(mo, 7, 2, ['Month', 'Collected', 'to Official fee', 'to Service fee', 'to Add-ons', 'Refunds', 'Net collected', 'Receipts'])
for m_ in range(1, 13):
    r = 7 + m_; lo = 'DATE($C$5,%d,1)' % m_; hi = 'DATE($C$5,%d,1)' % (m_ + 1) if m_ < 12 else 'DATE($C$5+1,1,1)'
    bk.calc(mo, r, 2, '=%s' % lo, 'mmm yyyy')
    for j, col in enumerate('FGHI'): bk.calc(mo, r, 3 + j, '=SUMIFS(%s,%s,">="&B%d,%s,"<"&%s)' % (PR(col), PR('C'), r, PR('C'), hi), NUM2)
    bk.calc(mo, r, 7, '=SUMIFS(%s,%s,">="&B%d,%s,"<"&%s)' % (RR('F'), RR('C'), r, RR('C'), hi), NUM2); bk.calc(mo, r, 8, '=C%d-G%d' % (r, r), NUM2, bold=True)
    bk.calc(mo, r, 9, '=COUNTIFS(%s,">="&B%d,%s,"<"&%s,%s,">0")' % (PR('C'), r, PR('C'), hi, PR('F')), INT)
bk.label(mo, 20, 2, 'Year total', bold=True)
for j, col in enumerate('CDEFGHI'): bk.calc(mo, 20, 3 + j, '=SUM(%s8:%s19)' % (col, col), NUM2 if col != 'I' else INT, bold=True)
# ---------- Overdue
ov = bk.sheet('Overdue'); widths(ov, {'A': 3, 'B': 6, 'C': 10, 'D': 22, 'E': 16, 'F': 15, 'G': 15, 'H': 15}); bk.banner(ov, 'Overdue', 'Cases behind on installments as of the Settings date. Filled in automatically.', 2, 7)
bk.head(ov, 5, 2, ['#', 'Case ID', 'Client', 'Phone', 'Overdue amount', 'Balance due', 'Next due'])
for k in range(1, 31):
    r = 5 + k; mm = 'MATCH($B%d,Cases!$%s$6:$%s$%d,0)' % (r, L['ovidx'], L['ovidx'], 5 + CASES)
    ov.cell(r, 2, k).font = Font(name=FONT, size=10, color='6B7280')
    for j, (key, fmt) in enumerate([('id', None), ('name', None), ('phone', None), ('overdue', NUM2), ('balance', NUM2), ('next', DATE)]):
        bk.calc(ov, r, 3 + j, '=IFERROR(INDEX(Cases!$%s$6:$%s$%d,%s),"")' % (L[key], L[key], 5 + CASES, mm), fmt, shade=False)
bk.label(ov, 37, 2, 'Total overdue', bold=True); bk.calc(ov, 37, 6, '=SUM(F6:F35)', NUM2, bold=True)
# ---------- expected values (hand computed in Python)
pays = [('RCT-%05d' % (i + 1),) + p for i, p in enumerate(PD)]
cases = {c[0]: c for c in CD}
def tot(c): return c[6] + c[7] + c[8] + c[9] + c[10] + c[11] - c[12]
def paid(cid, idx=None): return sum((p[3] if idx is None else p[idx]) for p in pays if p[2] == cid)
asof = d(2026, 12, 1)
EXP = {}
res = {}
for i, cid in enumerate(['C001', 'C002', 'C003', 'C004', 'C005']):
    c = cases[cid]; t = tot(c); pd_ = paid(cid); bal = t - pd_
    dtd = sum(a for dd_, a in ((c[14], c[15]), (c[16], c[17]), (c[18], c[19])) if dd_ and dd_ <= asof and a)
    od = 0 if bal <= 0.005 else max(0, dtd - pd_)
    futs = [dd_ for dd_ in (c[14], c[16], c[18]) if dd_ and dd_ > asof]
    nxt = (min(futs) - d(1899, 12, 30)).days if (futs and bal > 0.005) else ''
    stat = 'Paid in full' if bal <= 0.005 else ('Overdue' if od > 0 else 'Open')
    r = 6 + i; res[cid] = (t, pd_, bal, od, nxt, stat)
    for key, val in (('total', t), ('paid', pd_), ('balance', bal), ('overdue', od), ('status', stat), ('p_off', paid(cid, 4)), ('p_svc', paid(cid, 5)), ('p_add', paid(cid, 6))): EXP[('Cases', '%s%d' % (L[key], r))] = val
    if nxt != '': EXP[('Cases', '%s%d' % (L['next'], r))] = nxt
EXP[('Cases', '%s6' % L['refd'])] = 25; EXP[('Cases', '%s9' % L['refd'])] = 20; EXP[('Cases', '%s6' % L['ref_off'])] = 25; EXP[('Cases', '%s6' % L['off_bal'])] = 350 - (350 - 25)
EXP[('Cases', '%s9' % L['off_bal'])] = 200 - 160; EXP[('Cases', '%s9' % L['ovidx'])] = 2; EXP[('Cases', '%s8' % L['ovidx'])] = 1
EXP.update({('Payments', 'B6'): 'RCT-00001', ('Payments', 'B13'): 'RCT-00008', ('Payments', 'E9'): 'Amina Khan', ('Payments', 'J6'): 'OK', ('Refunds', 'B7'): 'REF-0002', ('Refunds', 'L6'): 'OK', ('Refunds', 'L7'): 'Check: official fee marked as already paid to authority',
  ('Receipt', 'C9'): 'RCT-00006', ('Receipt', 'C10'): (d(2026, 11, 20) - d(1899, 12, 30)).days, ('Receipt', 'C11'): 'Amina Khan', ('Receipt', 'C15'): 200, ('Receipt', 'C16'): 150, ('Receipt', 'C17'): 40, ('Receipt', 'C18'): 10, ('Receipt', 'C22'): 425, ('Receipt', 'C23'): 425, ('Receipt', 'C24'): 0,
  ('Day End', 'C9'): 225, ('Day End', 'C13'): 225, ('Day End', 'C15'): 1, ('Day End', 'C16'): 325, ('Day End', 'C18'): 0,
  ('Monthly', 'C18'): 640, ('Monthly', 'D18'): 475, ('Monthly', 'E18'): 135, ('Monthly', 'F18'): 30, ('Monthly', 'G18'): 45, ('Monthly', 'H18'): 595, ('Monthly', 'I18'): 5, ('Monthly', 'C17'): 205, ('Monthly', 'C16'): 100, ('Monthly', 'D16'): 100, ('Monthly', 'C20'): 640 + 205 + 100, ('Monthly', 'H20'): 640 + 205 + 100 - 45, ('Monthly', 'C19'): 0,
  ('Overdue', 'C6'): 'C003', ('Overdue', 'F6'): res['C003'][3], ('Overdue', 'C7'): 'C004', ('Overdue', 'F7'): res['C004'][3], ('Overdue', 'F37'): res['C003'][3] + res['C004'][3]})
for (s, c), v in EXP.items(): bk.check(s, c, v if isinstance(v, str) else round(v, 6), 0.001, 'hand-computed in Python from the 5 sample cases')
lock(bk); p = bk.save(OUT)
json.dump([{'id': bk.id, 'file': p, 'checks': bk.checks, 'na_ok': []}], open('meta.json', 'w'), indent=1, default=str)
print('built', res)
