# Lane C 2026-12-06 build3: C11 BedMetrics and C12 LinenPar Planner (hostel and guesthouse owners).
# usage (from tools/sheets/d20261206c3): python3 lanec3.py out ; python3 ../verify.py
import sys, os, json, datetime, math
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date
META = []
NOTE = Font(name=FONT, size=9, italic=True, color='6B7280')
EPOCH = D(1899, 12, 30)

# ============================ C11 BedMetrics ============================
BEDS, ROOMS = 24, 6
CH = [('Booking marketplace', 0.15, 0.02), ('Hostel marketplace', 0.12, 0.02), ('Direct website', 0.0, 0.03), ('Walk-in', 0.0, 0.0)]
START = D(2026, 9, 1); NDAYS = 60
def daily_rows():
    rows = []
    for d in range(NDAYS):
        dt = START + datetime.timedelta(days=d); wk = dt.weekday() in (4, 5)
        beds = [min(7, 3 + ((d * 3) % 4) + (2 if wk else 0)), 2 + ((d * 5) % 3) + (1 if wk else 0), 1 + ((d * 2) % 3) + (1 if wk else 0), 1 + (1 if d % 3 == 0 else 0) + (1 if wk else 0)]
        prv = [1 + (1 if wk else 0), d % 2, (1 if d % 3 == 0 else 0) + (1 if wk and d % 2 == 0 else 0), 1 if d % 5 == 0 else 0]
        bp = [27, 25.5, 23, 24]; pp = [68, 64, 58, 60]
        for c in range(4):
            rows.append((dt, CH[c][0], beds[c], round(beds[c] * (bp[c] + (3 if wk else 0)), 2), prv[c], round(prv[c] * pp[c], 2)))
    return rows
DAILY = daily_rows()

def c11():
    bk = Book('BedMetrics', 'BedMetrics', '#0f766e', 24, 'Which rooms earn, and what each booking channel really costs.')
    bk.start('A metrics workbook for hostels and guesthouses with dorm beds and private rooms. Log what you sold each day by channel; the workbook works out occupancy, ADR (average daily rate) and RevPAR (revenue per available bed or room) separately for dorm beds and private rooms, plus the real cost of each booking channel after commission and payment processing, and what you net.',
      ['Inventory tab: type how many dorm beds and private rooms you can sell.',
       'Channels tab: list your booking channels with their commission % and payment-processing %. The effective cost is worked out for you. Use the rates from your own contracts.',
       'Daily tab: one row per day per channel: date, channel, dorm beds sold, dorm revenue, private rooms sold, private revenue. Delete the 240 sample rows (60 days, 4 channels) and enter your own. Up to 600 rows.',
       'Metrics tab: set the period start and end dates. Read occupancy, ADR and RevPAR for dorm and private, and the channel table with revenue share, cost and net.',
       'Check the "Over capacity" warnings on Metrics: occupancy above 100% usually means a typo in a row.'],
      ['ADR = revenue / beds (or rooms) sold. Occupancy = sold / available. RevPAR = revenue / available = ADR x occupancy. Dorm beds and private rooms are kept separate because a bed and a room are different units.',
       'Channel cost = revenue x (commission % + processing %). Commission is charged on the booking value; processing is shown as a separate rate so you can see it. Real contracts differ (some commissions are charged on room revenue only, taxes may be excluded): use your own rates.',
       'All sample numbers, rates and channel names are made up for illustration. This is a record-keeping tool, not tax or accounting advice.'])
    ws = bk.sheet('Inventory'); ws.column_dimensions['A'].width = 3; ws.column_dimensions['B'].width = 40; ws.column_dimensions['C'].width = 14
    bk.banner(ws, 'Inventory', 'What you can sell each night.', 2)
    bk.label(ws, 5, 2, 'Dorm beds', bold=False); bk.inp(ws, 5, 3, BEDS, '0'); bk.label(ws, 6, 2, 'Private rooms', bold=False); bk.inp(ws, 6, 3, ROOMS, '0')
    ws.cell(8, 2, 'Beds and rooms are not added together anywhere: they are different units.').font = NOTE
    ch = bk.sheet('Channels'); ch.column_dimensions['A'].width = 3
    bk.banner(ch, 'Channels', 'Commission and payment processing per booking channel (up to 10).', 2)
    bk.table(ch, 5, 2, ['Channel', 'Commission %', 'Processing %', 'Effective cost %'], [[n, c, p] for n, c, p in CH], widths=[30, 14, 14, 16], fmts={1: '0.0%', 2: '0.0%', 3: '0.0%'}, formulas={3: '=IF(B{r}="","",C{r}+D{r})'}, extra=6, freeze=False)
    CH0, CH1 = 6, 15
    dl = bk.sheet('Daily'); dl.column_dimensions['A'].width = 3
    bk.banner(dl, 'Daily sales', 'One row per day per channel. Cost and net fill themselves.', 2)
    DL0, DL1 = 6, 605
    bk.table(dl, 5, 2, ['Date', 'Channel', 'Dorm beds sold', 'Dorm revenue', 'Private rooms sold', 'Private revenue', 'Total revenue', 'Channel cost', 'Net revenue'], [list(r) for r in DAILY],
             widths=[13, 24, 12, 13, 13, 13, 13, 13, 13], fmts={0: DATE, 2: '0', 3: MONEY, 4: '0', 5: MONEY, 6: MONEY, 7: MONEY, 8: MONEY},
             formulas={6: '=IF(B{r}="","",E{r}+G{r})', 7: '=IF(B{r}="","",ROUND(H{r}*IFERROR(VLOOKUP(C{r},Channels!$B$%d:$E$%d,4,FALSE),0),2))' % (CH0, CH1), 8: '=IF(B{r}="","",H{r}-I{r})'},
             extra=DL1 - DL0 + 1 - len(DAILY), validations={1: '=Channels!$B$%d:$B$%d' % (CH0, CH1)})
    mt = bk.sheet('Metrics', tab='F59E0B'); mt.column_dimensions['A'].width = 3; mt.column_dimensions['B'].width = 36
    for c in 'CDEFGHIJK': mt.column_dimensions[c].width = 15
    bk.banner(mt, 'Metrics', 'Set the period; everything below recalculates.', 2)
    bk.label(mt, 4, 2, 'Period start'); bk.inp(mt, 4, 3, START, DATE)
    bk.label(mt, 5, 2, 'Period end'); bk.inp(mt, 5, 3, START + datetime.timedelta(days=NDAYS - 1), DATE)
    bk.label(mt, 6, 2, 'Days in period'); bk.calc(mt, 6, 3, '=MAX(0,C5-C4+1)', '0')
    dr = lambda c: 'Daily!$%s$%d:$%s$%d' % (c, DL0, c, DL1)
    per = '%s,">="&$C$4,%s,"<="&$C$5' % (dr('B'), dr('B'))
    def block(r0, title, units_cell, sold_col, rev_col, unit):
        bk.label(mt, r0, 2, title, color=bk.accent, size=12)
        L = [('%ss available (units x days)' % unit, '=%s*$C$6' % units_cell, '#,##0'), ('%ss sold' % unit, '=SUMIFS(%s,%s)' % (dr(sold_col), per), '#,##0'), ('Revenue', '=SUMIFS(%s,%s)' % (dr(rev_col), per), MONEY0),
             ('Occupancy', '=IF(C%d=0,"",C%d/C%d)' % (r0 + 1, r0 + 2, r0 + 1), '0.0%'), ('ADR (revenue / sold)', '=IF(C%d=0,"",C%d/C%d)' % (r0 + 2, r0 + 3, r0 + 2), MONEY),
             ('RevPAR (revenue / available)', '=IF(C%d=0,"",C%d/C%d)' % (r0 + 1, r0 + 3, r0 + 1), MONEY),
             ('Over-capacity warning', '=IF(AND(ISNUMBER(C%d),C%d>1),"CHECK: sold exceeds available","ok")' % (r0 + 4, r0 + 4), None)]
        for i, (lab, fx, fmt) in enumerate(L):
            bk.label(mt, r0 + 1 + i, 2, lab, bold=False); bk.calc(mt, r0 + 1 + i, 3, fx, fmt, bold=lab.startswith(('ADR', 'RevPAR', 'Occ')))
    block(8, 'DORM BEDS', 'Inventory!$C$5', 'D', 'E', 'Bed-night'); block(17, 'PRIVATE ROOMS', 'Inventory!$C$6', 'F', 'G', 'Room-night')
    bk.label(mt, 26, 2, 'TOTAL (all channels)', color=bk.accent, size=12)
    T = [('Total revenue', '=SUMIFS(%s,%s)' % (dr('H'), per), MONEY0), ('Channel cost (commission + processing)', '=SUMIFS(%s,%s)' % (dr('I'), per), MONEY0), ('Net revenue after channel cost', '=C27-C28', MONEY0),
         ('Effective channel cost % of revenue', '=IF(C27=0,"",C28/C27)', '0.0%')]
    for i, (lab, fx, fmt) in enumerate(T): bk.label(mt, 27 + i, 2, lab, bold=False); bk.calc(mt, 27 + i, 3, fx, fmt, bold=(i == 3))
    bk.label(mt, 32, 2, 'BY CHANNEL', color=bk.accent, size=12)
    bk.head(mt, 33, 2, ['Channel', 'Revenue', 'Share of revenue', 'Effective cost %', 'Channel cost', 'Net revenue', 'Dorm beds sold', 'Dorm ADR', 'Private ADR'])
    for i in range(10):
        r = 34 + i; cr = CH0 + i
        bk.calc(mt, r, 2, '=IF(Channels!B%d="","",Channels!B%d)' % (cr, cr))
        sf = lambda col: 'SUMIFS(%s,%s,$B%d,%s)' % (dr(col), dr('C'), r, per)
        bk.calc(mt, r, 3, '=IF($B%d="","",%s)' % (r, sf('H')), MONEY0)
        bk.calc(mt, r, 4, '=IF(OR($B%d="",$C$27=0),"",C%d/$C$27)' % (r, r), '0.0%')
        bk.calc(mt, r, 5, '=IF($B%d="","",Channels!E%d)' % (r, cr), '0.0%')
        bk.calc(mt, r, 6, '=IF($B%d="","",%s)' % (r, sf('I')), MONEY0)
        bk.calc(mt, r, 7, '=IF($B%d="","",C%d-F%d)' % (r, r, r), MONEY0)
        bk.calc(mt, r, 8, '=IF($B%d="","",%s)' % (r, sf('D')), '#,##0')
        bk.calc(mt, r, 9, '=IF(OR($B%d="",N(H%d)=0),"",%s/H%d)' % (r, r, sf('E'), r), MONEY)
        bk.calc(mt, r, 10, '=IF($B%d="","",IF(%s=0,"",%s/%s))' % (r, sf('F'), sf('G'), sf('F')), MONEY)
    mt.cell(45, 2, 'Reading it: the channel with the biggest revenue share is not always the one that earns most after its cost. Compare Net revenue with Share of revenue.').font = NOTE
    bk.kpi(mt, 4, 5, 'Dorm occupancy', '=C12', '0.0%'); bk.kpi(mt, 4, 7, 'Dorm ADR', '=C13', MONEY); bk.kpi(mt, 4, 9, 'Private ADR', '=C22', MONEY)
    bk.bar(mt, 'E8', 'Revenue vs net by channel', Reference(mt, min_col=2, min_row=34, max_row=37), [Reference(mt, min_col=3, min_row=33, max_row=37), Reference(mt, min_col=7, min_row=33, max_row=37)], w=16, h=7.5)
    # ---- checks
    rate = {n: c + p for n, c, p in CH}
    inp = lambda lo, hi: [r for r in DAILY if lo <= r[0] <= hi]
    rows = DAILY; days = NDAYS
    dsold = sum(r[2] for r in rows); drev = sum(r[3] for r in rows); psold = sum(r[4] for r in rows); prev = sum(r[5] for r in rows)
    bk.check('Metrics', 'C6', days)
    bk.check('Metrics', 'C9', BEDS * days); bk.check('Metrics', 'C10', dsold); bk.check('Metrics', 'C11', drev); bk.check('Metrics', 'C12', dsold / (BEDS * days)); bk.check('Metrics', 'C13', drev / dsold); bk.check('Metrics', 'C14', drev / (BEDS * days))
    bk.check('Metrics', 'C18', ROOMS * days); bk.check('Metrics', 'C19', psold); bk.check('Metrics', 'C20', prev); bk.check('Metrics', 'C21', psold / (ROOMS * days)); bk.check('Metrics', 'C22', prev / psold); bk.check('Metrics', 'C23', prev / (ROOMS * days))
    bk.check('Metrics', 'C15', 'ok'); bk.check('Metrics', 'C24', 'ok')
    tot = sum(r[3] + r[5] for r in rows); cost = sum(round((r[3] + r[5]) * rate[r[1]], 2) for r in rows)
    bk.check('Metrics', 'C27', tot); bk.check('Metrics', 'C28', cost); bk.check('Metrics', 'C29', tot - cost); bk.check('Metrics', 'C30', cost / tot)
    for i, (n, c, p) in enumerate(CH):
        rr = [r for r in rows if r[1] == n]; rv = sum(r[3] + r[5] for r in rr); cs = sum(round((r[3] + r[5]) * (c + p), 2) for r in rr)
        r = 34 + i; bk.check('Metrics', 'C%d' % r, rv); bk.check('Metrics', 'D%d' % r, rv / tot); bk.check('Metrics', 'E%d' % r, c + p); bk.check('Metrics', 'F%d' % r, cs); bk.check('Metrics', 'G%d' % r, rv - cs)
        bk.check('Metrics', 'H%d' % r, sum(x[2] for x in rr)); bk.check('Metrics', 'I%d' % r, sum(x[3] for x in rr) / sum(x[2] for x in rr)); bk.check('Metrics', 'J%d' % r, sum(x[5] for x in rr) / sum(x[4] for x in rr))
    bk.check('Metrics', 'B38', None)
    bk.check('Daily', 'H6', DAILY[0][3] + DAILY[0][5]); bk.check('Daily', 'I6', round((DAILY[0][3] + DAILY[0][5]) * rate[DAILY[0][1]], 2)); bk.check('Daily', 'B246', None); bk.check('Daily', 'B245', (DAILY[-1][0] - EPOCH).days)
    p = bk.save(OUT); META.append(dict(id='BedMetrics', file=p, checks=bk.checks, na_ok=[]))

# ============================ C12 LinenPar Planner ============================
LI = dict(beds=24, occ=0.72, stay=2.4, dim=30.4, par=3, setcost=22.0, life=18, kg=2.2, method='In-house', inh=0.85, con=1.60, every=7, turn=2, reserve=0.10)
def c12():
    bk = Book('LinenPar', 'LinenPar Planner', '#1d4ed8', 19, 'How many linen sets to own, and what laundry costs per guest night.')
    bk.start('A planner for small hostels and guesthouses that wash their own linen or send it to a laundry. Enter your beds, occupancy, average stay and your laundry costs. The workbook estimates how many sets of linen you need (par stock), what it costs per month to wash and replace linen, and the linen cost per guest night, and compares in-house against contract laundry.',
      ['Inputs tab: type your beds, average occupancy, average stay in nights, sets per bed you own, cost to buy one set, how many months a set lasts, kg of laundry per set, and your wash cost per kg in-house and by contract.',
       'Calc tab: read sets washed per month, the par stock you need against what you own, the monthly cost and the cost per guest night and per stay.',
       'Scenarios tab: see cost per guest night at different occupancy and average-stay levels, in-house against contract.',
       'Replace every sample number with your own. Sample values are made-up illustrations.'],
      ['A "set" is the linen for one guest stay (for example sheet, cover and pillowcase, plus a towel if you supply them): define it the way your hostel does and enter its weight and price.',
       'Par stock estimate = beds made up and ready + the laundry pipeline (sets washed per day x days to turn around) + a reserve %. A common rule of thumb is about 3 sets per bed (in use, in the wash, in reserve); this workbook shows what your own numbers say.',
       'In-house cost per kg should include energy, water, detergent, labor and machine wear. The default is a placeholder: measure your own.',
       'Not accounting advice. Costs exclude taxes, loss of linen and one-off equipment.'])
    ws = bk.sheet('Inputs'); ws.column_dimensions['A'].width = 3; ws.column_dimensions['B'].width = 58; ws.column_dimensions['C'].width = 16; ws.column_dimensions['D'].width = 60
    bk.banner(ws, 'Inputs', 'Yellow = you type.', 2)
    def row(r, lab, v, fmt, note=''):
        bk.label(ws, r, 2, lab, bold=False); bk.inp(ws, r, 3, v, fmt)
        if note: ws.cell(r, 4, note).font = NOTE
    row(5, 'Beds', LI['beds'], '0'); row(6, 'Average occupancy', LI['occ'], '0%'); row(7, 'Average stay (nights)', LI['stay'], '0.0'); row(8, 'Days per month', LI['dim'], '0.0', '30.4 = average month')
    row(9, 'Linen changes: change mid-stay every N nights', LI['every'], '0', 'A stay of 8 nights with N=7 gets 2 changes. Use a big number for change-on-departure only.')
    row(11, 'Sets per bed you own (par)', LI['par'], '0.0'); row(12, 'Cost to buy one set', LI['setcost'], MONEY); row(13, 'Months a set lasts before replacing', LI['life'], '0')
    row(14, 'Laundry weight per set (kg)', LI['kg'], '0.00'); row(15, 'Laundry method', LI['method'], None, 'In-house or Contract')
    dvm = DataValidation(type='list', formula1='"In-house,Contract"', allow_blank=False); ws.add_data_validation(dvm); dvm.add('C15')
    row(16, 'In-house cost per kg (energy, water, detergent, labor)', LI['inh'], MONEY); row(17, 'Contract laundry price per kg', LI['con'], MONEY)
    row(19, 'Days to turn linen around (wash, dry, fold, back on bed)', LI['turn'], '0.0'); row(20, 'Reserve stock (% of beds)', LI['reserve'], '0%')
    ca = bk.sheet('Calc', tab='F59E0B'); ca.column_dimensions['A'].width = 3; ca.column_dimensions['B'].width = 56; ca.column_dimensions['C'].width = 16; ca.column_dimensions['D'].width = 46
    bk.banner(ca, 'Calc', 'Monthly volumes, par stock and cost.', 2)
    L = [(5, 'Guest nights per month', '=Inputs!C5*Inputs!C6*Inputs!C8', '#,##0'), (6, 'Stays per month', '=IF(Inputs!C7=0,0,C5/Inputs!C7)', '#,##0.0'),
         (7, 'Linen changes per stay', '=MAX(1,ROUNDUP(Inputs!C7/Inputs!C9,0))', '0'), (8, 'Sets washed per month', '=C6*C7', '#,##0'), (9, 'Kg washed per month', '=C8*Inputs!C14', '#,##0'),
         (10, 'Wash cost per kg (selected method)', '=IF(Inputs!C15="Contract",Inputs!C17,Inputs!C16)', MONEY), (11, 'Wash cost per month', '=C9*C10', MONEY0),
         (13, 'Sets you own (beds x sets per bed, rounded up)', '=ROUNDUP(Inputs!C5*Inputs!C11,0)', '0'), (14, 'Replacement cost per month (sets x price / months)', '=IF(Inputs!C13=0,0,C13*Inputs!C12/Inputs!C13)', MONEY0),
         (16, 'TOTAL linen cost per month (wash + replacement)', '=C11+C14', MONEY0), (17, 'Linen cost per GUEST NIGHT', '=IF(C5=0,"",C16/C5)', MONEY), (18, 'Linen cost per stay', '=IF(C6=0,"",C16/C6)', MONEY),
         (20, 'Par needed: beds made up and ready', '=Inputs!C5', '0'), (21, 'Par needed: laundry pipeline (sets washed per day x turnaround days)', '=ROUNDUP(C8/Inputs!C8*Inputs!C19,0)', '0'),
         (22, 'Par needed: reserve', '=ROUNDUP(Inputs!C5*Inputs!C20,0)', '0'), (23, 'PAR NEEDED (sets)', '=C20+C21+C22', '0'), (24, 'Par needed per bed', '=C23/Inputs!C5', '0.00'),
         (25, 'Do you own enough?', '=IF(C13>=C23,"Yes: "&(C13-C23)&" spare sets","NO: short by "&(C23-C13)&" sets")', None),
         (27, 'Wash cost per guest night: in-house', '=IF(C5=0,"",C9*Inputs!C16/C5)', MONEY), (28, 'Wash cost per guest night: contract', '=IF(C5=0,"",C9*Inputs!C17/C5)', MONEY),
         (29, 'Monthly saving of the cheaper method', '=ABS(C9*Inputs!C16-C9*Inputs!C17)', MONEY0), (30, 'Cheaper method', '=IF(Inputs!C16<Inputs!C17,"In-house",IF(Inputs!C16>Inputs!C17,"Contract","Same"))', None)]
    for r, lab, fx, fmt in L:
        bold = lab.startswith(('TOTAL', 'Linen cost per GUEST', 'PAR', 'Do you'))
        bk.label(ca, r, 2, lab, bold=bold, size=11); bk.calc(ca, r, 3, fx, fmt, bold=bold)
    ca.cell(31, 2, 'In-house cost excludes buying and repairing machines. A fair comparison counts those too.').font = NOTE
    bk.kpi(ca, 5, 5, 'Linen cost / guest night', '=C17', MONEY); bk.kpi(ca, 8, 5, 'Par needed (sets)', '=C23', '0'); bk.kpi(ca, 11, 5, 'Total per month', '=C16', MONEY0)
    sc = bk.sheet('Scenarios', tab='10B981'); sc.column_dimensions['A'].width = 3; sc.column_dimensions['B'].width = 26
    bk.banner(sc, 'Scenarios', 'Linen cost per guest night: occupancy (rows) by average stay (columns), selected laundry method.', 2)
    stays = [1, 2, 3, 5, 7]; occs = [0.5, 0.6, 0.7, 0.8, 0.9]
    sc.cell(5, 2, 'Occupancy / average stay (nights)').font = Font(name=FONT, bold=True)
    for j, s in enumerate(stays): bk.inp(sc, 5, 3 + j, s, '0'); sc.column_dimensions[CL(3 + j)].width = 13
    for i, o in enumerate(occs):
        r = 6 + i; bk.inp(sc, r, 2, o, '0%')
        for j in range(5):
            cl = CL(3 + j)
            gn = 'Inputs!$C$5*$B%d*Inputs!$C$8' % r
            fx = '=IFERROR((%s/%s$5*MAX(1,ROUNDUP(%s$5/Inputs!$C$9,0))*Inputs!$C$14*Calc!$C$10+Calc!$C$14)/(%s),"")' % (gn, cl, cl, gn)
            bk.calc(sc, r, 3 + j, fx, MONEY)
    sc.cell(12, 2, 'Replacement cost is held constant (it depends on how many sets you own, not on occupancy), so cost per guest night falls as occupancy rises.').font = NOTE
    # ---- checks
    I = LI; gn = I['beds'] * I['occ'] * I['dim']; stays_m = gn / I['stay']; chg = max(1, math.ceil(I['stay'] / I['every'])); setsw = stays_m * chg; kgw = setsw * I['kg']
    rate = I['con'] if I['method'] == 'Contract' else I['inh']; wash = kgw * rate; own = math.ceil(I['beds'] * I['par']); repl = own * I['setcost'] / I['life']
    pipe = math.ceil(setsw / I['dim'] * I['turn']); res = math.ceil(I['beds'] * I['reserve']); par = I['beds'] + pipe + res; tot = wash + repl
    bk.check('Calc', 'C5', gn); bk.check('Calc', 'C6', stays_m); bk.check('Calc', 'C7', chg); bk.check('Calc', 'C8', setsw); bk.check('Calc', 'C9', kgw); bk.check('Calc', 'C10', rate); bk.check('Calc', 'C11', wash)
    bk.check('Calc', 'C13', own); bk.check('Calc', 'C14', repl); bk.check('Calc', 'C16', tot); bk.check('Calc', 'C17', tot / gn); bk.check('Calc', 'C18', tot / stays_m)
    bk.check('Calc', 'C20', I['beds']); bk.check('Calc', 'C21', pipe); bk.check('Calc', 'C22', res); bk.check('Calc', 'C23', par); bk.check('Calc', 'C24', par / I['beds'])
    bk.check('Calc', 'C25', ('Yes: %d spare sets' % (own - par)) if own >= par else 'NO: short by %d sets' % (par - own))
    bk.check('Calc', 'C27', kgw * I['inh'] / gn); bk.check('Calc', 'C28', kgw * I['con'] / gn); bk.check('Calc', 'C29', abs(kgw * I['inh'] - kgw * I['con'])); bk.check('Calc', 'C30', 'In-house')
    for i, o in enumerate(occs):
        for j, s in enumerate(stays):
            g = I['beds'] * o * I['dim']; c_ = max(1, math.ceil(s / I['every']))
            if (i, j) in ((0, 0), (2, 2), (4, 4), (0, 4), (4, 0)): bk.check('Scenarios', '%s%d' % (CL(3 + j), 6 + i), (g / s * c_ * I['kg'] * rate + repl) / g)
    p = bk.save(OUT); META.append(dict(id='LinenPar', file=p, checks=bk.checks, na_ok=[]))

c11(); c12()
json.dump(META, open('meta.json', 'w'))
print('built', [m['id'] for m in META])
