# Lane C 2026-12-06 S4b backfill: C07 Departure Ledger and C08 Seasonal Cash Planner (tour guides).
# usage (from tools/sheets/d20261206c4): python3 lanec4.py out ; python3 ../verify.py
import sys, os, json, datetime, math
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date
META = []
NOTE = Font(name=FONT, size=9, italic=True, color='6B7280')
EPOCH = D(1899, 12, 30)
def addmonths(d, k):
    m = d.month - 1 + k; return D(d.year + m // 12, m % 12 + 1, 1)

# ============================ C07 Departure Ledger ============================
TOURS = ['Old Town Walk', 'Food Market Tour', 'Sunset Harbour Walk']
GUIDES = ['Guide A', 'Guide B', 'Guide C']
def deps():
    rows = []; base = D(2026, 10, 3)
    for i in range(20):
        dt = base + datetime.timedelta(days=i * 3 + (i % 2)); t = i % 3; cap = [14, 10, 16][t]
        direct = [4, 3, 5][t] + (i % 4); ota = [5, 4, 6][t] + (i % 3)
        if direct + ota > cap: ota = cap - direct
        price = [35, 55, 30][t]; comm = [0.25, 0.20, 0.27][t]
        rows.append([dt, TOURS[t], GUIDES[(i + t) % 3], cap, direct, ota, price, comm, [40, 90, 35][t] + (i % 2) * 10, [60, 80, 55][t], (direct + ota) * [2.0, 1.5, 2.5][t]])
    return rows
DEP = deps()
def c07():
    bk = Book('DepartureLedger', 'Departure Ledger', '#7c2d12', 22, 'One row per departure: headcount, channel, net per seat and guide pay.')
    bk.start('A ledger for small tour operators and guides. Log each departure once: date, tour, guide, capacity, guests booked direct and through an online marketplace (OTA), the price, the marketplace commission, your costs, the guide\'s fixed pay and any tips. The workbook keeps direct and OTA revenue separate, works out net per guest and per available seat, utilisation, and totals by tour, by month and per guide.',
      ['Setup tab: list your tours and your guides (they feed the drop-downs). Set the first month for the monthly view.',
       'Departures tab: one row per departure. Type in the yellow columns; the grey columns are worked out. Delete the 20 sample rows and enter your own (up to 400 rows).',
       'Summary tab: net by tour (departures, guests, utilisation, direct share, net per guest) and by month.',
       'Guide payouts tab: for each guide, departures, fixed pay and tips for the month range you choose.',
       'Rows marked CHECK have more guests than capacity.'],
      ['Revenue columns are kept apart: direct revenue is guests x price; OTA gross is guests x price; OTA commission is OTA gross x commission %. Net revenue = direct + OTA gross - commission. Net after costs = net revenue - costs - guide pay.',
       'Tips are shown separately and are NOT counted as business revenue: they usually belong to the guide. Check how tips are treated where you work. Headcount disputes are easier to settle when each departure has a recorded direct and OTA count.',
       'All sample tours, prices, commission rates and costs are made up. Marketplace commissions vary by platform and country: enter your own contract rate. This is a record-keeping tool, not tax or accounting advice.'])
    st = bk.sheet('Setup'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 34; st.column_dimensions['D'].width = 26
    bk.banner(st, 'Setup', 'Tours, guides and the first month of the monthly view.', 2)
    bk.head(st, 5, 2, ['Tours (up to 10)']); bk.head(st, 5, 4, ['Guides (up to 10)'])
    for i in range(10): bk.inp(st, 6 + i, 2, TOURS[i] if i < len(TOURS) else None); bk.inp(st, 6 + i, 4, GUIDES[i] if i < len(GUIDES) else None)
    bk.label(st, 18, 2, 'First month of the monthly view', bold=False); bk.inp(st, 18, 3, D(2026, 10, 1), DATE)
    dp = bk.sheet('Departures'); dp.column_dimensions['A'].width = 3
    bk.banner(dp, 'Departures', 'One row per departure. Grey columns calculate themselves.', 2)
    P0, P1 = 6, 405
    hdr = ['Date', 'Tour', 'Guide', 'Capacity', 'Guests direct', 'Guests OTA', 'Price per guest', 'OTA commission %', 'Costs (permits, transport, etc.)', 'Guide fixed pay', 'Tips collected',
           'Total guests', 'Utilisation', 'Direct revenue', 'OTA gross', 'OTA commission', 'Net revenue', 'Net after costs and pay', 'Net per guest', 'Net per available seat', 'Check']
    f = {11: '=IF(B{r}="","",F{r}+G{r})', 12: '=IF(OR(B{r}="",E{r}=0),"",M{r}/E{r})', 13: '=IF(B{r}="","",F{r}*H{r})', 14: '=IF(B{r}="","",G{r}*H{r})', 15: '=IF(B{r}="","",ROUND(P{r}*I{r},2))',
         16: '=IF(B{r}="","",O{r}+P{r}-Q{r})', 17: '=IF(B{r}="","",R{r}-J{r}-K{r})', 18: '=IF(OR(B{r}="",M{r}=0),"",S{r}/M{r})', 19: '=IF(OR(B{r}="",E{r}=0),"",S{r}/E{r})', 20: '=IF(B{r}="","",IF(M{r}>E{r},"CHECK: over capacity","ok"))'}
    bk.table(dp, 5, 2, hdr, [r for r in DEP], widths=[12, 22, 12, 10, 10, 10, 11, 12, 14, 12, 11, 10, 11, 12, 12, 12, 12, 14, 11, 13, 20],
             fmts={0: DATE, 3: '0', 4: '0', 5: '0', 6: MONEY, 7: '0%', 8: MONEY, 9: MONEY, 10: MONEY, 11: '0', 12: '0%', 13: MONEY, 14: MONEY, 15: MONEY, 16: MONEY, 17: MONEY, 18: MONEY, 19: MONEY},
             formulas=f, extra=P1 - P0 + 1 - len(DEP), validations={1: '=Setup!$B$6:$B$15', 2: '=Setup!$D$6:$D$15'})
    bk.cf_formula(dp, 'V%d:V%d' % (P0, P1), 'LEFT(V%d,5)="CHECK"' % P0)
    R = lambda c: 'Departures!$%s$%d:$%s$%d' % (c, P0, c, P1)
    sm = bk.sheet('Summary', tab='F59E0B'); sm.column_dimensions['A'].width = 3; sm.column_dimensions['B'].width = 26
    for c in 'CDEFGHIJK': sm.column_dimensions[c].width = 14
    bk.banner(sm, 'Summary', 'By tour and by month.', 2)
    bk.head(sm, 5, 2, ['Tour', 'Departures', 'Guests', 'Utilisation', 'Direct share of guests', 'Net revenue', 'Net after costs and pay', 'Net per guest', 'Net per available seat'])
    for i in range(10):
        r = 6 + i; tr = 6 + i
        bk.calc(sm, r, 2, '=IF(Setup!B%d="","",Setup!B%d)' % (tr, tr))
        c = lambda col: 'SUMIFS(%s,%s,$B%d)' % (R(col), R('C'), r)
        bk.calc(sm, r, 3, '=IF($B%d="","",COUNTIFS(%s,$B%d))' % (r, R('C'), r), '0')
        bk.calc(sm, r, 4, '=IF($B%d="","",%s)' % (r, c('M')), '0')
        bk.calc(sm, r, 5, '=IF(OR($B%d="",%s=0),"",D%d/%s)' % (r, c('E'), r, c('E')), '0.0%')
        bk.calc(sm, r, 6, '=IF(OR($B%d="",D%d=0),"",%s/D%d)' % (r, r, c('F'), r), '0.0%')
        bk.calc(sm, r, 7, '=IF($B%d="","",%s)' % (r, c('R')), MONEY0)
        bk.calc(sm, r, 8, '=IF($B%d="","",%s)' % (r, c('S')), MONEY0)
        bk.calc(sm, r, 9, '=IF(OR($B%d="",D%d=0),"",H%d/D%d)' % (r, r, r, r), MONEY)
        bk.calc(sm, r, 10, '=IF(OR($B%d="",%s=0),"",H%d/%s)' % (r, c('E'), r, c('E')), MONEY)
    bk.label(sm, 17, 2, 'ALL TOURS', bold=True)
    bk.calc(sm, 17, 3, '=SUM(C6:C15)', '0', bold=True); bk.calc(sm, 17, 4, '=SUM(D6:D15)', '0', bold=True); bk.calc(sm, 17, 5, '=IF(SUM(%s)=0,"",D17/SUM(%s))' % (R('E'), R('E')), '0.0%', bold=True)
    bk.calc(sm, 17, 6, '=IF(D17=0,"",SUM(%s)/D17)' % R('F'), '0.0%', bold=True); bk.calc(sm, 17, 7, '=SUM(G6:G15)', MONEY0, bold=True); bk.calc(sm, 17, 8, '=SUM(H6:H15)', MONEY0, bold=True)
    bk.calc(sm, 17, 9, '=IF(D17=0,"",H17/D17)', MONEY, bold=True)
    bk.cf_neg(sm, 'H6:J17')
    bk.head(sm, 20, 2, ['Month', 'Departures', 'Guests', 'Net revenue', 'Net after costs and pay', 'Tips collected'])
    for k in range(12):
        r = 21 + k
        bk.calc(sm, r, 2, '=EDATE(Setup!$C$18,%d)' % k, 'mmm yyyy')
        rng = '%s,">="&$B%d,%s,"<"&EDATE($B%d,1)' % (R('B'), r, R('B'), r)
        bk.calc(sm, r, 3, '=COUNTIFS(%s)' % rng, '0'); bk.calc(sm, r, 4, '=SUMIFS(%s,%s)' % (R('M'), rng), '0'); bk.calc(sm, r, 5, '=SUMIFS(%s,%s)' % (R('R'), rng), MONEY0)
        bk.calc(sm, r, 6, '=SUMIFS(%s,%s)' % (R('S'), rng), MONEY0); bk.calc(sm, r, 7, '=SUMIFS(%s,%s)' % (R('L'), rng), MONEY0)
    bk.bar(sm, 'I20', 'Net after costs and pay by month', Reference(sm, min_col=2, min_row=21, max_row=32), Reference(sm, min_col=6, min_row=20, max_row=32), w=14, h=7.5)
    gp = bk.sheet('Guide payouts', tab='10B981'); gp.column_dimensions['A'].width = 3; gp.column_dimensions['B'].width = 24
    bk.banner(gp, 'Guide payouts', 'Fixed pay plus tips per guide for the dates you choose.', 2)
    bk.label(gp, 4, 2, 'From', bold=False); bk.inp(gp, 4, 3, D(2026, 10, 1), DATE); bk.label(gp, 5, 2, 'To', bold=False); bk.inp(gp, 5, 3, D(2026, 11, 30), DATE)
    bk.head(gp, 7, 2, ['Guide', 'Departures', 'Guests', 'Fixed pay', 'Tips', 'Total to guide'], [24, 13, 11, 13, 13, 15])
    for i in range(10):
        r = 8 + i; gr = 6 + i
        bk.calc(gp, r, 2, '=IF(Setup!D%d="","",Setup!D%d)' % (gr, gr))
        rng = '%s,$B%d,%s,">="&$C$4,%s,"<="&$C$5' % (R('D'), r, R('B'), R('B'))
        bk.calc(gp, r, 3, '=IF($B%d="","",COUNTIFS(%s))' % (r, rng), '0'); bk.calc(gp, r, 4, '=IF($B%d="","",SUMIFS(%s,%s))' % (r, R('M'), rng), '0')
        bk.calc(gp, r, 5, '=IF($B%d="","",SUMIFS(%s,%s))' % (r, R('K'), rng), MONEY); bk.calc(gp, r, 6, '=IF($B%d="","",SUMIFS(%s,%s))' % (r, R('L'), rng), MONEY); bk.calc(gp, r, 7, '=IF($B%d="","",E%d+F%d)' % (r, r, r), MONEY, bold=True)
    bk.label(gp, 18, 2, 'TOTAL', bold=True)
    for col, fmt in ((3, '0'), (4, '0'), (5, MONEY), (6, MONEY), (7, MONEY)): bk.calc(gp, 18, col, '=SUM(%s8:%s17)' % (CL(col), CL(col)), fmt, bold=True)
    gp.cell(20, 2, 'Fixed pay and tips are what you recorded per departure. Whether guides are employees or contractors, and how tips are taxed, depends on where you work: this sheet only adds up your records.').font = NOTE
    # ---- checks
    def calc(r):
        dt, tour, g, cap, di, ot, pr, cm, cost, pay, tip = r
        tg = di + ot; dr = di * pr; og = ot * pr; oc = round(og * cm, 2); nr = dr + og - oc; net = nr - cost - pay
        return dict(tg=tg, ut=tg / cap, dr=dr, og=og, oc=oc, nr=nr, net=net, pg=net / tg, ps=net / cap)
    for i in (0, 1, 7):
        c = calc(DEP[i]); r = 6 + i
        bk.check('Departures', 'M%d' % r, c['tg']); bk.check('Departures', 'N%d' % r, c['ut']); bk.check('Departures', 'O%d' % r, c['dr']); bk.check('Departures', 'P%d' % r, c['og']); bk.check('Departures', 'Q%d' % r, c['oc'])
        bk.check('Departures', 'R%d' % r, c['nr']); bk.check('Departures', 'S%d' % r, c['net']); bk.check('Departures', 'T%d' % r, c['pg']); bk.check('Departures', 'U%d' % r, c['ps']); bk.check('Departures', 'V%d' % r, 'ok')
    bk.check('Departures', 'B26', None)
    for ti, tn in enumerate(TOURS):
        rs = [r for r in DEP if r[1] == tn]; cs = [calc(r) for r in rs]; r = 6 + ti
        tg = sum(c['tg'] for c in cs); capsum = sum(x[3] for x in rs)
        bk.check('Summary', 'C%d' % r, len(rs)); bk.check('Summary', 'D%d' % r, tg); bk.check('Summary', 'E%d' % r, tg / capsum); bk.check('Summary', 'F%d' % r, sum(x[4] for x in rs) / tg)
        bk.check('Summary', 'G%d' % r, sum(c['nr'] for c in cs)); bk.check('Summary', 'H%d' % r, sum(c['net'] for c in cs)); bk.check('Summary', 'I%d' % r, sum(c['net'] for c in cs) / tg); bk.check('Summary', 'J%d' % r, sum(c['net'] for c in cs) / capsum)
    cs = [calc(r) for r in DEP]; bk.check('Summary', 'C17', len(DEP)); bk.check('Summary', 'D17', sum(c['tg'] for c in cs)); bk.check('Summary', 'H17', sum(c['net'] for c in cs))
    for k in range(3):
        lo = addmonths(D(2026, 10, 1), k); hi = addmonths(D(2026, 10, 1), k + 1); sel = [(r, calc(r)) for r in DEP if lo <= r[0] < hi]; rr = 21 + k
        bk.check('Summary', 'C%d' % rr, len(sel)); bk.check('Summary', 'D%d' % rr, sum(c['tg'] for r, c in sel)); bk.check('Summary', 'E%d' % rr, sum(c['nr'] for r, c in sel)); bk.check('Summary', 'F%d' % rr, sum(c['net'] for r, c in sel)); bk.check('Summary', 'G%d' % rr, sum(r[10] for r, c in sel))
    for gi, gn in enumerate(GUIDES):
        sel = [r for r in DEP if r[2] == gn and D(2026, 10, 1) <= r[0] <= D(2026, 11, 30)]; rr = 8 + gi
        bk.check('Guide payouts', 'C%d' % rr, len(sel)); bk.check('Guide payouts', 'D%d' % rr, sum(r[4] + r[5] for r in sel)); bk.check('Guide payouts', 'E%d' % rr, sum(r[9] for r in sel)); bk.check('Guide payouts', 'F%d' % rr, sum(r[10] for r in sel)); bk.check('Guide payouts', 'G%d' % rr, sum(r[9] + r[10] for r in sel))
    p = bk.save(OUT); META.append(dict(id='DepartureLedger', file=p, checks=bk.checks, na_ok=[]))

# ============================ C08 Seasonal Cash Planner ============================
START = D(2027, 1, 1)
DEPM = [2, 3, 8, 14, 20, 28, 34, 33, 22, 12, 5, 4]; GPD = 9; PRICE = 38.0; VAR = 3.0; FIXD = 60.0; OVER = 2600.0
PCT = 0.30; OPEN = 1500.0; RES0 = 0.0; BUF = 3
def c08():
    bk = Book('SeasonalCash', 'Seasonal Cash Planner', '#0f766e', 19, 'Smooth a seasonal income so the quiet months are covered.')
    bk.start('A 12-month planner for tour guides and operators whose income is seasonal. Enter expected departures, guests, price and costs for each month plus your fixed monthly overheads. The planner shows tour income against costs, the surplus or deficit each month, and what happens if you set aside a share of surplus months into a reserve and draw on it in lean months. It is a planning tool, not tax or accounting advice.',
      ['Inputs tab: opening cash, your set-aside % of surplus months, your target buffer in months of overhead, and the first month.',
       'Plan tab: type expected departures, guests per departure, price, variable cost per guest, fixed cost per departure and your monthly overhead for each month (yellow rows). Grey rows calculate themselves.',
       'Read the bottom of the Plan tab: raw cash balance (no smoothing) against the smoothed balance, the lowest point of each, months below zero, and your reserve against the buffer target.',
       'Change the set-aside % and watch the lean months. Replace every sample number with your own.'],
      ['Surplus = net income from tours minus your monthly overhead. In a surplus month you set aside the chosen % into a reserve and keep the rest as spendable cash. In a deficit month you draw from the reserve (as much as it holds) before the deficit hits your cash.',
       'Overhead is whatever you must pay each month (living costs, insurance, licences, phone, marketing). Taxes are not modelled: set tax money aside separately and ask a qualified adviser.',
       'Sample numbers (departures per month, prices, costs) are made up to show a summer peak. This is not a forecast for any place.'])
    ws = bk.sheet('Inputs'); ws.column_dimensions['A'].width = 3; ws.column_dimensions['B'].width = 48; ws.column_dimensions['C'].width = 16; ws.column_dimensions['D'].width = 56
    bk.banner(ws, 'Inputs', 'Yellow = you type.', 2)
    def row(r, lab, v, fmt, note=''):
        bk.label(ws, r, 2, lab, bold=False); bk.inp(ws, r, 3, v, fmt)
        if note: ws.cell(r, 4, note).font = NOTE
    row(5, 'First month of the plan', START, DATE); row(6, 'Opening cash', OPEN, MONEY0); row(7, 'Opening reserve', RES0, MONEY0, 'Money already set aside for lean months')
    row(8, 'Set-aside % of each surplus month', PCT, '0%', 'Share of a surplus that goes into the reserve'); row(9, 'Target buffer (months of overhead)', BUF, '0.0')
    pl = bk.sheet('Plan', tab='F59E0B'); pl.column_dimensions['A'].width = 3; pl.column_dimensions['B'].width = 40
    bk.banner(pl, 'Plan', '12 months. Yellow rows are yours.', 2)
    for c in range(3, 16): pl.column_dimensions[CL(c)].width = 11
    bk.head(pl, 5, 2, ['Month'] + [''] * 12 + ['Year'])
    for k in range(12):
        c = pl.cell(5, 3 + k, '=EDATE(Inputs!$C$5,%d)' % k); c.number_format = 'mmm yy'; c.font = Font(name=FONT, bold=True, color='FFFFFF', size=10)
    rows = [('Expected departures', DEPM, '0', 'in'), ('Guests per departure', [GPD] * 12, '0.0', 'in'), ('Price per guest', [PRICE] * 12, MONEY, 'in'), ('Variable cost per guest', [VAR] * 12, MONEY, 'in'),
            ('Fixed cost per departure', [FIXD] * 12, MONEY, 'in'), ('Monthly overhead (living, insurance, licences)', [OVER] * 12, MONEY0, 'in'),
            ('Tour revenue', '={c}6*{c}7*{c}8', MONEY0, 'f'), ('Variable costs', '={c}6*{c}7*{c}9', MONEY0, 'f'), ('Fixed departure costs', '={c}6*{c}10', MONEY0, 'f'),
            ('NET FROM TOURS', '={c}12-{c}13-{c}14', MONEY0, 'f'), ('SURPLUS / (DEFICIT) after overhead', '={c}15-{c}11', MONEY0, 'f'),
            ('Set aside into reserve', '=IF({c}16>0,ROUND({c}16*Inputs!$C$8,2),0)', MONEY0, 'f'), ('Drawn from reserve', None, MONEY0, 'draw'),
            ('Spendable income (smoothed)', '={c}16-{c}17+{c}18', MONEY0, 'f'), ('Reserve balance (end of month)', None, MONEY0, 'res'),
            ('Cash balance WITH smoothing', None, MONEY0, 'cs'), ('Cash balance WITHOUT smoothing', None, MONEY0, 'cr')]
    for i, (lab, v, fmt, kind) in enumerate(rows):
        r = 6 + i; bold = lab.isupper() or lab.startswith(('SURPLUS', 'NET', 'Cash balance'))
        bk.label(pl, r, 2, lab, bold=bold, size=10)
        for k in range(12):
            col = CL(3 + k); prev = CL(2 + k)
            if kind == 'in': bk.inp(pl, r, 3 + k, v[k], fmt)
            elif kind == 'f': bk.calc(pl, r, 3 + k, v.replace('{c}', col), fmt, bold=bold)
            elif kind == 'draw': bk.calc(pl, r, 3 + k, '=IF({c}16<0,MIN(-{c}16,{p}),0)'.replace('{c}', col).replace('{p}', ('Inputs!$C$7' if k == 0 else '%s20' % prev)), fmt)
            elif kind == 'res': bk.calc(pl, r, 3 + k, '=%s+%s17-%s18' % ('Inputs!$C$7' if k == 0 else '%s20' % prev, col, col), fmt)
            elif kind == 'cs': bk.calc(pl, r, 3 + k, '=%s+%s19' % ('Inputs!$C$6' if k == 0 else '%s21' % prev, col), fmt, bold=True)
            elif kind == 'cr': bk.calc(pl, r, 3 + k, '=%s+%s16' % ('Inputs!$C$6' if k == 0 else '%s22' % prev, col), fmt, bold=True)
        if kind == 'f' and lab not in ('Set aside into reserve',) or lab in ('Set aside into reserve', 'Drawn from reserve'):
            bk.calc(pl, r, 15, '=SUM(C%d:N%d)' % (r, r), fmt, bold=bold)
    bk.cf_neg(pl, 'C16:N16'); bk.cf_neg(pl, 'C21:N22')
    bk.label(pl, 25, 2, 'READ-OUT', color=bk.accent, size=12)
    R = [('Lowest cash balance WITHOUT smoothing', '=MIN(C22:N22)', MONEY0), ('Lowest cash balance WITH smoothing', '=MIN(C21:N21)', MONEY0),
         ('Months below zero WITHOUT smoothing', '=COUNTIF(C22:N22,"<0")', '0'), ('Months below zero WITH smoothing', '=COUNTIF(C21:N21,"<0")', '0'),
         ('Months with a deficit (before smoothing)', '=COUNTIF(C16:N16,"<0")', '0'), ('Reserve at the end of the year', '=N20', MONEY0),
         ('Reserve in months of overhead (year end)', '=IF(N11=0,"",N20/N11)', '0.0'), ('Target buffer reached?', '=IF(N11=0,"n/a",IF(N20/N11>=Inputs!C9,"Yes","No: short by "&TEXT(Inputs!C9*N11-N20,"#,##0")))', None),
         ('Year-end cash + reserve (smoothed)', '=N21+N20', MONEY0), ('Year-end cash (not smoothed)', '=N22', MONEY0)]
    for i, (lab, fx, fmt) in enumerate(R): bk.label(pl, 26 + i, 2, lab, bold=False, size=10); bk.calc(pl, 26 + i, 3, fx, fmt, bold=(i < 4))
    pl.cell(37, 2, 'With smoothing, total money (cash + reserve) is the same as without; smoothing changes WHEN you can spend it, so lean months do not run out.').font = NOTE
    bk.line(pl, 'F26', 'Cash balance by month', Reference(pl, min_col=3, max_col=14, min_row=5), [Reference(pl, min_col=2, max_col=14, min_row=21, max_row=21), Reference(pl, min_col=2, max_col=14, min_row=22, max_row=22)], w=17, h=8) if False else None
    # ---- checks
    rev = [DEPM[k] * GPD * PRICE for k in range(12)]; vc = [DEPM[k] * GPD * VAR for k in range(12)]; fx = [DEPM[k] * FIXD for k in range(12)]; net = [rev[k] - vc[k] - fx[k] for k in range(12)]
    sur = [net[k] - OVER for k in range(12)]; res = RES0; cs = OPEN; cr = OPEN; resl = []; csl = []; crl = []; sa = []; dr = []; sp = []
    for k in range(12):
        s = round(sur[k] * PCT, 2) if sur[k] > 0 else 0; d_ = min(-sur[k], res) if sur[k] < 0 else 0; res = res + s - d_; sa.append(s); dr.append(d_); sp.append(sur[k] - s + d_); resl.append(res)
        cs += sp[-1]; cr += sur[k]; csl.append(cs); crl.append(cr)
    for k in (0, 3, 6, 9, 11):
        c = CL(3 + k); bk.check('Plan', '%s12' % c, rev[k]); bk.check('Plan', '%s15' % c, net[k]); bk.check('Plan', '%s16' % c, sur[k]); bk.check('Plan', '%s17' % c, sa[k]); bk.check('Plan', '%s18' % c, dr[k]); bk.check('Plan', '%s19' % c, sp[k]); bk.check('Plan', '%s20' % c, resl[k]); bk.check('Plan', '%s21' % c, csl[k]); bk.check('Plan', '%s22' % c, crl[k])
    bk.check('Plan', 'O15', sum(net)); bk.check('Plan', 'O17', sum(sa)); bk.check('Plan', 'O18', sum(dr))
    bk.check('Plan', 'C26', min(crl)); bk.check('Plan', 'C27', min(csl)); bk.check('Plan', 'C28', sum(1 for x in crl if x < 0)); bk.check('Plan', 'C29', sum(1 for x in csl if x < 0)); bk.check('Plan', 'C30', sum(1 for x in sur if x < 0))
    bk.check('Plan', 'C31', resl[-1]); bk.check('Plan', 'C32', resl[-1] / OVER); bk.check('Plan', 'C34', csl[-1] + resl[-1]); bk.check('Plan', 'C35', crl[-1])
    ok_ = resl[-1] / OVER >= BUF; bk.check('Plan', 'C33', 'Yes' if ok_ else 'No: short by ' + format(round(BUF * OVER - resl[-1]), ','))
    p = bk.save(OUT); META.append(dict(id='SeasonalCash', file=p, checks=bk.checks, na_ok=[]))

c07(); c08()
json.dump(META, open('meta.json', 'w'))
print('built', [m['id'] for m in META])
