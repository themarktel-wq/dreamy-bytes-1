# Lane C 2026-12-03 build1: C01 TankLedger and C05 Tank Route Pricer. usage: python3 lanec1.py <outdir>
import sys, os, json, datetime
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date
META = []

# ================= C01 TankLedger =================
def c01():
    bk = Book('TankLedger', 'TankLedger', '#0b7285', 24, 'Cost per SURVIVING animal, by batch and by supplier.')
    bk.start('Log every livestock batch (fish, coral, inverts, small animals) from the wholesaler invoice, then log every death, sale and supplier credit against that batch. TankLedger shows the true cost per survivor (mortality priced in), the margin at your current shelf price, a supplier scorecard and the list of batches where you can still claim a credit.',
      ['Settings tab: set your credit-claim window (days) and the loss % at which a batch turns red. Edit the supplier and species lists.',
       'Batches tab: one row per delivery. Type batch id, date, supplier, species, quantity received, unit cost, your share of freight and the shelf price you charge.',
       'Events tab: one row per event. Pick the batch id and the type: died-quarantine, died-display, DOA, sold or credit. Use "credit" when the supplier has already credited you for units.',
       'Read the grey columns on Batches (survivors, loss %, true cost per survivor, margin) and the Dashboard (supplier scorecard and the claim list).',
       'Delete the sample rows (select the yellow cells and press Delete) before entering your own.'],
      ['Deaths = died-quarantine + died-display + DOA. A death counts as claimable when it happens within the claim window (days after the receipt date). Claim value = claimable deaths not yet credited x unit cost.',
       'Check your own wholesaler terms: many only credit DOA reported within hours or days. The default of 3 days is a placeholder, not a rule.',
       'Freight share is the part of the freight bill you assign to this batch (total freight divided by units, times units, or whatever split you use).',
       'Sample data is made up (suppliers, species, prices). It is not market data.'])
    st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 40; st.column_dimensions['C'].width = 16; st.column_dimensions['E'].width = 26; st.column_dimensions['F'].width = 26
    bk.banner(st, 'Settings', 'Yellow = your inputs.', 2)
    bk.label(st, 6, 2, 'Credit-claim window (days after receipt)', bold=False); bk.inp(st, 6, 3, 3, '0')
    bk.label(st, 7, 2, 'High-loss threshold (red above)', bold=False); bk.inp(st, 7, 3, 0.15, PCT)
    suppliers = ['Reef & Fin Wholesale', 'Blue Current Aquatics', 'Pet Ark Supply']
    species = ['Neon tetra', 'Betta', 'Guppy', 'Cherry shrimp', 'Clownfish', 'Zoanthid frag', 'Hamster', 'Cichlid (African)']
    types = ['died-quarantine', 'died-display', 'DOA', 'sold', 'credit']
    bk.label(st, 9, 2, 'SUPPLIERS', color=bk.accent, size=12)
    for i, s in enumerate(suppliers + [''] * 5): bk.inp(st, 10 + i, 2, s or None)
    SUP = 'Settings!$B$10:$B$17'
    bk.label(st, 9, 5, 'SPECIES / ITEMS', color=bk.accent, size=12)
    for i, s in enumerate(species + [''] * 8): bk.inp(st, 10 + i, 5, s or None)
    SPE = 'Settings!$E$10:$E$25'
    bk.label(st, 9, 6, 'EVENT TYPES (fixed)', color=bk.accent, size=12)
    for i, s in enumerate(types): c = bk.calc(st, 10 + i, 6, s)
    TYP = 'Settings!$F$10:$F$14'
    WIN, THR = 'Settings!$C$6', 'Settings!$C$7'
    # ---- data
    sup = ['Reef & Fin Wholesale', 'Blue Current Aquatics', 'Pet Ark Supply']
    spec = [('Neon tetra', 0.85, 60), ('Betta', 2.4, 24), ('Guppy', 0.7, 80), ('Cherry shrimp', 1.1, 50), ('Clownfish', 9.5, 12), ('Zoanthid frag', 6.0, 20), ('Hamster', 11.0, 8), ('Cichlid (African)', 3.2, 30)]
    batches = []; events = []
    plan = [  # (supplier idx, species idx, qty, freight, price, [(days, type, qty)...])
        (0, 0, 60, 14, 2.49, [(1, 'DOA', 3), (2, 'died-quarantine', 4), (9, 'died-display', 2), (3, 'credit', 3), (12, 'sold', 40)]),
        (1, 0, 60, 12, 2.49, [(1, 'DOA', 9), (2, 'died-quarantine', 12), (8, 'died-display', 3), (10, 'sold', 30)]),
        (2, 0, 50, 10, 2.49, [(2, 'died-quarantine', 1), (11, 'sold', 44)]),
        (0, 1, 24, 10, 7.99, [(1, 'DOA', 1), (4, 'died-quarantine', 2), (6, 'sold', 15)]),
        (1, 1, 24, 9, 7.99, [(1, 'DOA', 3), (2, 'died-quarantine', 3), (7, 'died-display', 1), (9, 'sold', 12)]),
        (2, 2, 80, 11, 1.99, [(2, 'died-quarantine', 5), (14, 'sold', 60)]),
        (0, 3, 50, 12, 3.49, [(1, 'DOA', 6), (3, 'died-quarantine', 5), (12, 'sold', 30)]),
        (1, 3, 50, 12, 3.49, [(1, 'DOA', 2), (13, 'sold', 41)]),
        (2, 4, 12, 18, 24.99, [(1, 'DOA', 1), (5, 'died-quarantine', 1), (9, 'sold', 8)]),
        (0, 4, 12, 18, 24.99, [(8, 'died-display', 1), (10, 'sold', 10)]),
        (1, 5, 20, 16, 14.99, [(1, 'DOA', 3), (6, 'died-display', 2), (9, 'sold', 12)]),
        (0, 5, 20, 16, 14.99, [(7, 'died-display', 1), (10, 'sold', 16)]),
        (2, 6, 8, 20, 24.99, [(3, 'died-quarantine', 1), (7, 'sold', 6)]),
        (2, 7, 30, 13, 7.99, [(2, 'died-quarantine', 2), (10, 'sold', 24)]),
        (0, 7, 30, 13, 7.99, [(1, 'DOA', 4), (4, 'died-quarantine', 3), (11, 'sold', 20)]),
        (1, 2, 80, 11, 1.99, [(1, 'DOA', 11), (3, 'died-quarantine', 8), (15, 'sold', 50)]),
        (0, 2, 80, 11, 1.99, [(2, 'died-quarantine', 3), (13, 'sold', 70)]),
        (2, 3, 50, 12, 3.49, [(3, 'died-quarantine', 3), (12, 'sold', 40)]),
        (1, 6, 8, 20, 24.99, [(1, 'DOA', 1), (8, 'sold', 5)]),
        (2, 1, 24, 9, 7.99, [(3, 'died-quarantine', 1), (8, 'sold', 20)])]
    start = D(2026, 8, 3)
    for i, (si, pi, qty, fr, price, ev) in enumerate(plan):
        bid = 'B%03d' % (i + 1); dt0 = start + datetime.timedelta(days=i * 6)
        batches.append([bid, dt0, sup[si], spec[pi][0], qty, spec[pi][1], fr, price])
        for days, ty, q in ev: events.append([bid, dt0 + datetime.timedelta(days=days), ty, q, None])
    # ---- Batches
    bs = bk.sheet('Batches'); bk.banner(bs, 'Batches', 'One row per delivery. Yellow = you type. Grey = calculated.', 1)
    E0, E1 = 6, 505
    ER = lambda c: "Events!$%s$%d:$%s$%d" % (c, E0, c, E1)
    hd = ['Batch ID', 'Date received', 'Supplier', 'Species / item', 'Qty received', 'Unit cost', 'Freight share', 'Shelf price (each)', 'Total cost', 'Deaths', 'Sold', 'Credited (units)', 'Survivors', 'Loss %', 'TRUE cost per survivor', 'Margin at shelf price', 'Claimable deaths', 'Open claim value', 'Flag', 'Claim #']
    F = {8: '=IF(A{r}="","",E{r}*F{r}+G{r})',
         9: '=IF(A{r}="","",SUMIFS(%s,%s,A{r},%s,"died-quarantine")+SUMIFS(%s,%s,A{r},%s,"died-display")+SUMIFS(%s,%s,A{r},%s,"DOA"))' % ((ER('D'), ER('A'), ER('C')) * 3),
         10: '=IF(A{r}="","",SUMIFS(%s,%s,A{r},%s,"sold"))' % (ER('D'), ER('A'), ER('C')),
         11: '=IF(A{r}="","",SUMIFS(%s,%s,A{r},%s,"credit"))' % (ER('D'), ER('A'), ER('C')),
         12: '=IF(A{r}="","",E{r}-J{r})',
         13: '=IF(A{r}="","",IF(E{r}=0,0,J{r}/E{r}))',
         14: '=IF(A{r}="","",IF(M{r}<=0,"all lost",I{r}/M{r}))',
         15: '=IF(A{r}="","",IF(OR(H{r}=0,NOT(ISNUMBER(O{r}))),"",(H{r}-O{r})/H{r}))',
         16: '=IF(A{r}="","",SUMIFS(%s,%s,A{r},%s,"Yes"))' % (ER('D'), ER('A'), ER('G')),
         17: '=IF(A{r}="","",MAX(0,Q{r}-L{r})*F{r})',
         18: '=IF(A{r}="","",IF(N{r}>%s,"HIGH LOSS",""))' % THR,
         19: '=IF(A{r}="","",IF(R{r}>0,COUNTIF($R$6:R{r},">0"),""))'}
    fm = {i: MONEY for i in (5, 6, 7, 8, 14, 17)}; fm.update({1: DATE, 4: INT, 9: INT, 10: INT, 11: INT, 12: INT, 12: INT, 13: PCT, 15: PCT, 16: INT})
    fm[1] = 'yyyy-mm-dd'
    bk.table(bs, 5, 1, hd, batches, [10, 13, 24, 18, 10, 10, 11, 12, 12, 9, 9, 11, 10, 9, 14, 12, 11, 12, 12, 8], fm, F, extra=200 - len(batches), validations={2: SUP, 3: SPE})
    bs.row_dimensions[5].height = 44
    bk.cf_formula(bs, 'A6:T205', '$S6="HIGH LOSS"')
    # ---- Events
    ev = bk.sheet('Events'); bk.banner(ev, 'Events', 'Deaths, sales and supplier credits. Pick the batch id from the list.', 1)
    BR = lambda c: "Batches!$%s$6:$%s$205" % (c, c)
    EF = {5: '=IF(A{r}="","",IFERROR(B{r}-INDEX(%s,MATCH(A{r},%s,0)),"?"))' % (BR('B'), BR('A')),
          6: '=IF(A{r}="","",IF(AND(OR(C{r}="died-quarantine",C{r}="died-display",C{r}="DOA"),ISNUMBER(F{r}),F{r}<=%s),"Yes","No"))' % WIN}
    # column F = days since receipt, G = claim window flag -> shift: headers A..G
    hd2 = ['Batch ID', 'Date', 'Type', 'Qty', 'Note', 'Days since receipt', 'In claim window?']
    EF = {5: '=IF(A{r}="","",IFERROR(B{r}-INDEX(%s,MATCH(A{r},%s,0)),"?"))' % (BR('B'), BR('A')),
          6: '=IF(A{r}="","",IF(AND(OR(C{r}="died-quarantine",C{r}="died-display",C{r}="DOA"),ISNUMBER(F{r}),F{r}<=%s),"Yes","No"))' % WIN}
    bk.table(ev, 5, 1, hd2, events, [10, 13, 18, 8, 28, 12, 13], {1: 'yyyy-mm-dd', 3: INT, 5: '0'}, EF, extra=500 - len(events), validations={0: BR('A'), 2: TYP})
    ev.row_dimensions[5].height = 36
    # ---- Dashboard
    db = bk.sheet('Dashboard', tab='F59E0B'); bk.banner(db, 'Dashboard', 'Totals, supplier scorecard and credit-claim list.', 2)
    db.column_dimensions['A'].width = 3
    for c in 'BCDEFGHIJ': db.column_dimensions[c].width = 17
    BC = lambda c: "Batches!$%s$6:$%s$205" % (c, c)
    kp = [('Batches logged', 'COUNTA(%s)' % BC('A'), INT), ('Units received', 'SUM(%s)' % BC('E'), INT), ('Deaths (all causes)', 'SUM(%s)' % BC('J'), INT),
          ('Overall loss %', 'IFERROR(SUM(%s)/SUM(%s),0)' % (BC('J'), BC('E')), PCT), ('Total livestock cost', 'SUM(%s)' % BC('I'), MONEY0),
          ('TRUE cost per survivor (all batches)', 'IFERROR(SUM(%s)/SUM(%s),0)' % (BC('I'), BC('M')), MONEY), ('Open credit claims ($)', 'SUM(%s)' % BC('R'), MONEY0),
          ('Cost lost to deaths ($)', 'SUMPRODUCT(%s,%s)' % ('(' + BC('F') + ')', '(' + BC('J') + ')') if False else 'SUMPRODUCT(N(+%s),N(+%s))' % (BC('F'), BC('J')), MONEY0)]
    # simpler, robust: deaths cost = SUMPRODUCT of unit cost and deaths (blank rows give "" so use SUMIF on a helper) -> use separate helper below
    kp[-1] = ('Batches flagged HIGH LOSS', 'COUNTIF(%s,"HIGH LOSS")' % BC('S'), INT)
    for i, (lab, fx, fmt) in enumerate(kp): bk.kpi(db, 5 + 3 * (i // 4), 2 + 2 * (i % 4), lab, '=' + fx, fmt, span=2)
    r0 = 12
    bk.label(db, r0 - 1, 2, 'Supplier scorecard', size=13, color=bk.accent)
    bk.head(db, r0, 2, ['Supplier', 'Batches', 'Units received', 'Deaths', 'Loss %', 'TRUE cost / survivor', 'Open claim $', 'Rating'])
    for k in range(8):
        r = r0 + 1 + k; s = 'Settings!$B$%d' % (10 + k)
        vals = ['=IF(%s="","",%s)' % (s, s),
                '=IF($B%d="","",COUNTIF(%s,$B%d))' % (r, BC('C'), r),
                '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, BC('E'), BC('C'), r),
                '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, BC('J'), BC('C'), r),
                '=IF($B%d="","",IF(D%d=0,0,E%d/D%d))' % (r, r, r, r),
                '=IF($B%d="","",IFERROR(SUMIFS(%s,%s,$B%d)/SUMIFS(%s,%s,$B%d),0))' % (r, BC('I'), BC('C'), r, BC('M'), BC('C'), r),
                '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, BC('R'), BC('C'), r),
                '=IF($B%d="","",IF(D%d=0,"",IF(F%d>%s,"Review supplier",IF(F%d>%s/2,"Watch","OK"))))' % (r, r, r, THR, r, THR)]
        # careful: columns shift by 1 because supplier is col B, batches C, units D, deaths E, loss F, cost G, claim H, rating I
        vals = ['=IF(%s="","",%s)' % (s, s),
                '=IF($B%d="","",COUNTIF(%s,$B%d))' % (r, BC('C'), r),
                '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, BC('E'), BC('C'), r),
                '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, BC('J'), BC('C'), r),
                '=IF($B%d="","",IF(D%d=0,0,E%d/D%d))' % (r, r, r, r),
                '=IF($B%d="","",IFERROR(SUMIFS(%s,%s,$B%d)/SUMIFS(%s,%s,$B%d),0))' % (r, BC('I'), BC('C'), r, BC('M'), BC('C'), r),
                '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, BC('R'), BC('C'), r),
                '=IF($B%d="","",IF(D%d=0,"",IF(F%d>%s,"Review supplier",IF(F%d>%s/2,"Watch","OK"))))' % (r, r, r, THR, r, THR)]
        for j, v in enumerate(vals):
            c = bk.calc(db, r, 2 + j, v, [None, INT, INT, INT, PCT, MONEY, MONEY, None][j])
    bk.cf_formula(db, 'B13:I20', '$I13="Review supplier"')
    r1 = r0 + 11
    bk.label(db, r1 - 1, 2, 'Credit-claim list (deaths inside your claim window not yet credited)', size=13, color=bk.accent)
    bk.head(db, r1, 2, ['Batch ID', 'Supplier', 'Species', 'Received', 'Claimable deaths', 'Already credited', 'Open claim $'])
    for k in range(15):
        r = r1 + 1 + k; m = 'MATCH(%d,%s,0)' % (k + 1, BC('T'))
        def ix(c): return '=IFERROR(INDEX(%s,%s),"")' % (BC(c), m)
        for j, (c, fmt) in enumerate([('A', None), ('C', None), ('D', None), ('B', 'yyyy-mm-dd'), ('Q', INT), ('L', INT), ('R', MONEY)]):
            bk.calc(db, r, 2 + j, ix(c), fmt)
    # ---- checks (batch B001 and B002, hand-computed in python)
    def trueb(i):
        b = batches[i]; qty, unit, fr = b[4], b[5], b[6]; dead = sum(q for (bid, d, t, q, n) in events if bid == b[0] and t in ('died-quarantine', 'died-display', 'DOA'))
        return qty * unit + fr, dead, qty - dead
    for i in (0, 1, 5):
        tc, dead, surv = trueb(i); rr = 6 + i
        bk.check('Batches', 'I%d' % rr, tc); bk.check('Batches', 'J%d' % rr, dead); bk.check('Batches', 'M%d' % rr, surv); bk.check('Batches', 'O%d' % rr, tc / surv)
    # claim for B001: deaths within 3 days: DOA day1 (3) + dq day2 (4) = 7 claimable, credited 3 -> open 4 x 0.85
    bk.check('Batches', 'Q6', 7); bk.check('Batches', 'R6', 4 * 0.85)
    # B002: DOA 9 + dq 12 within 3 days = 21, credit 0 -> 21*0.85 ; loss % = 24/60
    bk.check('Batches', 'Q7', 21); bk.check('Batches', 'R7', 21 * 0.85); bk.check('Batches', 'N7', 24 / 60)
    tot_deaths = sum(q for (bid, d, t, q, n) in events if t in ('died-quarantine', 'died-display', 'DOA'))
    bk.check('Dashboard', 'F6', tot_deaths); bk.check('Dashboard', 'B6', len(batches))
    bk.check('Dashboard', 'B21', 0, note='placeholder'); bk.checks.pop()
    p = bk.save(OUT); META.append(dict(id='TankLedger', file=p, checks=bk.checks, na_ok=[]))
c01()

# ================= C05 Tank Route Pricer =================
def c05():
    bk = Book('TankRoutePricer', 'Tank Route Pricer', '#1971c2', 22, 'Quote aquarium service visits and see revenue per route hour.')
    bk.start('Price recurring aquarium maintenance visits from tank size, service time, drive time, mileage and consumables, then check every client on your route against the revenue-per-route-hour floor you set. For a shop or a solo tech who is adding tank maintenance routes.',
      ['Rates tab: edit the size bands (base service minutes and consumables), your labour rate, mileage rate, target margin and the revenue-per-hour floor. The starting numbers are examples only, adjust to your market.',
       'Quote tab: pick the tank size band, visits per month, miles and drive minutes one way and up to three extras. Read the per-visit and monthly price.',
       'Route tab: one row per client (yellow). Enter the price you actually charge. The sheet shows revenue per route hour and flags clients below your floor.',
       'Route Summary tab: monthly recurring revenue, route hours, blended revenue per hour and the revenue at risk below the floor.'],
      ['Route hour = service time plus the round-trip drive. Revenue per route hour = (price - consumables - mileage cost) / route hours, so it is net of those two costs.',
       'The $/hour floor and the rates are placeholders. Public examples of aquarium service visits range widely (roughly $50 to $150 per visit in US sources, higher for reef tanks), but your costs, tank types and market decide. Adjust everything on the Rates tab.',
       'Sample clients and prices are made up.'])
    rt = bk.sheet('Rates'); rt.column_dimensions['A'].width = 3
    bk.banner(rt, 'Rates', 'Examples only: adjust to your market. Yellow = your numbers.', 2)
    for c, w in zip('BCDE', (34, 16, 16, 18)): rt.column_dimensions[c].width = w
    bk.label(rt, 5, 2, 'Labour rate ($ per hour you want to earn on the clock)', bold=False); bk.inp(rt, 5, 3, 40, MONEY)
    bk.label(rt, 6, 2, 'Mileage cost ($ per mile)', bold=False); bk.inp(rt, 6, 3, 0.67, MONEY)
    bk.label(rt, 7, 2, 'Target margin on the visit price', bold=False); bk.inp(rt, 7, 3, 0.30, PCT)
    bk.label(rt, 8, 2, 'Revenue per route hour FLOOR ($, adjust to your market)', bold=False); bk.inp(rt, 8, 3, 60, MONEY)
    LAB, MIL, MAR, FLR = 'Rates!$C$5', 'Rates!$C$6', 'Rates!$C$7', 'Rates!$C$8'
    bk.label(rt, 10, 2, 'TANK SIZE BANDS', size=12, color=bk.accent)
    bands = [['Nano (under 20 gal)', 25, 2.5], ['Small (20-40 gal)', 35, 4.0], ['Medium (40-75 gal)', 45, 6.0], ['Large (75-125 gal)', 60, 9.0], ['XL / reef (125+ gal)', 90, 18.0], ['Pond / large display', 120, 25.0]]
    bk.head(rt, 11, 2, ['Size band', 'Base service minutes', 'Consumables per visit ($)'])
    for i, (n, m, cs) in enumerate(bands):
        bk.inp(rt, 12 + i, 2, n); bk.inp(rt, 12 + i, 3, m, '0'); bk.inp(rt, 12 + i, 4, cs, MONEY)
    BND = 'Rates!$B$12:$B$17'; BMIN = 'Rates!$C$12:$C$17'; BCON = 'Rates!$D$12:$D$17'
    bk.label(rt, 20, 2, 'EXTRAS', size=12, color=bk.accent)
    bk.head(rt, 21, 2, ['Extra service', 'Extra minutes', 'Extra charge ($)'])
    ext = [['None', 0, 0], ['Heavy algae clean-up', 20, 15], ['Water change 25%', 20, 10], ['Filter media service', 15, 12], ['Reef water testing', 15, 12], ['Livestock health check', 10, 0], ['Glass and stand polish', 10, 0]]
    for i, (n, m, ch) in enumerate(ext):
        bk.inp(rt, 22 + i, 2, n); bk.inp(rt, 22 + i, 3, m, '0'); bk.inp(rt, 22 + i, 4, ch, MONEY)
    XN, XM, XC = 'Rates!$B$22:$B$28', 'Rates!$C$22:$C$28', 'Rates!$D$22:$D$28'
    # ---- Quote
    q = bk.sheet('Quote', tab='F59E0B'); q.column_dimensions['A'].width = 3; q.column_dimensions['B'].width = 40; q.column_dimensions['C'].width = 24; q.column_dimensions['D'].width = 3; q.column_dimensions['E'].width = 40; q.column_dimensions['F'].width = 18
    bk.banner(q, 'Quote a visit', 'Yellow = what the client needs. Grey = the price.', 2)
    items = [('Tank size band', bands[2][0]), ('Visits per month', 4), ('Miles one way', 12), ('Drive minutes one way', 25), ('Extra 1', 'Water change 25%'), ('Extra 2', 'None'), ('Extra 3', 'None')]
    for i, (lab, v) in enumerate(items):
        bk.label(q, 5 + i, 2, lab, bold=False); bk.inp(q, 5 + i, 3, v)
    dv = DataValidation(type='list', formula1='=' + BND, allow_blank=False); q.add_data_validation(dv); dv.add('C5')
    dv2 = DataValidation(type='list', formula1='=' + XN, allow_blank=True); q.add_data_validation(dv2); dv2.add('C9:C11')
    lines = [('Service minutes (base + extras)', '=INDEX(%s,MATCH(C5,%s,0))+SUMPRODUCT(SUMIF(%s,C9:C11,%s))' % (BMIN, BND, XN, XM), '0'),
             ('Round-trip drive minutes', '=2*C8', '0'),
             ('Route hours per visit', '=(F5+F6)/60', '0.00'),
             ('Labour cost per visit', '=F7*%s' % LAB, MONEY),
             ('Mileage cost per visit (round trip)', '=2*C7*%s' % MIL, MONEY),
             ('Consumables per visit', '=INDEX(%s,MATCH(C5,%s,0))' % (BCON, BND), MONEY),
             ('Extras charges per visit', '=SUMPRODUCT(SUMIF(%s,C9:C11,%s))' % (XN, XC), MONEY),
             ('Cost per visit (labour + mileage + consumables)', '=F8+F9+F10', MONEY),
             ('PRICE PER VISIT (cost / (1 - margin), plus extra charges)', '=ROUND(F12/(1-%s)+F11,2)' % MAR, MONEY),
             ('PRICE PER MONTH', '=F13*C6', MONEY),
             ('Revenue per route hour (net of mileage and consumables)', '=IFERROR((F13-F9-F10)/F7,0)', MONEY),
             ('Against your floor', '=IF(F15>=%s,"At or above floor","BELOW FLOOR: raise price or add visits")' % FLR, None)]
    q.column_dimensions['E'].width = 54
    bk.label(q, 4, 5, 'The price', size=12, color=bk.accent)
    for i, (lab, fx, fmt) in enumerate(lines):
        r = 5 + i; q.cell(r, 5, lab).font = Font(name=FONT, size=10, bold=lab.isupper() or lab.startswith('PRICE')); bk.calc(q, r, 6, fx, fmt, bold=lab.startswith('PRICE'))
    bk.cf_formula(q, 'F16', 'LEFT($F$16,5)="BELOW"')
    # ---- Route
    ro = bk.sheet('Route'); bk.banner(ro, 'Route', 'One row per client. Enter the price you actually charge.', 1)
    cl = [['Harbor Dental Office', 'Large (75-125 gal)', 4, 8, 15, 110, 0], ['Ms. Patel (home)', 'Medium (40-75 gal)', 4, 14, 22, 85, 20], ['Oak St Cafe', 'Small (20-40 gal)', 4, 6, 10, 70, 0],
          ['R. Nguyen (reef)', 'XL / reef (125+ gal)', 4, 18, 30, 190, 30], ['Lakeside Vet', 'Medium (40-75 gal)', 2, 10, 18, 80, 0], ['T. Brooks (cichlids)', 'Large (75-125 gal)', 2, 32, 45, 75, 15],
          ['Sunny Kids Daycare', 'Small (20-40 gal)', 4, 12, 20, 65, 0], ['K. Adams (nano)', 'Nano (under 20 gal)', 2, 5, 9, 45, 0]]
    hd = ['Client', 'Size band', 'Visits / month', 'Miles one way', 'Drive min one way', 'Price you charge / visit', 'Extra service min', 'Service min', 'Route hours / visit', 'Consumables', 'Mileage cost', 'Revenue per route hour', 'Monthly revenue', 'Monthly route hours', 'Status', 'Price to reach floor', 'Net monthly revenue']
    F = {7: '=IF(A{r}="","",IFERROR(INDEX(%s,MATCH(B{r},%s,0))+G{r},"?"))' % (BMIN, BND),
         8: '=IF(A{r}="","",IFERROR((H{r}+2*E{r})/60,"?"))',
         9: '=IF(A{r}="","",IFERROR(INDEX(%s,MATCH(B{r},%s,0)),0))' % (BCON, BND),
         10: '=IF(A{r}="","",2*D{r}*%s)' % MIL,
         11: '=IF(A{r}="","",IFERROR((F{r}-J{r}-K{r})/I{r},"?"))',
         12: '=IF(A{r}="","",F{r}*C{r})',
         13: '=IF(A{r}="","",IFERROR(I{r}*C{r},0))',
         14: '=IF(A{r}="","",IFERROR(IF(L{r}<%s,"BELOW FLOOR","OK"),""))' % FLR,
         15: '=IF(A{r}="","",IFERROR(IF(L{r}<%s,ROUND(%s*I{r}+J{r}+K{r},2),F{r}),""))' % (FLR, FLR),
         16: '=IF(A{r}="","",IFERROR((F{r}-J{r}-K{r})*C{r},0))'}
    fm = {2: '0', 3: '0', 4: '0', 5: MONEY, 6: '0', 7: '0', 8: '0.00', 9: MONEY, 10: MONEY, 11: MONEY, 12: MONEY, 13: '0.0', 15: MONEY, 16: MONEY}
    bk.table(ro, 5, 1, hd, cl, [26, 22, 10, 10, 11, 14, 11, 10, 11, 12, 11, 14, 13, 12, 14, 14, 14], fm, F, extra=60 - len(cl), validations={1: BND})
    ro.row_dimensions[5].height = 44
    bk.cf_formula(ro, 'A6:Q65', '$O6="BELOW FLOOR"')
    # ---- Route Summary
    sm = bk.sheet('Route Summary', tab='F59E0B'); sm.column_dimensions['A'].width = 3
    for c in 'BCDEFGH': sm.column_dimensions[c].width = 18
    bk.banner(sm, 'Route Summary', 'Monthly recurring revenue and route hours.', 2)
    RR = lambda c: "Route!$%s$6:$%s$65" % (c, c)
    kp = [('Clients on route', 'COUNTA(%s)' % RR('A'), INT), ('Monthly recurring revenue', 'SUM(%s)' % RR('M'), MONEY0), ('Route hours per month', 'SUM(%s)' % RR('N'), '0.0'),
          ('Blended revenue per route hour', 'IFERROR(SUM(%s)/SUM(%s),0)' % (RR('Q'), RR('N')), MONEY),
          ('Clients below floor', 'COUNTIF(%s,"BELOW FLOOR")' % RR('O'), INT), ('Monthly revenue below floor', 'SUMIF(%s,"BELOW FLOOR",%s)' % (RR('O'), RR('M')), MONEY0)]
    for i, (lab, fx, fmt) in enumerate(kp): bk.kpi(sm, 5 + 3 * (i // 3), 2 + 2 * (i % 3), lab, '=' + fx, fmt, span=2)
    for c in 'BCDEFG': sm.column_dimensions[c].width = 16
    # ---- checks
    rate = {b[0]: (b[1], b[2]) for b in bands}; labr, mil, mar, flr = 40, 0.67, 0.30, 60
    smin = rate['Medium (40-75 gal)'][0] + 20; hrs = (smin + 50) / 60; cons = rate['Medium (40-75 gal)'][1]
    cost = hrs * labr + 2 * 12 * mil + cons; price = round(cost / (1 - mar) + 10, 2)
    bk.check('Quote', 'F5', smin); bk.check('Quote', 'F7', hrs); bk.check('Quote', 'F12', cost); bk.check('Quote', 'F13', price); bk.check('Quote', 'F14', price * 4)
    bk.check('Quote', 'F15', (price - 2 * 12 * mil - cons) / hrs)
    c0 = cl[0]; smin0 = rate[c0[1]][0] + c0[6]; h0 = (smin0 + 2 * c0[4]) / 60; rev0 = (c0[5] - rate[c0[1]][1] - 2 * c0[3] * mil) / h0
    bk.check('Route', 'H6', smin0); bk.check('Route', 'I6', h0); bk.check('Route', 'L6', rev0); bk.check('Route', 'M6', c0[5] * 4)
    mrr = sum(c[5] * c[2] for c in cl); bk.check('Route Summary', 'D6', mrr)
    bk.check('Route Summary', 'B6', len(cl))
    below = 0
    for c in cl:
        sm_ = rate[c[1]][0] + c[6]; h = (sm_ + 2 * c[4]) / 60; r_ = (c[5] - rate[c[1]][1] - 2 * c[3] * mil) / h; below += r_ < flr
    bk.check('Route Summary', 'D9', below)
    p = bk.save(OUT); META.append(dict(id='TankRoutePricer', file=p, checks=bk.checks, na_ok=[]))
c05()
json.dump(META, open('meta.json', 'w'))
print('built', [m['id'] for m in META])
