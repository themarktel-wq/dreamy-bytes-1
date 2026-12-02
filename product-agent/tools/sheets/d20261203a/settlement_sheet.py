# Dispatcher Weekly Settlement Sheet. usage: python3 settlement_sheet.py <outdir>
import sys, os, subprocess, shutil, math, datetime
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date; W1 = D(2026, 11, 23); W2 = D(2026, 11, 30)
# truck, carrier, fee type, fee value, weekly tech fee
TRUCKS = [('Truck 101', 'SAMPLE Carrier A', 'Percent', 0.08, 0), ('Truck 202', 'SAMPLE Carrier B', 'Flat', 350, 25)]
# week, truck, ref, loaded miles, deadhead miles, gross
LOADS = [(W1, 'Truck 101', 'L-1001', 620, 40, 2000), (W1, 'Truck 101', 'L-1002', 710, 55, 2200), (W1, 'Truck 101', 'L-1003', 480, 20, 1800), (W2, 'Truck 101', 'L-1004', 900, 90, 2900), (W2, 'Truck 101', 'L-1005', 350, 10, 1100),
         (W1, 'Truck 202', 'L-2001', 800, 120, 2400), (W1, 'Truck 202', 'L-2002', 450, 30, 1300), (W2, 'Truck 202', 'L-2003', 1000, 60, 3100), (W2, 'Truck 202', 'L-2004', 520, 80, 1500), (W2, 'Truck 202', 'L-2005', 300, 15, 900)]
EXP = [(W1, 'Truck 101', 'Fuel', 1180), (W1, 'Truck 101', 'Tolls', 75), (W1, 'Truck 101', 'Repairs', 220), (W2, 'Truck 101', 'Fuel', 760), (W2, 'Truck 101', 'Tolls', 40), (W1, 'Truck 202', 'Fuel', 690), (W1, 'Truck 202', 'Other', 60), (W2, 'Truck 202', 'Fuel', 1310), (W2, 'Truck 202', 'Tolls', 150), (W2, 'Truck 202', 'Repairs', 480)]
DEF = dict(atri=2.336, trucks=TRUCKS, loads=LOADS, exp=EXP)
def model(v, truck, week):
    t = [x for x in v['trucks'] if x[0] == truck]; t = t[0] if t else None
    ls = [l for l in v['loads'] if l[1] == truck and l[0] == week]; es = [e for e in v['exp'] if e[1] == truck and e[0] == week]
    gross = sum(l[5] for l in ls); lm = sum(l[3] for l in ls); dm = sum(l[4] for l in ls); miles = lm + dm
    fee = 0
    if t: fee = (gross * t[3] if t[2] == 'Percent' else t[3]) + t[4]
    ex = {k: sum(e[3] for e in es if e[2] == k) for k in ('Fuel', 'Tolls', 'Repairs', 'Other')}; exp_total = sum(ex.values())
    ded = fee + exp_total; net = gross - ded
    return dict(n=len(ls), gross=gross, lm=lm, dm=dm, miles=miles, fee=fee, ex=ex, exp=exp_total, ded=ded, net=net, cpm=exp_total / miles if miles > 0 else 0, cpm_fee=ded / miles if miles > 0 else 0, npm=net / miles if miles > 0 else 0, gpm=gross / miles if miles > 0 else 0, diff=(exp_total / miles - v['atri']) if miles > 0 else 0, loads=ls)
def build(v, name, truck, week):
    bk = Book('settle', 'Dispatcher Weekly Settlement Sheet', '#1971c2', 24, 'Weekly statement per truck: gross, fee, deductions, net')
    bk.start('Gives an independent dispatcher a clean weekly settlement per truck to send to the owner-operator: the loads, gross, your dispatch fee, fuel, tolls and other deductions, the net to the carrier, and the week\'s cost per mile next to a reference figure you can edit.',
             ['Trucks tab: list each truck with the carrier name, fee type (Percent of gross or Flat per week), the fee value and any weekly tech fee.', 'Loads tab: one row per load with the week (the Monday date), truck, load reference, loaded miles, deadhead miles and gross.', 'Expenses tab: fuel, tolls, repairs and other deductions by week and truck.', 'Settlement tab: pick a truck and a week and print or save the statement as PDF.', 'The sample trucks, carriers and loads are fictional: delete them before use.'],
             ['The reference cost per mile (default 2.336, the ATRI 2025 industry average reported in 2026) is only a comparison: change it to any figure you trust. Small carriers\' costs differ.', 'Cost per mile here = expenses (fuel, tolls, repairs, other) / total miles including deadhead. The cost-per-mile-with-fee line adds your dispatch and tech fee.', 'Check fee terms against your written agreement. This is a record-keeping tool, not accounting or legal advice.'])
    tr = bk.sheet('Trucks'); bk.banner(tr, 'Trucks', 'Yellow = you type. Up to 10 trucks.', 1)
    bk.table(tr, 5, 1, ['Truck', 'Carrier', 'Fee type', 'Fee value (percent as 8% or flat amount)', 'Weekly tech fee'], [list(t) for t in v['trucks']], [16, 26, 12, 22, 14], {3: '0.00##', 4: MONEY}, {}, extra=10 - len(v['trucks']), validations={2: ['Percent', 'Flat']})
    tr.row_dimensions[5].height = 44
    ld = bk.sheet('Loads'); bk.banner(ld, 'Loads', 'One row per load. Week = the Monday of that week.', 1)
    bk.table(ld, 5, 1, ['Week (Monday)', 'Truck', 'Load ref', 'Loaded miles', 'Deadhead miles', 'Gross', 'Key', 'Row in statement'], [list(l) for l in v['loads']], [14, 16, 12, 12, 12, 12, 24, 10], {0: 'yyyy-mm-dd', 3: INT, 4: INT, 5: MONEY}, {6: '=IF(OR(A{r}="",B{r}=""),"",B{r}&"|"&TEXT(A{r},"yyyy-mm-dd"))', 7: '=IF(G{r}="","",G{r}&"|"&COUNTIF($G$6:G{r},G{r}))'}, extra=200 - len(v['loads']), validations={1: 'Trucks!$A$6:$A$15'})
    ex = bk.sheet('Expenses'); bk.banner(ex, 'Expenses and deductions', 'Fuel, tolls, repairs and other, by week and truck.', 1)
    bk.table(ex, 5, 1, ['Week (Monday)', 'Truck', 'Type', 'Amount'], [list(e) for e in v['exp']], [14, 16, 12, 12], {0: 'yyyy-mm-dd', 3: MONEY}, {}, extra=200 - len(v['exp']), validations={1: 'Trucks!$A$6:$A$15', 2: ['Fuel', 'Tolls', 'Repairs', 'Other']})
    st = bk.sheet('Settlement'); st.column_dimensions['A'].width = 3
    for c, w in zip('BCDEFG', [30, 16, 14, 14, 14, 14]): st.column_dimensions[c].width = w
    bk.banner(st, 'Weekly settlement', 'Pick a truck and the Monday of the week. Print or save as PDF.', 2)
    bk.label(st, 5, 2, 'Truck', bold=True); bk.inp(st, 5, 3, truck); bk.label(st, 6, 2, 'Week (Monday date)', bold=True); bk.inp(st, 6, 3, week, 'yyyy-mm-dd')
    dv = DataValidation(type='list', formula1='Trucks!$A$6:$A$15', allow_blank=False); st.add_data_validation(dv); dv.add('C5')
    bk.label(st, 7, 2, 'Carrier', bold=False); bk.calc(st, 7, 3, '=IFERROR(INDEX(Trucks!$B$6:$B$15,MATCH(C5,Trucks!$A$6:$A$15,0)),"")', None)
    bk.label(st, 8, 2, 'Reference cost per mile (editable)', bold=False); bk.inp(st, 8, 3, v['atri'], '0.000')
    bk.label(st, 10, 2, 'LOADS THIS WEEK', color='1971C2', size=11); bk.head(st, 11, 2, ['Load', 'Loaded miles', 'Deadhead miles', 'Gross'])
    st.cell(9, 2, 'Key').font = Font(name=FONT, size=8, color='9CA3AF'); k = st.cell(9, 3, '=C5&"|"&TEXT(C6,"yyyy-mm-dd")'); k.font = Font(name=FONT, size=8, color='9CA3AF')
    for i in range(15):
        r = 12 + i; look = '$C$9&"|"&%d' % (i + 1)
        for col, src, fm in ((2, 'C', None), (3, 'D', INT), (4, 'E', INT), (5, 'F', MONEY)):
            x = st.cell(r, col, '=IFERROR(INDEX(Loads!$%s$6:$%s$205,MATCH(%s,Loads!$H$6:$H$205,0)),"")' % (src, src, look)); x.font = Font(name=FONT, size=10); x.border = BOX
            if fm: x.number_format = fm
    S = {}
    def row(r, lab, f, fm, key, bold=False):
        bk.label(st, r, 2, lab, bold=bold); bk.calc(st, r, 3, f, fm, bold=bold); S[key] = 'C%d' % r
    row(29, 'Loads', '=COUNTIFS(Loads!$B$6:$B$205,C5,Loads!$A$6:$A$205,C6)', INT, 'n')
    row(30, 'Gross', '=SUMIFS(Loads!$F$6:$F$205,Loads!$B$6:$B$205,C5,Loads!$A$6:$A$205,C6)', MONEY, 'gross', True)
    row(31, 'Dispatch fee (percent or flat, plus tech fee)', '=IFERROR(IF(INDEX(Trucks!$C$6:$C$15,MATCH(C5,Trucks!$A$6:$A$15,0))="Percent",C30*INDEX(Trucks!$D$6:$D$15,MATCH(C5,Trucks!$A$6:$A$15,0)),INDEX(Trucks!$D$6:$D$15,MATCH(C5,Trucks!$A$6:$A$15,0)))+N(INDEX(Trucks!$E$6:$E$15,MATCH(C5,Trucks!$A$6:$A$15,0))),0)', MONEY, 'fee')
    for r, typ in ((32, 'Fuel'), (33, 'Tolls'), (34, 'Repairs'), (35, 'Other')): row(r, typ, '=SUMIFS(Expenses!$D$6:$D$205,Expenses!$B$6:$B$205,$C$5,Expenses!$A$6:$A$205,$C$6,Expenses!$C$6:$C$205,"%s")' % typ, MONEY, typ.lower())
    row(36, 'Expenses (fuel, tolls, repairs, other)', '=SUM(C32:C35)', MONEY, 'exp'); row(37, 'Total deductions (fee + expenses)', '=C31+C36', MONEY, 'ded'); row(38, 'NET TO CARRIER', '=C30-C37', MONEY, 'net', True)
    row(40, 'Loaded miles', '=SUMIFS(Loads!$D$6:$D$205,Loads!$B$6:$B$205,C5,Loads!$A$6:$A$205,C6)', INT, 'lm'); row(41, 'Deadhead miles', '=SUMIFS(Loads!$E$6:$E$205,Loads!$B$6:$B$205,C5,Loads!$A$6:$A$205,C6)', INT, 'dm'); row(42, 'Total miles', '=C40+C41', INT, 'miles')
    row(43, 'Gross per mile', '=IF(C42>0,C30/C42,0)', MONEY, 'gpm'); row(44, 'Cost per mile (expenses only)', '=IF(C42>0,C36/C42,0)', MONEY, 'cpm', True); row(45, 'Cost per mile including dispatch fee', '=IF(C42>0,C37/C42,0)', MONEY, 'cpm_fee'); row(46, 'Net per mile', '=IF(C42>0,C38/C42,0)', MONEY, 'npm')
    row(47, 'Cost per mile minus reference', '=IF(C42>0,C44-C8,0)', '+0.000;-0.000;0.000', 'diff')
    st.cell(49, 2, 'Record-keeping statement, not accounting or legal advice. Fee terms follow your written agreement.').font = Font(name=FONT, size=9, italic=True, color='6B7280')
    st.print_area = 'A1:G49'; bk.cf_neg(st, 'C38'); bk.cf_neg(st, 'C46')
    p = bk.save(OUT); fn = os.path.join(OUT, name); os.replace(p, fn); return fn, S
def verify(fn, v, truck, week, S):
    d = os.path.join(OUT, 'recalc_' + os.path.basename(fn)[:-5]); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    subprocess.run(['soffice', '--headless', '--calc', '--convert-to', 'xlsx', '--outdir', d, fn], capture_output=True, timeout=180)
    from openpyxl import load_workbook
    wb = load_workbook(os.path.join(d, os.path.basename(fn)), data_only=True); wf = load_workbook(fn); errs = []; nform = 0
    for ws in wb.worksheets:
        for row in wf[ws.title].iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith('='):
                    nform += 1; val = ws[c.coordinate].value
                    if isinstance(val, str) and val.startswith('#'): errs.append((ws.title, c.coordinate, val))
    m = model(v, truck, week); st = wb['Settlement']; bad = []
    exp = {'n': m['n'], 'gross': m['gross'], 'fee': m['fee'], 'fuel': m['ex']['Fuel'], 'tolls': m['ex']['Tolls'], 'repairs': m['ex']['Repairs'], 'other': m['ex']['Other'], 'exp': m['exp'], 'ded': m['ded'], 'net': m['net'], 'lm': m['lm'], 'dm': m['dm'], 'miles': m['miles'], 'gpm': m['gpm'], 'cpm': m['cpm'], 'cpm_fee': m['cpm_fee'], 'npm': m['npm'], 'diff': m['diff']}
    for k, e in exp.items():
        got = st[S[k]].value
        if got is None or abs(got - e) > 0.0006 + 1e-6 * abs(e): bad.append((k, got, e))
    for i in range(15):
        r = 12 + i
        if i < len(m['loads']):
            l = m['loads'][i]
            if (st.cell(r, 2).value, st.cell(r, 3).value, st.cell(r, 4).value, st.cell(r, 5).value) != (l[2], l[3], l[4], l[5]): bad.append(('load row', i, [st.cell(r, c).value for c in (2, 3, 4, 5)], l))
        elif st.cell(r, 2).value not in (None, ''): bad.append(('extra row', i, st.cell(r, 2).value))
    print('%s [%s %s]: formulas=%d errors=%d mismatches=%d' % (os.path.basename(fn), truck, week, nform, len(errs), len(bad)), errs[:3], bad[:3]); return not errs and not bad, m
if __name__ == '__main__':
    allok = True; first = None
    for tk in ('Truck 101', 'Truck 202'):
        for wk in (W1, W2):
            fn, S = build(DEF, 'Dispatcher-Weekly-Settlement-Sheet.xlsx' if (tk, wk) == ('Truck 101', W1) else 'chk-%s-%s.xlsx' % (tk.replace(' ', ''), wk), tk, wk); ok, m = verify(fn, DEF, tk, wk, S); allok &= ok
            print('   gross %.0f fee %.0f exp %.0f net %.0f miles %d cpm %.3f' % (m['gross'], m['fee'], m['exp'], m['net'], m['miles'], m['cpm']))
    V2 = dict(DEF, trucks=[('T9', 'Edge', 'Flat', 0, 0), ('T8', 'No trucks listed fee', 'Percent', 0.1, 10)], loads=[(W1, 'T9', 'E1', 0, 0, 0), (W1, 'Unknown', 'E2', 100, 10, 500)] + [(W1, 'T8', 'X%d' % i, 100, 5, 100) for i in range(17)], exp=[(W1, 'T8', 'Fuel', 50)])
    f2, S2 = build(V2, 'edge.xlsx', 'T8', W1); allok &= verify(f2, V2, 'T8', W1, S2)[0]
    f3, S3 = build(V2, 'edge2.xlsx', 'T9', W1); allok &= verify(f3, V2, 'T9', W1, S3)[0]
    f4, S4 = build(V2, 'edge3.xlsx', 'Nobody', W2); ok4, _ = verify(f4, V2, 'Nobody', W2, S4); allok &= ok4
    print('ALL OK' if allok else 'FAILURES'); sys.exit(0 if allok else 1)
