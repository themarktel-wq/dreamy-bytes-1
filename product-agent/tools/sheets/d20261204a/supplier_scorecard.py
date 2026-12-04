# Dropship Supplier Scorecard Sheet. usage: python3 supplier_scorecard.py <outdir>
import sys, os, subprocess, shutil, random, datetime
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date; ASOF = D(2026, 11, 20)
SUPP = [('SAMPLE Supplier A', 'China', 4, 12), ('SAMPLE Supplier B', 'USA', 2, 6), ('SAMPLE Supplier C', 'Turkey', 3, 9), ('SAMPLE Supplier D', 'China', 5, 15), ('SAMPLE Supplier E (no orders yet)', 'UK', 2, 5)]
SETS = dict(cbfee=15.0, flag=80.0, weights=[1, 1, 1, 1, 1, 1])
def sample():
    r = random.Random(5); rows = []
    prof = {'SAMPLE Supplier A': (2, 4, 0.20, 0.05, 0.02), 'SAMPLE Supplier B': (0, 1, 0.02, 0.01, 0.0), 'SAMPLE Supplier C': (1, 3, 0.10, 0.03, 0.0), 'SAMPLE Supplier D': (3, 6, 0.40, 0.15, 0.05)}
    for i in range(40):
        s = SUPP[i % 4]; pp = prof[s[0]]; od = D(2026, 9, 1) + datetime.timedelta(days=i * 2); val = round(r.choice([24, 32, 45, 60, 80]), 2); cost = round(val * 0.45, 2)
        late_ = r.random() < {'SAMPLE Supplier A': .35, 'SAMPLE Supplier B': .05, 'SAMPLE Supplier C': .2, 'SAMPLE Supplier D': .55}[s[0]]
        shipped = od + datetime.timedelta(days=max(1, s[2] + (r.randint(1, pp[0] + 1) if late_ else -r.randint(0, 1)))); transit = s[3] + (r.randint(0, pp[1]) if late_ else -r.randint(0, 2))
        deliv = shipped + datetime.timedelta(days=max(1, transit)); deliv = deliv if deliv <= ASOF else None
        refund = round(val * r.choice([0.5, 1.0]), 2) if r.random() < pp[3] * 2 else 0; cb = 'Y' if r.random() < pp[4] * 3 else 'N'; comm = 'Y' if r.random() < pp[2] * 0.5 else 'N'
        rows.append(['SAMPLE-%03d' % (i + 1), od, s[0], r.choice(['Phone case', 'LED lamp', 'Yoga mat', 'Pet bowl', 'Desk organiser']), val, cost, shipped, deliv, comm, refund, cb, 'SAMPLE note' if comm == 'Y' else None])
    rows[0][7] = None; rows[1][9] = 20.0
    return rows
DEF = dict(supp=SUPP, sets=SETS, rows=sample())
def model(v):
    sp = {s[0]: s for s in v['supp']}; W = v['sets']['weights']; res = {}; recs = []
    for r in v['rows']:
        s = sp[r[2]]; proc = (r[6] - r[1]).days if r[6] else None; dl = (r[7] - r[6]).days if (r[7] and r[6]) else None
        prom = r[1] + datetime.timedelta(days=s[2] + s[3]); late = None if not r[7] else (1 if r[7] > prom else 0); recs.append(dict(r=r, proc=proc, dl=dl, late=late))
    for s in v['supp']:
        L = [x for x in recs if x['r'][2] == s[0]]; n = len(L)
        if n == 0: res[s[0]] = dict(n=0); continue
        procs = [x['proc'] for x in L if x['proc'] is not None]; dls = [x['dl'] for x in L if x['dl'] is not None]; lates = [x['late'] for x in L if x['late'] is not None]
        val = sum(x['r'][4] for x in L); ref = sum(x['r'][9] or 0 for x in L); cb = sum(1 for x in L if x['r'][10] == 'Y'); cm = sum(1 for x in L if x['r'][8] == 'Y')
        ap = sum(procs) / len(procs) if procs else None; ad = sum(dls) / len(dls) if dls else None; lp = sum(lates) / len(lates) if lates else None
        problem = ref + cb * v['sets']['cbfee']
        sc = [None if ap is None else (100 if ap <= s[2] else 100 * s[2] / ap), None if ad is None else (100 if ad <= s[3] else 100 * s[3] / ad), None if lp is None else 100 * (1 - lp), max(0, 100 * (1 - ref / val)) if val > 0 else None, max(0, 100 * (1 - cb / n)), max(0, 100 * (1 - cm / n))]
        num = sum(w * x for w, x in zip(W, sc) if x is not None); den = sum(w for w, x in zip(W, sc) if x is not None)
        res[s[0]] = dict(n=n, ap=ap, ad=ad, late=lp, refpct=ref / val if val > 0 else 0, cb=cb, cm=cm, problem=problem, ppo=problem / n, scores=sc, comp=num / den if den > 0 else None)
    ranked = sorted([k for k in res if res[k]['n'] > 0 and res[k]['comp'] is not None], key=lambda k: -res[k]['comp'])
    return dict(res=res, ranked=ranked, recs=recs)
F, L_ = 6, 305; SF, SL = 7, 16
def build(v, name):
    bk = Book('supp', 'Dropship Supplier Scorecard Sheet', '#0e7490', 24, 'Score every supplier from your own orders')
    bk.start('Scores each of your dropshipping suppliers from your own order records: how long they take to ship, how long delivery takes, how often orders arrive after the promised date, refunds, chargebacks and communication problems. It shows the cost of problems per order and a composite score with weights you choose, then ranks the suppliers so you have evidence for keeping, warning or switching.',
             ['Suppliers tab: list each supplier with the processing days and delivery days they promise (up to 10 suppliers).', 'Settings tab: type the fee you pay per chargeback, the score below which a supplier is flagged for review, and your six weights (default: all equal).', 'Orders tab: one row per order with the order date, supplier, order value, supplier cost, date shipped, date delivered (leave blank until it arrives), refund amount, chargeback Y/N and communication issue Y/N. Up to 300 orders.', 'Scorecard tab: read each supplier\'s averages, late %, refund %, problem cost per order and composite score.', 'Dashboard tab: ranking, flags and the supplier costing you the most per order.'],
             ['Processing days = date shipped minus order date. Delivery days = date delivered minus date shipped. The promised delivery date is order date + promised processing days + promised delivery days; an order is late when delivered after it. Orders without a delivered date are not counted in delivery averages or late %.', 'Each score runs 0 to 100: processing and delivery = 100 if on promise, otherwise 100 x promised / actual; late, refund, chargeback and communication = 100 x (1 - rate). Composite = weighted average of the scores that can be calculated.', 'Problem cost = refunds + number of chargebacks x your chargeback fee. It does not include lost customers or bad reviews.', 'Sample data (40 orders) is labelled SAMPLE. Any figures about how many shoppers stop buying after delays are claims from vendor or study sources, not measured here; use your own data.'])
    su = bk.sheet('Suppliers'); bk.banner(su, 'Suppliers', 'Yellow = you type. Up to 10 suppliers.', 1)
    bk.table(su, 5, 1, ['Supplier', 'Country', 'Promised processing days', 'Promised delivery days'], [list(s) for s in v['supp']], [34, 14, 16, 16], {2: INT, 3: INT}, {}, extra=10 - len(v['supp'])); su.row_dimensions[5].height = 44
    se = bk.sheet('Settings'); bk.banner(se, 'Settings', 'Yellow = you type.', 1); se.column_dimensions['A'].width = 40
    bk.label(se, 5, 1, 'Cost per chargeback (fee you pay)', bold=False); bk.inp(se, 5, 2, v['sets']['cbfee'], MONEY); bk.label(se, 6, 1, 'Flag suppliers with a composite score below', bold=False); bk.inp(se, 6, 2, v['sets']['flag'], '0')
    bk.label(se, 8, 1, 'WEIGHTS (any positive numbers; they are normalised)', color='0E7490'); names = ['Processing time', 'Delivery time', 'On-time delivery', 'Refunds', 'Chargebacks', 'Communication']
    for i, (nm, w) in enumerate(zip(names, v['sets']['weights'])): c = se.cell(9, 2 + i, nm); c.font = Font(name=FONT, bold=True, size=9); c.alignment = Alignment(wrap_text=True, horizontal='center'); se.column_dimensions[CL(2 + i)].width = 14; bk.inp(se, 10, 2 + i, w, '0.0')
    bk.label(se, 10, 1, 'Weight', bold=False)
    od = bk.sheet('Orders'); bk.banner(od, 'Orders', 'One row per order. Leave Date delivered blank until the parcel arrives.', 1)
    n = len(v['rows']); heads = ['Order ID', 'Order date', 'Supplier', 'Product', 'Order value', 'Supplier cost', 'Date shipped', 'Date delivered', 'Communication issue (Y/N)', 'Refund amount', 'Chargeback (Y/N)', 'Complaint note', 'Processing days', 'Delivery days', 'Promised delivery date', 'Late (1 = yes)']
    RW = '$%d:$%d' % (F, L_)
    FM = {12: '=IF(OR(G{r}="",B{r}=""),"",G{r}-B{r})', 13: '=IF(OR(H{r}="",G{r}=""),"",H{r}-G{r})', 14: '=IF(OR(C{r}="",B{r}=""),"",B{r}+IFERROR(INDEX(Suppliers!$C$6:$C$15,MATCH(C{r},Suppliers!$A$6:$A$15,0)),0)+IFERROR(INDEX(Suppliers!$D$6:$D$15,MATCH(C{r},Suppliers!$A$6:$A$15,0)),0))', 15: '=IF(OR(H{r}="",O{r}=""),"",IF(H{r}>O{r},1,0))'}
    bk.table(od, 5, 1, heads, v['rows'], [12, 12, 30, 16, 12, 12, 12, 12, 13, 12, 12, 18, 11, 11, 13, 9], {1: 'yyyy-mm-dd', 4: MONEY, 5: MONEY, 6: 'yyyy-mm-dd', 7: 'yyyy-mm-dd', 9: MONEY, 12: INT, 13: INT, 14: 'yyyy-mm-dd', 15: INT}, FM, extra=(L_ - F + 1) - n,
             validations={2: 'Suppliers!$A$6:$A$15', 8: ['Y', 'N'], 10: ['Y', 'N']}); od.row_dimensions[5].height = 44
    O = lambda c: 'Orders!$%s$%d:$%s$%d' % (c, F, c, L_)
    sc = bk.sheet('Scorecard'); bk.banner(sc, 'Scorecard', 'One row per supplier, all from your Orders tab. Scores are 0 to 100 (higher is better).', 1)
    heads = ['Supplier', 'Orders', 'Avg processing days', 'Avg delivery days', 'Late %', 'Refunds % of value', 'Chargebacks', 'Communication issues', 'Problem cost', 'Problem cost per order', 'Processing score', 'Delivery score', 'On-time score', 'Refund score', 'Chargeback score', 'Comms score', 'Composite score', 'Rank']
    S = lambda c: '%s{r}' % c
    sup = lambda col: 'IFERROR(INDEX(Suppliers!$%s$6:$%s$15,MATCH($A{r},Suppliers!$A$6:$A$15,0)),0)' % (col, col)
    SFM = {0: '=IF(Suppliers!A6="","",Suppliers!A6)'.replace('A6', 'A{rr}'), 1: '=IF(A{r}="","",COUNTIFS(%s,A{r}))' % O('C'), 2: '=IF(OR(A{r}="",B{r}=0),"",IFERROR(AVERAGEIFS(%s,%s,A{r}),""))' % (O('M'), O('C')), 3: '=IF(OR(A{r}="",B{r}=0),"",IFERROR(AVERAGEIFS(%s,%s,A{r}),""))' % (O('N'), O('C')),
           4: '=IF(OR(A{r}="",B{r}=0),"",IFERROR(SUMIFS(%s,%s,A{r})/COUNTIFS(%s,A{r},%s,">=0"),""))' % (O('P'), O('C'), O('C'), O('P')), 5: '=IF(OR(A{r}="",B{r}=0),"",IFERROR(SUMIFS(%s,%s,A{r})/SUMIFS(%s,%s,A{r}),0))' % (O('J'), O('C'), O('E'), O('C')),
           6: '=IF(OR(A{r}="",B{r}=0),"",COUNTIFS(%s,A{r},%s,"Y"))' % (O('C'), O('K')), 7: '=IF(OR(A{r}="",B{r}=0),"",COUNTIFS(%s,A{r},%s,"Y"))' % (O('C'), O('I')), 8: '=IF(OR(A{r}="",B{r}=0),"",SUMIFS(%s,%s,A{r})+G{r}*Settings!$B$5)' % (O('J'), O('C')), 9: '=IF(OR(A{r}="",B{r}=0),"",I{r}/B{r})',
           10: '=IF(OR(A{r}="",B{r}=0),"",IF(C{r}="","",IF(C{r}<=%s,100,100*%s/C{r})))' % (sup('C'), sup('C')), 11: '=IF(OR(A{r}="",B{r}=0),"",IF(D{r}="","",IF(D{r}<=%s,100,100*%s/D{r})))' % (sup('D'), sup('D')), 12: '=IF(OR(A{r}="",B{r}=0),"",IF(E{r}="","",100*(1-E{r})))',
           13: '=IF(OR(A{r}="",B{r}=0),"",IF(SUMIFS(%s,%s,A{r})>0,MAX(0,100*(1-F{r})),""))' % (O('E'), O('C')), 14: '=IF(OR(A{r}="",B{r}=0),"",MAX(0,100*(1-G{r}/B{r})))', 15: '=IF(OR(A{r}="",B{r}=0),"",MAX(0,100*(1-H{r}/B{r})))',
           16: '=IF(OR(A{r}="",B{r}=0),"",IFERROR(SUMPRODUCT(Settings!$B$10:$G$10,K{r}:P{r})/SUMPRODUCT(Settings!$B$10:$G$10*ISNUMBER(K{r}:P{r})),""))', 17: '=IF(Q{r}="","",RANK(Q{r},$Q$%d:$Q$%d)+COUNTIF($Q$%d:Q{r},Q{r})-1)' % (SF, SL, SF)}
    bk.head(sc, 6, 1, heads, [30, 8, 11, 11, 9, 11, 11, 13, 12, 12, 11, 11, 11, 11, 11, 11, 12, 7])
    sc.row_dimensions[6].height = 48; fm = {1: INT, 2: '0.0', 3: '0.0', 4: PCT, 5: PCT, 6: INT, 7: INT, 8: MONEY, 9: MONEY, 10: '0.0', 11: '0.0', 12: '0.0', 13: '0.0', 14: '0.0', 15: '0.0', 16: '0.0', 17: INT}
    for k in range(10):
        r = SF + k
        for j in range(18):
            f = SFM[j].replace('{rr}', str(6 + k)).replace('{r}', str(r)) if j != 0 else '=IF(Suppliers!A%d="","",Suppliers!A%d)' % (6 + k, 6 + k)
            if j == 17: f = SFM[j].replace('{r}', str(r))
            x = sc.cell(r, j + 1, f); x.font = Font(name=FONT, size=10); x.border = BOX; x.fill = fill('F3F4F6')
            if j in fm: x.number_format = fm[j]
    sc.freeze_panes = 'B7'; bk.cf_bar(sc, 'Q%d:Q%d' % (SF, SL), '0E7490')
    db = bk.sheet('Dashboard'); bk.banner(db, 'Dashboard', 'Ranking by composite score, with flags. Supplier costing you the most per order is shown at the top.', 1)
    bk.kpi(db, 5, 1, 'COSTS MOST PER ORDER (problems)', '=IFERROR(INDEX(Scorecard!$A$%d:$A$%d,MATCH(MAX(Scorecard!$J$%d:$J$%d),Scorecard!$J$%d:$J$%d,0)),"")' % (SF, SL, SF, SL, SF, SL), '@', 3, '0E7490')
    bk.kpi(db, 5, 4, 'PROBLEM COST PER ORDER', '=IFERROR(MAX(Scorecard!$J$%d:$J$%d),0)' % (SF, SL), MONEY, 2, 'B91C1C'); bk.kpi(db, 5, 6, 'SUPPLIERS FLAGGED', '=COUNTIF($F$11:$F$20,"Review")', INT, 2, 'B45309')
    bk.head(db, 10, 1, ['Supplier', 'Rank', 'Composite score', 'Orders', 'Problem cost per order', 'Flag'], [34, 8, 12, 9, 14, 12])
    for k in range(10):
        r = 11 + k; m = 'MATCH(%d,Scorecard!$R$%d:$R$%d,0)' % (k + 1, SF, SL)
        for col, src, f2 in ((1, 'A', None), (3, 'Q', '0.0'), (4, 'B', INT), (5, 'J', MONEY)):
            x = db.cell(r, col, '=IFERROR(INDEX(Scorecard!$%s$%d:$%s$%d,%s),"")' % (src, SF, src, SL, m)); x.font = Font(name=FONT, size=10); x.border = BOX; x.fill = fill('F3F4F6')
            if f2: x.number_format = f2
        x = db.cell(r, 2, '=IF(A%d="","",%d)' % (r, k + 1)); x.border = BOX; x.fill = fill('F3F4F6'); x.font = Font(name=FONT, size=10)
        x = db.cell(r, 6, '=IF(A%d="","",IF(C%d<Settings!$B$6,"Review","OK"))' % (r, r)); x.border = BOX; x.fill = fill('F3F4F6'); x.font = Font(name=FONT, size=10, bold=True)
    db.conditional_formatting.add('F11:F20', CellIsRule(operator='equal', formula=['"Review"'], fill=fill('FEE2E2'), font=Font(color='B91C1C', bold=True)))
    bk.bar(db, 'H5', 'Composite score by supplier', Reference(db, min_col=1, min_row=11, max_row=14), Reference(db, min_col=3, min_row=10, max_row=14), 14, 7)
    p = bk.save(OUT); fn = os.path.join(OUT, name); os.replace(p, fn); return fn
def verify(fn, v):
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
    m = model(v); bad = []; sc = wb['Scorecard']; od = wb['Orders']
    for i, x in enumerate(m['recs']):
        r = F + i; g = [od.cell(r, c).value for c in (13, 14, 16)]; e = [x['proc'], x['dl'], x['late']]
        for a, b in zip(g, e):
            if (b is None and a not in (None, '')) or (b is not None and (a is None or a == '' or abs(a - b) > 1e-9)): bad.append(('order', r, g, e)); break
    for k, s in enumerate(v['supp']):
        r = SF + k; e = m['res'][s[0]]; row = [sc.cell(r, c).value for c in range(1, 19)]
        if e['n'] == 0:
            if row[1] != 0 or row[16] not in (None, ''): bad.append(('zero', s[0], row))
            continue
        exp = [s[0], e['n'], e['ap'], e['ad'], e['late'], e['refpct'], e['cb'], e['cm'], e['problem'], e['ppo']] + e['scores'] + [e['comp']]
        for j, (a, b) in enumerate(zip(row[:17], exp)):
            if (b is None and a not in (None, '')) or (b is not None and not isinstance(b, str) and (a is None or a == '' or abs(a - b) > 1e-6)) or (isinstance(b, str) and a != b): bad.append(('score', s[0], j, a, b))
    db = wb['Dashboard']
    for k, nme in enumerate(m['ranked']):
        if db.cell(11 + k, 1).value != nme: bad.append(('rank', k, db.cell(11 + k, 1).value, nme))
    top = max((r for r in m['res'].values() if r['n'] > 0), key=lambda r: r['ppo'], default=None)
    if top is not None:
        nm = [k for k, r in m['res'].items() if r is top][0]
        if db['A6'].value != nm: bad.append(('costliest', db['A6'].value, nm))
    print('%s: formulas=%d errors=%d mismatches=%d ranked=%s' % (os.path.basename(fn), nform, len(errs), len(bad), [(k, round(m['res'][k]['comp'], 1)) for k in m['ranked']]), errs[:3], bad[:4]); return not errs and not bad, m
if __name__ == '__main__':
    fn = build(DEF, 'Dropship-Supplier-Scorecard-Sheet.xlsx'); ok, m = verify(fn, DEF); allok = ok
    for k, r in m['res'].items():
        if r['n']: print('  %s n=%d late=%s refund=%.1f%% cb=%d ppo=%.2f' % (k, r['n'], r['late'], r['refpct'] * 100, r['cb'], r['ppo']))
    V2 = dict(DEF, sets=dict(SETS, weights=[3, 0, 1, 1, 5, 0], cbfee=40.0)); f2 = build(V2, 'edge-weights.xlsx'); allok &= verify(f2, V2)[0]
    V3 = dict(DEF, rows=[], ); f3 = build(V3, 'edge-empty.xlsx'); allok &= verify(f3, V3)[0]
    V4 = dict(DEF, rows=[['E1', D(2026, 10, 1), 'SAMPLE Supplier A', 'x', 0, 0, D(2026, 10, 3), None, 'N', 0, 'N', None], ['E2', D(2026, 10, 1), 'SAMPLE Supplier B', 'x', 50, 20, D(2026, 10, 2), D(2026, 10, 9), 'Y', 10, 'Y', None]]); f4 = build(V4, 'edge-few.xlsx'); allok &= verify(f4, V4)[0]
    print('ALL OK' if allok else 'FAILURES'); sys.exit(0 if allok else 1)
