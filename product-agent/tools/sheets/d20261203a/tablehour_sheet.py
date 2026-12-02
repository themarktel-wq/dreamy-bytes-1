# Grooming Table-Hour Margin Sheet. usage: python3 tablehour_sheet.py <outdir>
import sys, os, subprocess, shutil, math, datetime, random
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date
SERV = ['Full groom, small', 'Full groom, large', 'Bath and brush', 'Puppy intro', 'Nail trim', 'De-matting add-on']
def sample():
    rnd = random.Random(33); prof = {'Full groom, small': (65, 75), 'Full groom, large': (110, 130), 'Bath and brush': (50, 60), 'Puppy intro': (40, 45), 'Nail trim': (20, 15), 'De-matting add-on': (45, 40)}
    rows = []; d0 = D(2026, 11, 2)
    for day in range(0, 28):
        d = d0 + datetime.timedelta(days=day)
        if d.weekday() >= 5: continue
        for _ in range(rnd.choice([1, 2])):
            s = rnd.choice(SERV); price, mins = prof[s]; price = round(price * rnd.uniform(0.9, 1.15)); disc = rnd.choice([0, 0, 0, 5, 10]); booked = mins; actual = int(round(mins * rnd.uniform(0.85, 1.35) / 5) * 5)
            ns = 'Y' if rnd.random() < 0.1 else 'N'
            rows.append((d, rnd.choice(['Alex', 'Sam']), s, rnd.choice(['small', 'medium', 'large']), price, disc, booked, None if ns == 'Y' else actual, ns, 10 if ns == 'Y' and rnd.random() < 0.6 else 0))
    return rows
DEF = dict(tables=1, hours=25, weeks=4, model='Hourly', hpay=18, ppay=0.5, sup=None, over=300, services=SERV, log=sample())
def model(v):
    rows = []
    for d, gr, sv, br, price, disc, bk, ac, ns, dep in v['log']:
        net = price - disc; rev = dep if ns == 'Y' else net; used = 0 if ns == 'Y' else ((ac if ac not in (None, '') else bk) / 60); blocked = bk / 60 if ns == 'Y' else 0
        pay = 0 if ns == 'Y' else (used * v['hpay'] if v['model'] == 'Hourly' else rev * v['ppay']); sup = 0 if ns == 'Y' else net * (v['sup'] or 0); mar = rev - pay - sup
        rows.append(dict(sv=sv, net=net, rev=rev, used=used, blocked=blocked, pay=pay, sup=sup, mar=mar, rph=(rev / used if used > 0 else None), nsc=(net - dep if ns == 'Y' else 0), disc=disc, ns=ns, mins=used * 60))
    avail = v['tables'] * v['hours'] * v['weeks']; used = sum(r['used'] for r in rows); blocked = sum(r['blocked'] for r in rows); rev = sum(r['rev'] for r in rows); pay = sum(r['pay'] for r in rows); sup = sum(r['sup'] for r in rows)
    over = v['over'] * v['weeks']; m1 = rev - pay - sup; m2 = m1 - over; rpu = rev / used if used > 0 else 0
    empty = max(0, avail - used - blocked)
    bys = []
    for s in v['services']:
        rr = [r for r in rows if r['sv'] == s and r['ns'] != 'Y']; n = len(rr); h = sum(r['used'] for r in rr)
        bys.append(dict(n=n, avgp=(sum(r['net'] for r in rr) / n if n else 0), avgm=(sum(r['mins'] for r in rr) / n if n else 0), rph=(sum(r['rev'] for r in rr) / h if h > 0 else 0), mph=(sum(r['mar'] for r in rr) / h if h > 0 else 0), has=(h > 0)))
    cand = [(i, b['rph']) for i, b in enumerate(bys) if b['has']]
    best = v['services'][max(cand, key=lambda x: (x[1], -x[0]))[0]] if cand else 'n/a'; worst = v['services'][min(cand, key=lambda x: (x[1], x[0]))[0]] if cand else 'n/a'
    return dict(rows=rows, tickets=len(rows), noshows=sum(1 for r in rows if r['ns'] == 'Y'), avail=avail, used=used, blocked=blocked, util=used / avail if avail > 0 else 0, rev=rev, rpu=rpu, rpa=rev / avail if avail > 0 else 0, pay=pay, sup=sup, m1=m1, over=over, m2=m2, mph=m2 / used if used > 0 else 0, empty=empty, emptycost=empty * rpu, nscost=sum(r['nsc'] for r in rows), disc=sum(r['disc'] for r in rows), bys=bys, best=best, worst=worst)
def build(v, name):
    bk = Book('tablehour', 'Grooming Table-Hour Margin Sheet', '#0b7285', 24, 'Revenue and margin per grooming table-hour')
    bk.start('Turns your grooming tickets into revenue and margin per table-hour, shows how much of your table time is used, and puts a cost on empty slots, no-shows and discounts so you can see which services and sizes really pay for the table.',
             ['Settings tab: number of tables, open hours per week, weeks covered by your ticket log, groomer pay model, supplies % of price (leave blank if you do not track it), weekly rent and overhead, and your service list.', 'Tickets tab: one row per appointment with date, groomer, service, breed or size label, price, discount, minutes booked, minutes actual, no-show Y/N and any deposit kept.', 'Summary tab: utilisation, revenue and margin per table-hour, empty-slot cost, no-show cost and discounts. By Service tab: which services earn the most per table-hour.', 'The sample tickets are fictional (labelled SAMPLE): delete them before use.'],
             ['Table-hours used = actual minutes (booked minutes if actual is blank) / 60, for appointments that happened. A no-show blocks its booked time but uses none and earns only the deposit kept.', 'Empty-slot cost = unused table-hours x your average revenue per used table-hour. It is an estimate of what idle time could earn, not money lost for sure.', 'No industry benchmark is applied. Record-keeping and planning tool, not accounting or tax advice.'])
    st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 50; st.column_dimensions['C'].width = 16
    bk.banner(st, 'Settings', 'Yellow = your inputs.', 2); bk.label(st, 5, 2, 'YOUR SALON', color='0B7285', size=12)
    ins = [('Grooming tables in use', v['tables'], INT), ('Open hours per week (per table)', v['hours'], NUM), ('Weeks covered by the ticket log', v['weeks'], NUM), ('Groomer pay model (Hourly / Percent)', v['model'], None), ('Groomer hourly pay', v['hpay'], MONEY), ('Groomer percent of revenue', v['ppay'], PCT), ('Supplies % of net price (blank if not tracked)', v['sup'], PCT), ('Rent and overhead per week', v['over'], MONEY)]
    for i, (lab, val, fm) in enumerate(ins): bk.label(st, 6 + i, 2, lab, bold=False); bk.inp(st, 6 + i, 3, val, fm)
    dv = DataValidation(type='list', formula1='"Hourly,Percent"', allow_blank=False); st.add_data_validation(dv); dv.add('C9')
    bk.label(st, 15, 2, 'SERVICES (up to 10)', color='0B7285', size=12)
    for i in range(10): bk.inp(st, 16 + i, 2, v['services'][i] if i < len(v['services']) else None)
    tk = bk.sheet('Tickets'); bk.banner(tk, 'Tickets', 'Yellow = you type. Grey = calculated. SAMPLE data: delete before use.', 1)
    rows = [[d, gr, sv, br, p, di, b, a, ns, dep] for (d, gr, sv, br, p, di, b, a, ns, dep) in v['log']]
    f = {10: '=IF(A{r}="","",E{r}-N(F{r}))', 11: '=IF(A{r}="","",IF(I{r}="Y",N(J{r}),K{r}))', 12: '=IF(A{r}="","",IF(I{r}="Y",0,IF(H{r}="",G{r},H{r})/60))', 13: '=IF(A{r}="","",IF(I{r}="Y",G{r}/60,0))',
         14: '=IF(A{r}="","",IF(I{r}="Y",0,IF(Settings!$C$9="Hourly",M{r}*Settings!$C$10,L{r}*Settings!$C$11)))', 15: '=IF(A{r}="","",IF(I{r}="Y",0,K{r}*N(Settings!$C$12)))', 16: '=IF(A{r}="","",L{r}-O{r}-P{r})', 17: '=IF(OR(A{r}="",M{r}=0),"",L{r}/M{r})', 18: '=IF(A{r}="","",IF(I{r}="Y",K{r}-N(J{r}),0))', 19: '=IF(A{r}="","",M{r}*60)'}
    bk.table(tk, 5, 1, ['Date', 'Groomer', 'Service', 'Breed / size', 'Price', 'Discount', 'Minutes booked', 'Minutes actual', 'No-show (Y/N)', 'Deposit kept', 'Net price', 'Revenue', 'Table-hours used', 'Table-hours blocked (no-show)', 'Groomer pay', 'Supplies', 'Margin', 'Revenue per table-hour', 'No-show cost', 'Minutes used'],
             rows, [12, 10, 20, 12, 9, 9, 9, 9, 9, 9, 10, 10, 10, 12, 10, 10, 10, 12, 10, 9], {0: 'yyyy-mm-dd', 4: MONEY, 5: MONEY, 9: MONEY, 10: MONEY, 11: MONEY, 12: NUM, 13: NUM, 14: MONEY, 15: MONEY, 16: MONEY, 17: MONEY, 18: MONEY, 19: INT}, f, extra=300 - len(rows), validations={2: 'Settings!$B$16:$B$25', 8: ['Y', 'N']})
    tk.row_dimensions[5].height = 44
    sm = bk.sheet('Summary'); sm.column_dimensions['A'].width = 3; sm.column_dimensions['B'].width = 52; sm.column_dimensions['C'].width = 16; bk.banner(sm, 'Summary', 'All tickets on the Tickets tab, for the weeks covered on Settings.', 2)
    T = lambda c: 'Tickets!$%s$6:$%s$305' % (c, c); S = {}
    items = [('tickets', 'Tickets', '=COUNT(%s)' % T('K'), INT), ('noshows', 'No-shows', '=COUNTIF(%s,"Y")' % T('I'), INT), ('avail', 'Table-hours available', '=Settings!C6*Settings!C7*Settings!C8', NUM), ('used', 'Table-hours used', '=SUM(%s)' % T('M'), NUM), ('blocked', 'Table-hours blocked by no-shows', '=SUM(%s)' % T('N'), NUM), ('util', 'UTILISATION (used / available)', '=IF(C8>0,C9/C8,0)', PCT),
             ('rev', 'Revenue (incl. deposits kept)', '=SUM(%s)' % T('L'), MONEY0), ('rpu', 'Revenue per used table-hour', '=IF(C9>0,C12/C9,0)', MONEY), ('rpa', 'Revenue per available table-hour', '=IF(C8>0,C12/C8,0)', MONEY), ('pay', 'Groomer pay', '=SUM(%s)' % T('O'), MONEY0), ('sup', 'Supplies', '=SUM(%s)' % T('P'), MONEY0), ('m1', 'Margin before overhead', '=C12-C15-C16', MONEY0), ('over', 'Rent and overhead for the period', '=Settings!C13*Settings!C8', MONEY0),
             ('m2', 'MARGIN AFTER OVERHEAD', '=C17-C18', MONEY0), ('mph', 'Margin per used table-hour', '=IF(C9>0,C19/C9,0)', MONEY), ('empty', 'Empty table-hours (unused and not blocked)', '=MAX(0,C8-C9-C10)', NUM), ('emptycost', 'Empty-slot cost estimate', '=C21*C13', MONEY0), ('nscost', 'No-show cost (price minus deposit kept)', '=SUM(%s)' % T('S'), MONEY0), ('disc', 'Discounts given', '=SUM(%s)' % T('F'), MONEY0)]
    for i, (k, lab, fx, fm) in enumerate(items): r = 6 + i; bk.label(sm, r, 2, lab, bold=(k in ('util', 'm2', 'rpu'))); bk.calc(sm, r, 3, fx, fm, bold=(k in ('util', 'm2', 'rpu'))); S[k] = 'C%d' % r
    bk.cf_neg(sm, 'C17:C19'); bk.cf_neg(sm, 'C20')
    sv = bk.sheet('By Service'); bk.banner(sv, 'By service', 'Which services pay for the table. No-shows are excluded.', 1)
    bk.head(sv, 5, 1, ['Service', 'Tickets', 'Average net price', 'Average minutes used', 'Revenue per table-hour', 'Margin per table-hour', 'Rank value'], [24, 9, 14, 14, 16, 16, 12])
    for i in range(10):
        r = 6 + i; a = sv.cell(r, 1, '=IF(Settings!$B%d="","",Settings!$B%d)' % (16 + i, 16 + i)); a.font = Font(name=FONT, bold=True, size=10); a.border = BOX; a.fill = fill('F3F4F6')
        cnt = 'COUNTIFS(%s,$A%d,%s,"<>Y")' % (T('C'), r, T('I')); hrs = 'SUMIFS(%s,%s,$A%d,%s,"<>Y")' % (T('M'), T('C'), r, T('I'))
        fs = ['=IF($A%d="",0,%s)' % (r, cnt), '=IF(B%d>0,SUMIFS(%s,%s,$A%d,%s,"<>Y")/B%d,0)' % (r, T('K'), T('C'), r, T('I'), r), '=IF(B%d>0,%s*60/B%d,0)' % (r, hrs, r), '=IF(%s>0,SUMIFS(%s,%s,$A%d,%s,"<>Y")/%s,0)' % (hrs, T('L'), T('C'), r, T('I'), hrs), '=IF(%s>0,SUMIFS(%s,%s,$A%d,%s,"<>Y")/%s,0)' % (hrs, T('Q'), T('C'), r, T('I'), hrs), '=IF(AND($A%d<>"",%s>0),E%d,"")' % (r, hrs, r)]
        for j, (fx, fm) in enumerate(zip(fs, [INT, MONEY, NUM, MONEY, MONEY, MONEY])): x = sv.cell(r, 2 + j, fx); x.number_format = fm; x.font = Font(name=FONT, size=10); x.border = BOX; x.fill = fill('F3F4F6')
    bk.label(sv, 17, 1, 'Highest revenue per table-hour', bold=True); bk.calc(sv, 17, 2, '=IFERROR(INDEX(A6:A15,MATCH(MAX(G6:G15),G6:G15,0)),"n/a")', None, True); bk.label(sv, 18, 1, 'Lowest revenue per table-hour', bold=True); bk.calc(sv, 18, 2, '=IFERROR(INDEX(A6:A15,MATCH(MIN(G6:G15),G6:G15,0)),"n/a")', None, True)
    bk.cf_neg(sv, 'F6:F15')
    p = bk.save(OUT); fn = os.path.join(OUT, name); os.replace(p, fn); return fn, S
def verify(fn, v, S):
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
    m = model(v); tk = wb['Tickets']; sm = wb['Summary']; sv = wb['By Service']; bad = []; num = lambda a, b, t=0.006: a is not None and a != '' and abs(a - b) <= t + 1e-6 * abs(b)
    for i, r in enumerate(m['rows']):
        x = 6 + i
        for col, key in ((11, 'net'), (12, 'rev'), (13, 'used'), (14, 'blocked'), (15, 'pay'), (16, 'sup'), (17, 'mar'), (19, 'nsc')):
            if not num(tk.cell(x, col).value, r[key]): bad.append(('ticket', i, key, tk.cell(x, col).value, r[key]))
        got = tk.cell(x, 18).value
        if r['rph'] is None:
            if got not in (None, ''): bad.append(('rph-blank', i, got))
        elif not num(got, r['rph']): bad.append(('rph', i, got, r['rph']))
    for k in ('tickets', 'noshows', 'avail', 'used', 'blocked', 'util', 'rev', 'rpu', 'rpa', 'pay', 'sup', 'm1', 'over', 'm2', 'mph', 'empty', 'emptycost', 'nscost', 'disc'):
        if not num(sm[S[k]].value, m[k], 0.0061): bad.append(('summary', k, sm[S[k]].value, m[k]))
    for i, b in enumerate(m['bys']):
        x = 6 + i
        for col, key in ((2, 'n'), (3, 'avgp'), (4, 'avgm'), (5, 'rph'), (6, 'mph')):
            if not num(sv.cell(x, col).value, b[key], 0.0061): bad.append(('service', i, key, sv.cell(x, col).value, b[key]))
    if sv['B17'].value != m['best'] or sv['B18'].value != m['worst']: bad.append(('best/worst', sv['B17'].value, sv['B18'].value, m['best'], m['worst']))
    print('%s: formulas=%d errors=%d mismatches=%d' % (os.path.basename(fn), nform, len(errs), len(bad)), errs[:3], bad[:3]); return not errs and not bad, m
if __name__ == '__main__':
    allok = True; fn, S = build(DEF, 'Grooming-Table-Hour-Margin-Sheet.xlsx'); ok, m = verify(fn, DEF, S); allok &= ok
    print('default: %d tickets (%d no-shows), util %.1f%%, rev %.0f, rev/used hr %.2f, margin after overhead %.0f (%.2f per used hr), empty %.1f h (cost %.0f), no-show cost %.0f, discounts %.0f, best %s, worst %s' % (m['tickets'], m['noshows'], m['util'] * 100, m['rev'], m['rpu'], m['m2'], m['mph'], m['empty'], m['emptycost'], m['nscost'], m['disc'], m['best'], m['worst']))
    V2 = dict(DEF, model='Percent', sup=0.1, tables=0, services=['A', 'B', 'Unused'], log=[(D(2026, 12, 1), 'g', 'A', 's', 90, 0, 90, 90, 'N', 0), (D(2026, 12, 2), 'g', 'B', 's', 50, 10, 60, None, 'N', 0), (D(2026, 12, 3), 'g', 'A', 's', 80, 0, 60, None, 'Y', 20), (D(2026, 12, 4), 'g', 'Other', 's', 70, 0, 60, 60, 'N', 0)])
    f2, S2 = build(V2, 'edge.xlsx'); allok &= verify(f2, V2, S2)[0]
    V3 = dict(DEF, log=[], services=['Only']); f3, S3 = build(V3, 'edge-empty.xlsx'); allok &= verify(f3, V3, S3)[0]
    V4 = dict(DEF, tables=1, hours=40, weeks=1, model='Hourly', hpay=0, sup=None, over=0, services=['Spec'], log=[(D(2026, 12, 1), 'g', 'Spec', 's', 90, 0, 90, 90, 'N', 0)]); f4, S4 = build(V4, 'spec.xlsx'); ok4, m4 = verify(f4, V4, S4); allok &= ok4; assert abs(m4['rpu'] - 60) < 1e-9
    print('ALL OK' if allok else 'FAILURES'); sys.exit(0 if allok else 1)
