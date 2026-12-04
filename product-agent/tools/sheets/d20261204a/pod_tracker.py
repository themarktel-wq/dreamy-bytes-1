# POD Design Test Tracker. usage: python3 pod_tracker.py <outdir>
import sys, os, subprocess, shutil, random, datetime
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date; ASOF = D(2026, 12, 1)
SET = dict(asof=ASOF, minage=14, killdays=60, adlimit=30, profitfloor=0, fixviews=200)
THEMES = ['Dog lovers', 'Teacher gifts', 'Retro sunset', 'Nurse life', 'Funny coffee']
PRODUCTS = [('T-shirt', 'Platform A'), ('Mug', 'Platform A'), ('Hoodie', 'Platform B'), ('Poster', 'Platform B'), ('Tote bag', 'Platform A')]
def sample():
    r = random.Random(11); rows = []
    for i in range(25):
        th = THEMES[i % 5]; pr, pl = PRODUCTS[(i * 3) % 5]; launch = ASOF - datetime.timedelta(days=r.choice([5, 9, 20, 35, 48, 62, 75, 90, 110, 130]))
        views = r.choice([0, 25, 60, 140, 240, 420, 800, 1500]); orders = 0 if r.random() < 0.45 else r.randint(1, 9)
        rev = round(orders * r.choice([18, 22, 26, 34]), 2); cost = round(rev * 0.52, 2); fees = round(rev * 0.095, 2); ad = r.choice([0, 0, 6, 12, 25, 45, 80])
        rows.append(['SAMPLE-D%02d' % (i + 1), th, pr, pl, launch, views, int(views * 0.04), orders, rev, cost, fees, ad])
    rows[3][5:12] = [300, 12, 0, 0, 0, 0, 0]; rows[3][4] = ASOF - datetime.timedelta(days=30)   # fix case
    rows[4][4:12] = [ASOF - datetime.timedelta(days=90), 500, 20, 0, 0, 0, 0, 5]                   # kill: old, no orders
    rows[5][4:12] = [ASOF - datetime.timedelta(days=40), 900, 30, 5, 100.0, 52.0, 9.5, 60]          # kill: ad 60 > 30, profit -21.5
    rows[6][8:12] = [60.0, 30.0, 5.7, 0]; rows[6][7] = 3; rows[6][4] = ASOF - datetime.timedelta(days=50)  # keep, profit 24.3
    rows[7][4] = ASOF - datetime.timedelta(days=14)                                                 # exactly min age
    rows[8][4] = ASOF - datetime.timedelta(days=13)                                                 # too early
    rows[9][8:12] = [60.0, 30.0, 5.7, 0]; rows[9][7] = 3                                            # tie profit 24.3 with row 6
    return rows
DEF = dict(set=SET, rows=sample())
def verdict(S, r):
    age = (S['asof'] - r[4]).days; views, orders, ad = r[5], r[7], r[11]; profit = r[8] - r[9] - r[10] - r[11]
    if age < S['minage']: return 'Wait'
    if age >= S['killdays'] and orders == 0: return 'Kill'
    if ad > S['adlimit'] and profit < S['profitfloor']: return 'Kill'
    if views >= S['fixviews'] and orders == 0: return 'Fix'
    return 'Keep'
def model(v):
    S = v['set']; out = []
    for i, r in enumerate(v['rows']):
        profit = round(r[8] - r[9] - r[10] - r[11], 10); out.append(dict(profit=profit, ppv=profit / r[5] if r[5] > 0 else 0, conv=r[7] / r[5] if r[5] > 0 else 0, age=(S['asof'] - r[4]).days, verdict=verdict(S, r), key=profit + (6 + i) * 1e-9, row=r))
    srt = sorted(out, key=lambda o: o['key']); top = [o['row'][0] for o in reversed(srt)][:10]; bot = [o['row'][0] for o in srt][:10]
    th = {}
    for t in THEMES:
        L = [o for o in out if o['row'][1] == t]; th[t] = dict(n=len(L), orders=sum(o['row'][7] for o in L), views=sum(o['row'][5] for o in L), profit=sum(o['profit'] for o in L), kill=sum(1 for o in L if o['verdict'] == 'Kill'), fix=sum(1 for o in L if o['verdict'] == 'Fix'), keep=sum(1 for o in L if o['verdict'] == 'Keep'))
    return dict(rows=out, top=top, bot=bot, themes=th, counts={k: sum(1 for o in out if o['verdict'] == k) for k in ('Keep', 'Fix', 'Kill', 'Wait')})
FIRST, LAST = 6, 205
def build(v, name):
    bk = Book('podtrack', 'POD Design Test Tracker', '#7c3aed', 24, 'Keep, fix or kill every listing by your own numbers')
    bk.start('Tracks every design x product x platform from launch: views, favourites, orders, revenue, costs, fees and ad spend. It works out profit, profit per view, conversion and age, then labels each listing Keep, Fix, Kill or Wait using thresholds that YOU set on the Settings tab. A Themes tab shows which design themes earn per listing, and a Weekly tab lists your top 10 and bottom 10 listings by profit.',
             ['Settings tab: set the as-of date (type a date, or enter =TODAY() to follow the calendar) and your own rules. The starting numbers are only examples, not benchmarks.', 'Listings tab: one row per listing. Paste or type the yellow columns; the grey columns calculate. Up to 200 listings.', 'Themes tab: type your own theme names in the yellow cells (they must match the Theme column exactly).', 'Weekly tab: read the top 10 and bottom 10, then check the Fix and Kill rows on Listings.', 'Update views, orders and ad spend once a week and re-read the verdicts.', 'Column R on Listings is a hidden helper used to rank ties; leave it alone.'],
             ['Verdict order: Wait (younger than the minimum days) first; then Kill if the listing is old enough with zero orders; then Kill if ad spend is above your limit while profit is below your floor; then Fix if it has enough views but zero orders; otherwise Keep.', 'Profit = revenue - product and shipping cost - platform fees - ad spend. Enter fees and costs as totals for the listing.', 'No performance benchmarks are claimed. The 25 listings are SAMPLE data. Thresholds are yours to choose.'])
    se = bk.sheet('Settings'); bk.banner(se, 'Settings', 'Yellow = you type. Defaults are illustrative only.', 1); se.column_dimensions['A'].width = 46; se.column_dimensions['B'].width = 16; se.column_dimensions['C'].width = 60
    rows = [('As-of date (type a date or =TODAY())', v['set']['asof'], 'yyyy-mm-dd', 'Age is counted up to this date'), ('Minimum days before judging a listing', v['set']['minage'], INT, 'Younger listings are labelled Wait'), ('Kill rule 1: days live at least', v['set']['killdays'], INT, '... and zero orders'), ('Kill rule 2: ad spend above', v['set']['adlimit'], MONEY, '... and profit below the floor'), ('Kill rule 2: profit below', v['set']['profitfloor'], MONEY, 'The profit floor'), ('Fix rule: views at least', v['set']['fixviews'], INT, '... and zero orders (the listing is seen but does not sell)')]
    for i, (lab, val, fm, note) in enumerate(rows):
        bk.label(se, 5 + i, 1, lab, bold=False); bk.inp(se, 5 + i, 2, val, fm); se.cell(5 + i, 3, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
    ls = bk.sheet('Listings'); bk.banner(ls, 'Listings', 'One row per design x product x platform. Yellow = you type; grey = formulas.', 1)
    n = len(v['rows']); heads = ['Design ID', 'Theme / tag', 'Product', 'Platform', 'Launch date', 'Views', 'Favourites', 'Orders', 'Revenue', 'Product + shipping cost', 'Fees', 'Ad spend', 'Profit', 'Profit per view', 'Conversion (orders / views)', 'Age (days)', 'Verdict', 'Rank key']
    F = {12: '=IF(A{r}="","",I{r}-J{r}-K{r}-L{r})', 13: '=IF(A{r}="","",IF(F{r}>0,M{r}/F{r},0))', 14: '=IF(A{r}="","",IF(F{r}>0,H{r}/F{r},0))', 15: '=IF(OR(A{r}="",E{r}=""),"",Settings!$B$5-E{r})',
         16: '=IF(A{r}="","",IF(P{r}="","",IF(P{r}<Settings!$B$6,"Wait",IF(AND(P{r}>=Settings!$B$7,H{r}=0),"Kill",IF(AND(L{r}>Settings!$B$8,M{r}<Settings!$B$9),"Kill",IF(AND(F{r}>=Settings!$B$10,H{r}=0),"Fix","Keep"))))))', 17: '=IF(A{r}="","",M{r}+ROW()*0.000000001)'}
    bk.table(ls, 5, 1, heads, v['rows'], [14, 16, 12, 12, 12, 9, 10, 9, 12, 14, 10, 10, 12, 11, 13, 9, 10, 12], {4: 'yyyy-mm-dd', 5: INT, 6: INT, 7: INT, 8: MONEY, 9: MONEY, 10: MONEY, 11: MONEY, 12: MONEY, 13: '0.00', 14: PCT, 15: INT, 17: '0.000000000'}, F, extra=(LAST - FIRST + 1) - n)
    ls.row_dimensions[5].height = 44; ls.freeze_panes = 'B6'; ls.column_dimensions['R'].hidden = True
    rng = 'Q%d:Q%d' % (FIRST, LAST)
    for word, col, fc in (('Kill', 'FEE2E2', 'B91C1C'), ('Fix', 'FEF3C7', '92400E'), ('Keep', 'DCFCE7', '166534')): ls.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"%s"' % word], fill=fill(col), font=Font(color=fc, bold=True)))
    bk.cf_neg(ls, 'M%d:M%d' % (FIRST, LAST))
    th = bk.sheet('Themes'); bk.banner(th, 'Themes', 'Which design themes earn per listing. Type your own theme names (yellow); they must match the Theme column on Listings.', 1)
    R = lambda c: 'Listings!$%s$%d:$%s$%d' % (c, FIRST, c, LAST)
    TF = {1: '=IF(A{r}="","",COUNTIFS(%s,A{r}))' % R('B'), 2: '=IF(A{r}="","",SUMIFS(%s,%s,A{r}))' % (R('F'), R('B')), 3: '=IF(A{r}="","",SUMIFS(%s,%s,A{r}))' % (R('H'), R('B')), 4: '=IF(A{r}="","",SUMIFS(%s,%s,A{r}))' % (R('M'), R('B')), 5: '=IF(A{r}="","",IF(B{r}>0,E{r}/B{r},0))', 6: '=IF(A{r}="","",COUNTIFS(%s,A{r},%s,"Keep"))' % (R('B'), R('Q')), 7: '=IF(A{r}="","",COUNTIFS(%s,A{r},%s,"Fix"))' % (R('B'), R('Q')), 8: '=IF(A{r}="","",COUNTIFS(%s,A{r},%s,"Kill"))' % (R('B'), R('Q'))}
    bk.table(th, 5, 1, ['Theme', 'Listings', 'Views', 'Orders', 'Profit', 'Profit per listing', 'Keep', 'Fix', 'Kill'], [[t] for t in THEMES], [20, 10, 10, 10, 12, 14, 8, 8, 8], {1: INT, 2: INT, 3: INT, 4: MONEY, 5: MONEY, 6: INT, 7: INT, 8: INT}, TF, extra=15 - len(THEMES))
    bk.cf_neg(th, 'E6:F20'); bk.cf_bar(th, 'F6:F20')
    wk = bk.sheet('Weekly'); bk.banner(wk, 'Weekly review', 'Top 10 and bottom 10 listings by profit (ties are broken by row order). Counts of each verdict below.', 1)
    wk.column_dimensions['A'].width = 6
    for blk, (title, fn, r0) in enumerate((('TOP 10 BY PROFIT', 'LARGE', 5), ('BOTTOM 10 BY PROFIT', 'SMALL', 19))):
        bk.label(wk, r0, 2, title, color='7C3AED'); bk.head(wk, r0 + 1, 1, ['#', 'Design ID', 'Theme', 'Product', 'Platform', 'Orders', 'Profit', 'Verdict'], [6, 16, 16, 12, 12, 9, 12, 10])
        for k in range(10):
            r = r0 + 2 + k; wk.cell(r, 1, k + 1).border = BOX; m = 'MATCH(%s(%s,%d),%s,0)' % (fn, R('R'), k + 1, R('R'))
            for col, src, fm in ((2, 'A', None), (3, 'B', None), (4, 'C', None), (5, 'D', None), (6, 'H', INT), (7, 'M', MONEY), (8, 'Q', None)):
                x = wk.cell(r, col, '=IFERROR(INDEX(%s,%s),"")' % (R(src), m)); x.font = Font(name=FONT, size=10); x.border = BOX; x.fill = fill('F3F4F6')
                if fm: x.number_format = fm
    bk.label(wk, 33, 2, 'VERDICT COUNTS', color='7C3AED')
    for i, w in enumerate(('Keep', 'Fix', 'Kill', 'Wait')): bk.label(wk, 34 + i, 2, w, bold=False); bk.calc(wk, 34 + i, 3, '=COUNTIFS(%s,"%s")' % (R('Q'), w), INT)
    bk.cf_neg(wk, 'G7:G16'); bk.cf_neg(wk, 'G21:G30')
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
    m = model(v); bad = []; ls = wb['Listings']
    for i, o in enumerate(m['rows']):
        r = FIRST + i
        for col, key in ((13, 'profit'), (14, 'ppv'), (15, 'conv'), (16, 'age')):
            g = ls.cell(r, col).value
            if g is None or abs(g - o[key]) > 1e-6: bad.append((r, key, g, o[key]))
        if ls.cell(r, 17).value != o['verdict']: bad.append((r, 'verdict', ls.cell(r, 17).value, o['verdict']))
    for i in range(len(m['rows']), 200):
        if ls.cell(FIRST + i, 17).value not in (None, ''): bad.append(('blank row verdict', FIRST + i))
    wk = wb['Weekly']
    for k in range(10):
        t = wk.cell(7 + k, 2).value; b = wk.cell(21 + k, 2).value
        if t != (m['top'][k] if k < len(m['top']) else None) and not (t in (None, '') and k >= len(m['top'])): bad.append(('top', k, t, m['top'][k:k + 1]))
        if b != (m['bot'][k] if k < len(m['bot']) else None) and not (b in (None, '') and k >= len(m['bot'])): bad.append(('bottom', k, b, m['bot'][k:k + 1]))
    for i, w in enumerate(('Keep', 'Fix', 'Kill', 'Wait')):
        if wk.cell(34 + i, 3).value != m['counts'][w]: bad.append(('count', w, wk.cell(34 + i, 3).value, m['counts'][w]))
    tt = wb['Themes']
    for i, t in enumerate(THEMES):
        e = m['themes'][t]; got = [tt.cell(6 + i, c).value for c in (2, 3, 4, 5, 6, 7, 8, 9)]
        exp = [e['n'], e['views'], e['orders'], e['profit'], e['profit'] / e['n'] if e['n'] else 0, e['keep'], e['fix'], e['kill']]
        if any(g is None or abs(g - x) > 1e-6 for g, x in zip(got, exp)): bad.append(('theme', t, got, exp))
    print('%s: formulas=%d errors=%d mismatches=%d counts=%s' % (os.path.basename(fn), nform, len(errs), len(bad), m['counts']), errs[:3], bad[:4]); return not errs and not bad, m
if __name__ == '__main__':
    fn = build(DEF, 'POD-Design-Test-Tracker.xlsx'); ok, m = verify(fn, DEF); allok = ok
    print('top', m['top'][:3], 'bottom', m['bot'][:3]); print('tie rows 7 & 10 profit', m['rows'][6]['profit'], m['rows'][9]['profit'])
    V2 = dict(DEF, rows=DEF['rows'][:3], set=dict(SET, killdays=10, minage=0)); f2 = build(V2, 'edge-few.xlsx'); allok &= verify(f2, V2)[0]
    V3 = dict(DEF, rows=[]); f3 = build(V3, 'edge-empty.xlsx'); allok &= verify(f3, V3)[0]
    V4 = dict(DEF, rows=[['E1', 'Dog lovers', 'Mug', 'Platform A', ASOF - datetime.timedelta(days=100), 0, 0, 0, 0, 0, 0, 0], ['E2', 'Dog lovers', 'Mug', 'Platform A', ASOF - datetime.timedelta(days=100), 50, 1, 2, 40, 10, 4, 100]]); f4 = build(V4, 'edge-zero.xlsx'); allok &= verify(f4, V4)[0]
    print('ALL OK' if allok else 'FAILURES'); sys.exit(0 if allok else 1)
