# Shop Gross Profit Sheet. usage: python3 shop_gp_sheet.py <outdir>
import sys, os, subprocess, shutil, math, datetime, random
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date
TYPES = ['Maintenance', 'Brakes', 'Diagnostics', 'Suspension', 'A/C service', 'Tires']
def sample_log():
    rnd = random.Random(2026); rows = []; ro = 1001; start = D(2026, 10, 12)  # a Monday
    prof = {'Maintenance': (0.8, 110, 0.55, 0.42), 'Brakes': (2.0, 120, 0.50, 0.30), 'Diagnostics': (1.5, 130, 0.50, 0.0), 'Suspension': (3.0, 125, 0.45, 0.28), 'A/C service': (1.8, 125, 0.50, 0.35), 'Tires': (1.0, 100, 0.55, 0.22)}
    for day in range(0, 42):
        d = start + datetime.timedelta(days=day)
        if d.weekday() >= 5: continue
        for _ in range(rnd.choice([1, 2, 2, 3])):
            t = rnd.choice(TYPES); hrs0, rate, techpct, partsmk = prof[t]; hrs = round(hrs0 * rnd.uniform(0.7, 1.5) * 2) / 2 or 0.5
            labor = round(hrs * rate * rnd.uniform(0.9, 1.05), 2); lcost = round(hrs * rate * techpct * 0.7, 2)
            pcost = 0 if t == 'Diagnostics' else round(rnd.uniform(30, 260), 2); psales = round(pcost * (1 + partsmk * rnd.uniform(0.6, 1.6)), 2) if pcost else 0
            rows.append((d, 'RO-%d' % ro, t, hrs, labor, lcost, psales, pcost)); ro += 1
    return rows
DEF = dict(tgt=(0.40, 0.55, 0.20), wk0=D(2026, 10, 12), m0=D(2026, 10, 1), types=TYPES, log=sample_log())
def wk(d, w0): return (d - w0).days // 7
def model(v):
    tt, tl, tp = v['tgt']; rows = []
    for d, ro, t, hrs, ls, lc, ps, pc in v['log']:
        lgp = ls - lc; pgp = ps - pc; ts = ls + ps; tgp = lgp + pgp; tpct = tgp / ts if ts > 0 else None; lpct = lgp / ls if ls > 0 else None; ppct = pgp / ps if ps > 0 else None
        if tpct is not None and tpct < tt: flag = 'Below total target'
        elif lpct is not None and lpct < tl: flag = 'Labor below target'
        elif ppct is not None and ppct < tp: flag = 'Parts below target'
        else: flag = 'OK'
        rows.append(dict(d=d, t=t, hrs=hrs, ls=ls, lc=lc, ps=ps, pc=pc, lgp=lgp, pgp=pgp, ts=ts, tgp=tgp, tpct=tpct, lpct=lpct, ppct=ppct, eff=ls / hrs if hrs > 0 else None, flag=flag, wstart=d - datetime.timedelta(days=d.weekday()), mkey=d.strftime('%Y-%m')))
    def agg(sel):
        s = [r for r in rows if sel(r)]; ts = sum(r['ts'] for r in s); tg = sum(r['tgp'] for r in s); ls = sum(r['ls'] for r in s); lg = sum(r['lgp'] for r in s); ps = sum(r['ps'] for r in s); pg = sum(r['pgp'] for r in s); h = sum(r['hrs'] for r in s)
        return dict(n=len(s), sales=ts, gp=tg, pct=tg / ts if ts > 0 else 0, ls=ls, lgp=lg, lpct=lg / ls if ls > 0 else 0, ps=ps, pgp=pg, ppct=pg / ps if ps > 0 else 0, hrs=h, eff=ls / h if h > 0 else 0)
    weeks = [agg(lambda r, k=k: r['wstart'] == v['wk0'] + datetime.timedelta(days=7 * k)) for k in range(12)]
    mk = []; y, m = v['m0'].year, v['m0'].month
    for k in range(12): mk.append('%04d-%02d' % (y + (m - 1 + k) // 12, (m - 1 + k) % 12 + 1))
    months = [agg(lambda r, kk=kk: r['mkey'] == kk) for kk in mk]; types = [agg(lambda r, t=t: r['t'] == t) for t in v['types']]
    for t in types: t['avg'] = t['gp'] / t['n'] if t['n'] > 0 else 0
    withro = [(i, t['pct']) for i, t in enumerate(types) if t['n'] > 0]
    best = v['types'][max(withro, key=lambda x: (x[1], -x[0]))[0]] if withro else 'n/a'; worst = v['types'][min(withro, key=lambda x: (x[1], x[0]))[0]] if withro else 'n/a'
    return dict(rows=rows, all=agg(lambda r: True), weeks=weeks, months=months, mkeys=mk, types=types, best=best, worst=worst, below=sum(1 for r in rows if r['flag'] != 'OK'), flags={f: sum(1 for r in rows if r['flag'] == f) for f in ('Below total target', 'Labor below target', 'Parts below target')})
def build(v, name):
    bk = Book('shopgp', 'Shop Gross Profit Sheet', '#c92a2a', 24, 'Labor and parts gross profit on every repair order')
    bk.start('Splits gross profit into labor and parts on every repair order, flags orders below the targets you set, and rolls everything up by week, month and ticket type so you can see which jobs actually make money and which only look busy.',
             ['Settings tab: enter your target gross profit % (total, labor and parts), the Monday of the first week to report and the first month, and your ticket types (up to 8).', 'RO Log tab: one row per repair order with date, RO number, ticket type, hours actually worked, labor sales, tech labor cost, parts sales and parts cost.', 'Read each order\'s gross profit and flag on the RO Log, then the Weekly, Monthly and Ticket Types tabs and the Summary.', 'The starting data is a made-up EXAMPLE shop, not real results or benchmarks.'],
             ['Gross profit = sales minus direct cost. Labor cost is what you pay the technician for the time (enter your own figure). Effective labor rate = labor sales / hours actually worked.', 'Targets are yours. Published benchmarks conflict by source and shop type, so none are applied: set targets from your own books.', 'Not accounting, tax or financial advice.'])
    st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 50; st.column_dimensions['C'].width = 16
    bk.banner(st, 'Settings', 'Yellow = your inputs.', 2); bk.label(st, 5, 2, 'TARGETS (gross profit % of sales)', color='C92A2A', size=12)
    for r, (lab, val) in enumerate([('Total gross profit target', v['tgt'][0]), ('Labor gross profit target', v['tgt'][1]), ('Parts gross profit target', v['tgt'][2])]): bk.label(st, 6 + r, 2, lab, bold=False); bk.inp(st, 6 + r, 3, val, PCT)
    bk.label(st, 10, 2, 'Monday of the first week to report', bold=False); bk.inp(st, 10, 3, v['wk0'], 'yyyy-mm-dd'); bk.label(st, 11, 2, 'First day of the first month to report', bold=False); bk.inp(st, 11, 3, v['m0'], 'yyyy-mm-dd')
    bk.label(st, 13, 2, 'TICKET TYPES (up to 8)', color='C92A2A', size=12)
    for i in range(8): bk.inp(st, 14 + i, 2, v['types'][i] if i < len(v['types']) else None)
    dvp = DataValidation(type='decimal', operator='between', formula1='0', formula2='1', showErrorMessage=True, error='Enter a percentage between 0% and 100%'); st.add_data_validation(dvp); dvp.add('C6:C8')
    lg = bk.sheet('RO Log'); bk.banner(lg, 'Repair order log', 'Yellow = you type. Grey = calculated. Flag uses the targets on Settings.', 1)
    rows = [[d, ro, t, h, ls, lc, ps, pc] for (d, ro, t, h, ls, lc, ps, pc) in v['log']]
    f = {8: '=IF(A{r}="","",E{r}-F{r})', 9: '=IF(OR(A{r}="",E{r}<=0),"",I{r}/E{r})', 10: '=IF(A{r}="","",G{r}-H{r})', 11: '=IF(OR(A{r}="",G{r}<=0),"",K{r}/G{r})', 12: '=IF(A{r}="","",E{r}+G{r})', 13: '=IF(A{r}="","",I{r}+K{r})', 14: '=IF(OR(A{r}="",M{r}<=0),"",N{r}/M{r})', 15: '=IF(OR(A{r}="",D{r}<=0),"",E{r}/D{r})',
         16: '=IF(A{r}="","",IF(AND(O{r}<>"",O{r}<Settings!$C$6),"Below total target",IF(AND(J{r}<>"",J{r}<Settings!$C$7),"Labor below target",IF(AND(L{r}<>"",L{r}<Settings!$C$8),"Parts below target","OK"))))', 17: '=IF(A{r}="","",A{r}-WEEKDAY(A{r},3))', 18: '=IF(A{r}="","",TEXT(A{r},"yyyy-mm"))'}
    bk.table(lg, 5, 1, ['Date', 'RO #', 'Ticket type', 'Hours worked', 'Labor sales', 'Tech labor cost', 'Parts sales', 'Parts cost', 'Labor GP', 'Labor GP %', 'Parts GP', 'Parts GP %', 'Total sales', 'Total GP', 'Total GP %', 'Effective labor rate', 'Flag', 'Week of', 'Month'],
             rows, [12, 11, 16, 9, 11, 11, 11, 11, 11, 9, 11, 9, 11, 11, 9, 12, 20, 12, 10], {0: 'yyyy-mm-dd', 3: NUM, 4: MONEY, 5: MONEY, 6: MONEY, 7: MONEY, 8: MONEY, 9: PCT, 10: MONEY, 11: PCT, 12: MONEY, 13: MONEY, 14: PCT, 15: MONEY, 17: 'yyyy-mm-dd'}, f, extra=300 - len(rows), validations={2: 'Settings!$B$14:$B$21'})
    lg.row_dimensions[5].height = 40; bk.cf_formula(lg, 'Q6:Q305', 'AND($Q6<>"",$Q6<>"OK")', 'FEE2E2', 'B91C1C')
    R = 'RO Log'; rng = lambda c: "'%s'!$%s$6:$%s$305" % (R, c, c)
    wk_ = bk.sheet('Weekly'); bk.banner(wk_, 'Weekly rollup', '12 weeks from the Monday on Settings.', 1)
    bk.head(wk_, 5, 1, ['Week of (Monday)', 'ROs', 'Sales', 'Gross profit', 'GP %', 'Labor sales', 'Labor GP', 'Labor GP %', 'Parts sales', 'Parts GP', 'Parts GP %', 'Hours', 'Effective labor rate'], [16, 8, 12, 12, 9, 12, 12, 10, 12, 12, 10, 9, 14])
    def block(ws, r0, keycell, keycol, n, kfmt):
        for i in range(n):
            r = r0 + i; k = keycell(i); c = ws.cell(r, 1, k); c.number_format = kfmt; c.font = Font(name=FONT, bold=True, size=10); c.border = BOX; c.fill = fill('F3F4F6')
            S = lambda col: "SUMIFS(%s,%s,$A%d)" % (rng(col), rng(keycol), r)
            fs = ['=COUNTIFS(%s,$A%d)' % (rng(keycol), r), '=' + S('M'), '=' + S('N'), '=IF(C%d>0,D%d/C%d,0)' % (r, r, r), '=' + S('E'), '=' + S('I'), '=IF(F%d>0,G%d/F%d,0)' % (r, r, r), '=' + S('G'), '=' + S('K'), '=IF(I%d>0,J%d/I%d,0)' % (r, r, r), '=' + S('D'), '=IF(L%d>0,F%d/L%d,0)' % (r, r, r)]
            nf = [INT, MONEY0, MONEY0, PCT, MONEY0, MONEY0, PCT, MONEY0, MONEY0, PCT, NUM, MONEY]
            for j, (fx, fm) in enumerate(zip(fs, nf)):
                x = ws.cell(r, 2 + j, fx); x.number_format = fm; x.font = Font(name=FONT, size=10); x.border = BOX; x.fill = fill('F3F4F6')
    block(wk_, 6, lambda i: '=Settings!$C$10+%d' % (7 * i), 'R', 12, 'yyyy-mm-dd')
    mo = bk.sheet('Monthly'); bk.banner(mo, 'Monthly rollup', '12 months from the first month on Settings.', 1)
    bk.head(mo, 5, 1, ['Month', 'ROs', 'Sales', 'Gross profit', 'GP %', 'Labor sales', 'Labor GP', 'Labor GP %', 'Parts sales', 'Parts GP', 'Parts GP %', 'Hours', 'Effective labor rate'], [16, 8, 12, 12, 9, 12, 12, 10, 12, 12, 10, 9, 14])
    block(mo, 6, lambda i: '=TEXT(EDATE(Settings!$C$11,%d),"yyyy-mm")' % i, 'S', 12, '@')
    for ws in (wk_, mo): bk.cf_formula(ws, 'E6:E17', 'AND($B6>0,$E6<Settings!$C$6)'); bk.cf_formula(ws, 'H6:H17', 'AND($F6>0,$H6<Settings!$C$7)'); bk.cf_formula(ws, 'K6:K17', 'AND($I6>0,$K6<Settings!$C$8)')
    ty = bk.sheet('Ticket Types'); bk.banner(ty, 'Ticket types', 'Which jobs make money.', 1)
    bk.head(ty, 5, 1, ['Ticket type', 'ROs', 'Sales', 'Gross profit', 'GP %', 'Average GP per RO', 'GP % (for ranking)'], [20, 8, 12, 12, 9, 16, 16])
    for i in range(8):
        r = 6 + i; c = ty.cell(r, 1, '=IF(Settings!$B%d="","",Settings!$B%d)' % (14 + i, 14 + i)); c.font = Font(name=FONT, bold=True, size=10); c.border = BOX; c.fill = fill('F3F4F6')
        fs = ['=IF($A%d="",0,COUNTIFS(%s,$A%d))' % (r, rng('C'), r), '=IF($A%d="",0,SUMIFS(%s,%s,$A%d))' % (r, rng('M'), rng('C'), r), '=IF($A%d="",0,SUMIFS(%s,%s,$A%d))' % (r, rng('N'), rng('C'), r), '=IF(C%d>0,D%d/C%d,0)' % (r, r, r), '=IF(B%d>0,D%d/B%d,0)' % (r, r, r), '=IF(AND($A%d<>"",B%d>0),E%d,"")' % (r, r, r)]
        for j, (fx, fm) in enumerate(zip(fs, [INT, MONEY0, MONEY0, PCT, MONEY, PCT])): x = ty.cell(r, 2 + j, fx); x.number_format = fm; x.font = Font(name=FONT, size=10); x.border = BOX; x.fill = fill('F3F4F6')
    bk.label(ty, 16, 1, 'Highest GP %', bold=True); bk.calc(ty, 16, 2, '=IFERROR(INDEX(A6:A13,MATCH(MAX(G6:G13),G6:G13,0)),"n/a")', None, True); bk.label(ty, 17, 1, 'Lowest GP %', bold=True); bk.calc(ty, 17, 2, '=IFERROR(INDEX(A6:A13,MATCH(MIN(G6:G13),G6:G13,0)),"n/a")', None, True)
    sm = bk.sheet('Summary'); sm.column_dimensions['A'].width = 3; sm.column_dimensions['B'].width = 46; sm.column_dimensions['C'].width = 16; bk.banner(sm, 'Summary of the whole log', 'All repair orders on the RO Log tab.', 2)
    S_ = {}; items = [('n', 'Repair orders', "=COUNT('RO Log'!$M$6:$M$305)", INT), ('sales', 'Sales', "=SUM('RO Log'!$M$6:$M$305)", MONEY0), ('gp', 'Gross profit', "=SUM('RO Log'!$N$6:$N$305)", MONEY0), ('pct', 'Gross profit %', '=IF(C7>0,C8/C7,0)', PCT), ('ls', 'Labor sales', "=SUM('RO Log'!$E$6:$E$305)", MONEY0), ('lpct', 'Labor GP %', "=IF(C10>0,SUM('RO Log'!$I$6:$I$305)/C10,0)", PCT),
             ('ps', 'Parts sales', "=SUM('RO Log'!$G$6:$G$305)", MONEY0), ('ppct', 'Parts GP %', "=IF(C12>0,SUM('RO Log'!$K$6:$K$305)/C12,0)", PCT), ('hrs', 'Hours worked', "=SUM('RO Log'!$D$6:$D$305)", NUM), ('eff', 'Effective labor rate', '=IF(C14>0,C10/C14,0)', MONEY),
             ('below', 'Orders flagged (any)', "=COUNTIF('RO Log'!$Q$6:$Q$305,\"*below*\")", INT), ('f1', 'Below total target', "=COUNTIF('RO Log'!$Q$6:$Q$305,\"Below total target\")", INT), ('f2', 'Labor below target', "=COUNTIF('RO Log'!$Q$6:$Q$305,\"Labor below target\")", INT), ('f3', 'Parts below target', "=COUNTIF('RO Log'!$Q$6:$Q$305,\"Parts below target\")", INT), ('best', 'Best ticket type (GP %)', "='Ticket Types'!B16", None), ('worst', 'Worst ticket type (GP %)', "='Ticket Types'!B17", None)]
    for i, (k, lab, fx, fm) in enumerate(items): r = 6 + i; bk.label(sm, r, 2, lab, bold=(k in ('gp', 'pct', 'eff'))); bk.calc(sm, r, 3, fx, fm, bold=(k in ('gp', 'pct', 'eff'))); S_[k] = 'C%d' % r
    p = bk.save(OUT); fn = os.path.join(OUT, name); os.replace(p, fn); return fn, S_
def verify(fn, v, S_):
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
    m = model(v); lg = wb['RO Log']; bad = []; num = lambda a, b, t=0.006: a is not None and a != '' and abs(a - b) <= t + 1e-6 * abs(b)
    for i, r in enumerate(m['rows']):
        x = 6 + i
        for col, key in ((9, 'lgp'), (11, 'pgp'), (13, 'ts'), (14, 'tgp')):
            if not num(lg.cell(x, col).value, r[key]): bad.append(('log', i, key, lg.cell(x, col).value, r[key]))
        for col, key in ((10, 'lpct'), (12, 'ppct'), (15, 'tpct'), (16, 'eff')):
            got = lg.cell(x, col).value
            if r[key] is None:
                if got not in (None, ''): bad.append(('log-blank', i, key, got))
            elif not num(got, r[key], 0.00006): bad.append(('log', i, key, got, r[key]))
        if lg.cell(x, 17).value != r['flag']: bad.append(('flag', i, lg.cell(x, 17).value, r['flag']))
    def cmp_block(ws, items, tag):
        for i, a in enumerate(items):
            x = 6 + i
            for col, key in ((2, 'n'), (3, 'sales'), (4, 'gp'), (5, 'pct'), (6, 'ls'), (7, 'lgp'), (8, 'lpct'), (9, 'ps'), (10, 'pgp'), (11, 'ppct'), (12, 'hrs'), (13, 'eff')):
                if not num(ws.cell(x, col).value, a[key], 0.006): bad.append((tag, i, key, ws.cell(x, col).value, a[key]))
    cmp_block(wb['Weekly'], m['weeks'], 'week'); cmp_block(wb['Monthly'], m['months'], 'month')
    for i, k in enumerate(m['mkeys']):
        if wb['Monthly'].cell(6 + i, 1).value != k: bad.append(('mkey', i, wb['Monthly'].cell(6 + i, 1).value, k))
    ty = wb['Ticket Types']
    for i, a in enumerate(m['types']):
        x = 6 + i
        for col, key in ((2, 'n'), (3, 'sales'), (4, 'gp'), (5, 'pct'), (6, 'avg')):
            if not num(ty.cell(x, col).value, a[key], 0.006): bad.append(('type', i, key, ty.cell(x, col).value, a[key]))
    if ty['B16'].value != m['best'] or ty['B17'].value != m['worst']: bad.append(('best/worst', ty['B16'].value, ty['B17'].value, m['best'], m['worst']))
    sm = wb['Summary']; A_ = m['all']
    for k, e in (('n', A_['n']), ('sales', A_['sales']), ('gp', A_['gp']), ('pct', A_['pct']), ('ls', A_['ls']), ('lpct', A_['lpct']), ('ps', A_['ps']), ('ppct', A_['ppct']), ('hrs', A_['hrs']), ('eff', A_['eff']), ('below', m['below']), ('f1', m['flags']['Below total target']), ('f2', m['flags']['Labor below target']), ('f3', m['flags']['Parts below target'])):
        if not num(sm[S_[k]].value, e, 0.006): bad.append(('summary', k, sm[S_[k]].value, e))
    if sm[S_['best']].value != m['best'] or sm[S_['worst']].value != m['worst']: bad.append(('summary best/worst',))
    print('%s: formulas=%d errors=%d mismatches=%d' % (os.path.basename(fn), nform, len(errs), len(bad)), errs[:3], bad[:3]); return not errs and not bad, m
if __name__ == '__main__':
    allok = True; fn, S_ = build(DEF, 'Shop-Gross-Profit-Sheet.xlsx'); ok, m = verify(fn, DEF, S_); allok &= ok
    A_ = m['all']; print('default: %d ROs, sales %.0f, GP %.0f (%.1f%%), labor GP %.1f%%, parts GP %.1f%%, eff rate %.2f, flagged %d (%s), best %s worst %s' % (A_['n'], A_['sales'], A_['gp'], A_['pct'] * 100, A_['lpct'] * 100, A_['ppct'] * 100, A_['eff'], m['below'], m['flags'], m['best'], m['worst']))
    V2 = dict(DEF, tgt=(0.9, 0.9, 0.9), wk0=D(2026, 12, 28), m0=D(2026, 12, 1), types=['A', 'B', 'Unused'], log=[(D(2026, 12, 30), 'R1', 'A', 2, 300, 100, 0, 0), (D(2027, 1, 4), 'R2', 'B', 0, 0, 0, 50, 20), (D(2027, 1, 5), 'R3', 'A', 1.5, 0, 0, 0, 0), (D(2027, 1, 6), 'R4', 'B', 1, 100, 100, 100, 100), (D(2026, 11, 2), 'R5', 'A', 1, 50, 10, 10, 5)])
    f2, S2 = build(V2, 'edge.xlsx'); ok2, _ = verify(f2, V2, S2); allok &= ok2
    V3 = dict(DEF, log=[], types=['Only']); f3, S3 = build(V3, 'edge-empty.xlsx'); ok3, _ = verify(f3, V3, S3); allok &= ok3
    print('ALL OK' if allok else 'FAILURES'); sys.exit(0 if allok else 1)
