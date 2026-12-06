# Lane C 2026-12-07 build1: C02 Dumpster Rental Ledger, C03 Scrap Differential Tracker, C05 Route Day Profit Sheet. usage: python3 lanec1.py <outdir>
import sys, os, json, datetime, random
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date; META = []; rnd = random.Random(1207)
def dd(n): return datetime.timedelta(days=n)

# ===================== C02 Dumpster Rental Ledger =====================
def c02():
    bk = Book('DumpsterRentalLedger', 'Dumpster Rental Ledger', '#2b8a3e', 24, 'Overdue days, tonnage overage and profit per haul.')
    bk.start('Track every roll-off dumpster rental from delivery to the landfill weight ticket. The ledger works out how many days each rental stayed out, the overdue-day fees, the overage tons once the weight ticket is in, what to bill, and your profit per haul. It lists rentals that are picked up but still waiting for a weight ticket (money you cannot bill yet) and rentals that are out past their included days.',
      ['Settings tab: edit the size table (included days, daily overdue fee, included tons, overage price per ton) and your driver cost per hour. The numbers are examples: use your own contract terms.',
       'Rentals tab: one row per rental (yellow): id, customer, size, delivery date, pickup date (blank while the dumpster is out), base price, haul cost and driver minutes. Type "yes" in Invoiced when you have billed it.',
       'Tickets tab: when the landfill weight ticket arrives, add a row: rental id, ticket date, tons and the dump cost.',
       'Billing tab shows days on site, overdue fee, overage and the total to bill. Profit shows revenue minus dump cost, haul cost and driver time. Dashboard shows the two lists to act on.',
       'Delete the sample rows (select the yellow cells and press Delete) before entering your own.'],
      ['Overdue days = days on site minus included days. Days on site = pickup date minus delivery date, or the as-of date minus delivery date while the dumpster is still out. Overage tons = ticket tons minus included tons, never below zero.',
       'Public price pages show wide ranges (for example overage of roughly $50 to $250 per ton and overdue fees around $15 a day after a free period). The values here are placeholders, not recommendations. Billing can lag when the weight ticket is late, so chase tickets early.',
       'Profit for rentals still waiting for a ticket is provisional: overage is not billed yet. Sample data is made up. Not accounting advice.'])
    st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 34
    for c in 'CDEFG': st.column_dimensions[c].width = 16
    bk.banner(st, 'Settings', 'Yellow = your inputs. Values are examples only.', 2)
    bk.label(st, 5, 2, 'As-of date (type =TODAY() to track live)', bold=False); bk.inp(st, 5, 3, D(2026, 12, 1), 'yyyy-mm-dd')
    bk.label(st, 6, 2, 'Driver cost per hour ($)', bold=False); bk.inp(st, 6, 3, 28, MONEY)
    ASOF, DRV = 'Settings!$C$5', 'Settings!$C$6'
    sizes = [['10 yard', 7, 15, 1.0, 75], ['15 yard', 7, 15, 1.5, 75], ['20 yard', 7, 20, 2.0, 80], ['30 yard', 7, 25, 3.0, 85], ['40 yard', 7, 30, 4.0, 90]]
    bk.table(st, 9, 2, ['Dumpster size', 'Included days', 'Overdue fee per day', 'Included tons', 'Overage $ per ton'], sizes, None, {1: '0', 2: MONEY, 3: '0.0', 4: MONEY}, extra=5, freeze=False)
    SZ, SZD, SZF, SZT, SZR = ['Settings!$%s$10:$%s$24' % (c, c) for c in 'BCDEF']
    names = ['Alvarez Roofing', 'Bright Builders', 'M. Okafor', 'Lindqvist Remodel', 'Harbor Cafe', 'T. Nguyen', 'Oakridge HOA', 'P. Morgan', 'Delta Demolition', 'S. Haddad']
    rent = []; tick = []; asof = D(2026, 12, 1)
    for i in range(20):
        sz = sizes[i % 5 if i % 5 < 4 else 2]; deliv = D(2026, 9, 20) + dd(i * 3); base = {'10 yard': 340, '15 yard': 390, '20 yard': 450, '30 yard': 560, '40 yard': 650}[sz[0]]
        haul = round(rnd.uniform(35, 75), 2); mins = rnd.choice([60, 75, 90, 105]); cust = names[i % 10]
        if i >= 17: pick = None; stat = None
        elif i in (14, 15): pick = deliv + dd(sz[1] + 2); stat = 'await'
        else: pick = deliv + dd(sz[1] + rnd.choice([0, 0, 2, 5, 9])); stat = 'ticket'
        inv = 'yes' if (stat == 'ticket' and pick < D(2026, 11, 10)) else None
        rent.append(['R%03d' % (i + 1), cust, sz[0], deliv, pick, base, haul, mins, inv])
        if stat == 'ticket':
            tons = round(sz[3] * rnd.uniform(0.6, 1.5), 2); tick.append(['R%03d' % (i + 1), pick + dd(1), tons, round(tons * rnd.choice([48, 55, 62]), 2)])
    SZ_ = {s[0]: s for s in sizes}
    rs = bk.sheet('Rentals'); bk.banner(rs, 'Rentals', 'One row per rental. Yellow = you type.', 1)
    bk.table(rs, 5, 1, ['Rental ID', 'Customer', 'Size', 'Delivery date', 'Pickup date (blank while out)', 'Base price', 'Haul cost (fuel etc.)', 'Driver minutes', 'Invoiced? (yes)'], rent, [10, 22, 11, 13, 16, 11, 14, 10, 12], {3: 'yyyy-mm-dd', 4: 'yyyy-mm-dd', 5: MONEY, 6: MONEY, 7: '0'}, extra=200 - len(rent), validations={2: SZ})
    rs.row_dimensions[5].height = 44
    ts = bk.sheet('Tickets'); bk.banner(ts, 'Weight tickets', 'One row per landfill weight ticket.', 1)
    bk.table(ts, 5, 1, ['Rental ID', 'Ticket date', 'Tons', 'Dump cost ($)'], tick, [12, 13, 9, 14], {1: 'yyyy-mm-dd', 2: '0.00', 3: MONEY}, extra=300 - len(tick), validations={0: 'Rentals!$A$6:$A$205'})
    TK = lambda c: 'Tickets!$%s$6:$%s$305' % (c, c)
    bl = bk.sheet('Billing'); bk.banner(bl, 'Billing', 'Calculated from Rentals, Tickets and Settings. Nothing to type here.', 1)
    hd = ['Rental ID', 'Customer', 'Size', 'Included days', 'Overdue fee / day', 'Included tons', 'Overage $ / ton', 'Days on site', 'Overdue days', 'Overdue fee', 'Tons on ticket', 'Tickets', 'Overage tons', 'Overage charge', 'Base price', 'TOTAL TO BILL', 'Status', 'Awaiting #', 'Overdue-out #', 'Days since pickup']
    bk.head(bl, 5, 1, hd, [10, 20, 10, 9, 10, 9, 10, 9, 9, 10, 9, 8, 9, 11, 10, 13, 24, 9, 10, 10]); bl.row_dimensions[5].height = 44
    for r in range(6, 206):
        R = 'Rentals!'
        f = ['=IF(%sA%d="","",%sA%d)' % (R, r, R, r), '=IF(A%d="","",%sB%d)' % (r, R, r), '=IF(A%d="","",%sC%d)' % (r, R, r),
             '=IF(A%d="","",IFERROR(INDEX(%s,MATCH(C%d,%s,0)),"size?"))' % (r, SZD, r, SZ), '=IF(A%d="","",IFERROR(INDEX(%s,MATCH(C%d,%s,0)),0))' % (r, SZF, r, SZ), '=IF(A%d="","",IFERROR(INDEX(%s,MATCH(C%d,%s,0)),0))' % (r, SZT, r, SZ), '=IF(A%d="","",IFERROR(INDEX(%s,MATCH(C%d,%s,0)),0))' % (r, SZR, r, SZ),
             '=IF(OR(A%d="",%sD%d=""),"",IF(%sE%d="",%s-%sD%d,%sE%d-%sD%d))' % (r, R, r, R, r, ASOF, R, r, R, r, R, r),
             '=IF(A%d="","",IF(AND(ISNUMBER(H%d),ISNUMBER(D%d)),MAX(0,H%d-D%d),0))' % (r, r, r, r, r), '=IF(A%d="","",I%d*E%d)' % (r, r, r),
             '=IF(A%d="","",SUMIFS(%s,%s,A%d))' % (r, TK('C'), TK('A'), r), '=IF(A%d="","",COUNTIFS(%s,A%d))' % (r, TK('A'), r),
             '=IF(A%d="","",IF(L%d=0,0,MAX(0,K%d-F%d)))' % (r, r, r, r), '=IF(A%d="","",M%d*G%d)' % (r, r, r), '=IF(A%d="","",%sF%d)' % (r, R, r), '=IF(A%d="","",O%d+J%d+N%d)' % (r, r, r, r),
             '=IF(A%d="","",IF(%sE%d="",IF(I%d>0,"OUT: OVERDUE","OUT: on site"),IF(LOWER(%sI%d)="yes","Invoiced",IF(L%d=0,"AWAITING WEIGHT TICKET","Ready to invoice"))))' % (r, R, r, r, R, r, r),
             '=IF(Q%d="AWAITING WEIGHT TICKET",COUNTIF($Q$6:Q%d,"AWAITING WEIGHT TICKET"),"")' % (r, r), '=IF(Q%d="OUT: OVERDUE",COUNTIF($Q$6:Q%d,"OUT: OVERDUE"),"")' % (r, r),
             '=IF(OR(A%d="",%sE%d=""),"",%s-%sE%d)' % (r, R, r, ASOF, R, r)]
        fm = {3: '0', 4: MONEY, 5: '0.0', 6: MONEY, 7: '0', 8: '0', 9: MONEY, 10: '0.00', 12: '0.00', 13: MONEY, 14: MONEY, 15: MONEY, 19: '0'}
        for j, v in enumerate(f):
            c = bk.calc(bl, r, 1 + j, v, fm.get(j))
    bk.cf_formula(bl, 'A6:T205', '$Q6="AWAITING WEIGHT TICKET"', color='FEF3C7', font='92400E'); bk.cf_formula(bl, 'A6:T205', '$Q6="OUT: OVERDUE"'); bl.freeze_panes = 'C6'
    pf = bk.sheet('Profit'); bk.banner(pf, 'Profit per haul', 'Revenue minus dump cost, haul cost and driver time.', 1)
    bk.head(pf, 5, 1, ['Rental ID', 'Customer', 'Revenue (total to bill)', 'Dump cost', 'Haul cost', 'Driver cost', 'PROFIT', 'Margin', 'Note'], [10, 22, 14, 11, 11, 11, 12, 9, 34])
    for r in range(6, 206):
        f = ['=IF(Billing!A%d="","",Billing!A%d)' % (r, r), '=IF(A%d="","",Billing!B%d)' % (r, r), '=IF(A%d="","",Billing!P%d)' % (r, r), '=IF(A%d="","",SUMIFS(%s,%s,A%d))' % (r, TK('D'), TK('A'), r), '=IF(A%d="","",Rentals!G%d)' % (r, r),
             '=IF(A%d="","",Rentals!H%d/60*%s)' % (r, r, DRV), '=IF(A%d="","",C%d-D%d-E%d-F%d)' % (r, r, r, r, r), '=IF(OR(A%d="",C%d=0),"",G%d/C%d)' % (r, r, r, r),
             '=IF(A%d="","",IF(Billing!Q%d="AWAITING WEIGHT TICKET","provisional: overage not billed yet",IF(LEFT(Billing!Q%d,3)="OUT","still out: provisional","")))' % (r, r, r)]
        for j, v in enumerate(f): bk.calc(pf, r, 1 + j, v, [None, None, MONEY, MONEY, MONEY, MONEY, MONEY, PCT, None][j])
    bk.cf_neg(pf, 'G6:G205'); pf.freeze_panes = 'C6'
    db = bk.sheet('Dashboard', tab='F59E0B'); bk.banner(db, 'Dashboard', 'What to chase today.', 2); db.column_dimensions['A'].width = 3
    for c in 'BCDEFGHIJ': db.column_dimensions[c].width = 17
    BL = lambda c: 'Billing!$%s$6:$%s$205' % (c, c); PF = lambda c: 'Profit!$%s$6:$%s$205' % (c, c)
    kp = [('Rentals logged', 'COUNTA(Rentals!$A$6:$A$205)', INT), ('Total to bill (all rentals)', 'SUM(%s)' % BL('P'), MONEY0), ('Profit (all rentals, some provisional)', 'SUM(%s)' % PF('G'), MONEY0),
          ('Waiting for a weight ticket', 'COUNTIF(%s,"AWAITING WEIGHT TICKET")' % BL('Q'), INT), ('Out past included days', 'COUNTIF(%s,"OUT: OVERDUE")' % BL('Q'), INT), ('Overdue fees accrued', 'SUM(%s)' % BL('J'), MONEY0)]
    for i, (lab, fx, fmt) in enumerate(kp): bk.kpi(db, 5 + 3 * (i // 3), 2 + 2 * (i % 3), lab, '=' + fx, fmt, span=2)
    bk.label(db, 12, 2, 'Picked up, weight ticket missing', size=13, color=bk.accent)
    bk.head(db, 13, 2, ['Rental ID', 'Customer', 'Size', 'Pickup date', 'Days since pickup'])
    for k in range(15):
        r = 14 + k; m = 'MATCH(%d,%s,0)' % (k + 1, BL('R'))
        for j, (src, fmt) in enumerate([(BL('A'), None), (BL('B'), None), (BL('C'), None), ('Rentals!$E$6:$E$205', 'yyyy-mm-dd'), (BL('T'), '0')]): bk.calc(db, r, 2 + j, '=IFERROR(INDEX(%s,%s),"")' % (src, m), fmt)
    bk.label(db, 30, 2, 'Still out past the included days', size=13, color=bk.accent)
    bk.head(db, 31, 2, ['Rental ID', 'Customer', 'Size', 'Delivered', 'Overdue days', 'Overdue fee so far'])
    for k in range(15):
        r = 32 + k; m = 'MATCH(%d,%s,0)' % (k + 1, BL('S'))
        for j, (src, fmt) in enumerate([(BL('A'), None), (BL('B'), None), (BL('C'), None), ('Rentals!$D$6:$D$205', 'yyyy-mm-dd'), (BL('I'), '0'), (BL('J'), MONEY)]): bk.calc(db, r, 2 + j, '=IFERROR(INDEX(%s,%s),"")' % (src, m), fmt)
    # checks
    tk = {}
    for t in tick: tk.setdefault(t[0], []).append(t)
    tot_bill = 0; tot_prof = 0; n_await = 0; n_over = 0; over_fees = 0
    for i, r in enumerate(rent):
        s = SZ_[r[2]]; rid = r[0]; end = r[4] or asof; days = (end - r[3]).days; od = max(0, days - s[1]); ofee = od * s[2]
        tons = sum(t[2] for t in tk.get(rid, [])); ot = max(0, tons - s[3]) if rid in tk else 0; och = ot * s[4]; total = r[5] + ofee + och
        dump = sum(t[3] for t in tk.get(rid, [])); prof = total - dump - r[6] - r[7] / 60 * 28
        tot_bill += total; tot_prof += prof; over_fees += ofee
        status = ('OUT: OVERDUE' if od > 0 else 'OUT: on site') if r[4] is None else ('Invoiced' if r[8] == 'yes' else ('AWAITING WEIGHT TICKET' if rid not in tk else 'Ready to invoice'))
        n_await += status == 'AWAITING WEIGHT TICKET'; n_over += status == 'OUT: OVERDUE'
        rr = 6 + i; bk.check('Billing', 'H%d' % rr, days); bk.check('Billing', 'I%d' % rr, od); bk.check('Billing', 'M%d' % rr, ot, 0.001); bk.check('Billing', 'P%d' % rr, total, 0.001); bk.check('Billing', 'Q%d' % rr, status); bk.check('Profit', 'G%d' % rr, prof, 0.001)
    bk.check('Dashboard', 'B6', len(rent)); bk.check('Dashboard', 'D6', tot_bill, 0.001); bk.check('Dashboard', 'F6', tot_prof, 0.001); bk.check('Dashboard', 'B9', n_await); bk.check('Dashboard', 'D9', n_over); bk.check('Dashboard', 'F9', over_fees, 0.001)
    p = bk.save(OUT); META.append(dict(id='DumpsterRentalLedger', file=p, checks=bk.checks, na_ok=[])); return n_await, n_over
print('c02', c02())

# ===================== C03 Scrap Differential Tracker =====================
def c03():
    bk = Book('ScrapDifferentialTracker', 'Scrap Differential Tracker', '#868e96', 19, 'Index price vs buyer offer, and payout and profit per load.')
    bk.start('Record the reference (index) price you follow for each material, what each buyer actually offers, and the differential between them. Then log your loads with the yield from a test batch to see the net weight, the payout and the profit after fuel, labor and what you paid for the material. The summary shows which buyers pay closest to the index and which materials make money.',
      ['Buyers and Materials tabs: list your buyers and the materials you handle (the examples are placeholders).',
       'Prices tab: whenever you get an offer, type the date, material, the index price you follow (typed in by hand), the buyer and the buyer\'s offer. The differential and differential % are calculated.',
       'Loads tab: one row per load: date, material, buyer, gross weight, yield % (from a test batch: the share that is saleable), the price per lb paid and your costs. Read net weight, payout, profit and the price paid compared with that day\'s index.',
       'Summary tab: average differential by buyer and profit by material. Delete the sample rows before entering your own.'],
      ['There is NO live price feed. Type index prices from the public price source you trust (for example a published index page or a buyer\'s price board); this workbook only stores what you type. All prices here are per lb: convert ton or kg quotes first.',
       'Differential = buyer offer - index price. Differential % = differential / index price. A negative number means the buyer pays less than the index.',
       'Yield % is the share of the gross weight that is saleable (for example after removing insulation, steel or dirt): test a batch and enter your real figure.',
       'Sample buyers, prices and loads are made up. Not accounting or tax advice.'])
    mats = [['Copper #2', 0.95], ['Insulated copper wire', 0.45], ['Aluminum cans', 0.92], ['Heavy melt steel', 0.98]]
    buyers = ['North Yard (example)', 'Metro Recycling (example)', 'Riverside Metals (example)']
    bs = bk.sheet('Buyers'); bk.banner(bs, 'Buyers', 'Your buyers.', 1); bk.table(bs, 5, 1, ['Buyer'], [[b] for b in buyers], [34], None, extra=12, freeze=False)
    ms = bk.sheet('Materials'); bk.banner(ms, 'Materials', 'Materials and the usual yield (editable).', 1); bk.table(ms, 5, 1, ['Material', 'Typical yield %'], mats, [28, 16], {1: '0%'}, extra=10, freeze=False)
    BY = 'Buyers!$A$6:$A$25'; MT = 'Materials!$A$6:$A$20'
    idx = {'Copper #2': 3.80, 'Insulated copper wire': 1.60, 'Aluminum cans': 0.62, 'Heavy melt steel': 0.085}; adj = {buyers[0]: -0.07, buyers[1]: -0.04, buyers[2]: -0.11}
    prices = []
    for w in range(6):
        d0 = D(2026, 9, 7) + dd(w * 14)
        for m in idx:
            ind = round(idx[m] * (1 + 0.02 * ((w * 3 + len(m)) % 5 - 2)), 3)
            for b in buyers:
                if (w + len(b) + len(m)) % 4 == 0: continue
                prices.append([d0, m, ind, b, round(ind * (1 + adj[b] + rnd.uniform(-0.02, 0.02)), 3)])
    pr = bk.sheet('Prices'); bk.banner(pr, 'Prices', 'Index price (typed) vs each buyer\'s offer. Per lb.', 1)
    bk.table(pr, 5, 1, ['Date', 'Material', 'Index price $/lb', 'Buyer', 'Buyer offer $/lb', 'Differential $/lb', 'Differential %'], prices, [12, 24, 14, 26, 14, 14, 13], {0: 'yyyy-mm-dd', 2: '0.000', 4: '0.000', 5: '0.000', 6: '0.0%'},
             {5: '=IF(OR(C{r}="",E{r}=""),"",E{r}-C{r})', 6: '=IF(OR(C{r}="",E{r}="",C{r}=0),"",F{r}/C{r})'}, extra=400 - len(prices), validations={1: MT, 3: BY})
    PRr = lambda c: 'Prices!$%s$6:$%s$405' % (c, c)
    loads = []
    for i in range(14):
        m = list(idx)[i % 4]; b = buyers[i % 3]; d0 = D(2026, 9, 7) + dd((i // 2) * 14 + 3 * (i % 2)); gross = rnd.choice([400, 650, 900, 1500, 2400, 3100]); yl = dict(mats)[m] - rnd.choice([0, 0.02, 0.05])
        d1 = D(2026, 9, 7) + dd((i // 2) * 14 if (i // 2) < 6 else 70)
        ind = [p for p in prices if p[1] == m and p[0] == d1 and p[3] == b]
        paid = ind[0][4] if ind else round(idx[m] * (1 + adj[b]), 3)
        loads.append([d1, m, b, gross, round(yl, 2), paid, round(gross * 0.03, 2), round(rnd.choice([25, 40, 55, 80]), 2), round(gross * yl * paid * rnd.choice([0, 0, 0.35]), 2)])
    ld = bk.sheet('Loads'); bk.banner(ld, 'Loads', 'One row per load. Yellow = you type.', 1)
    hd = ['Date', 'Material', 'Buyer', 'Gross weight (lb)', 'Yield % (test batch)', 'Price paid $/lb', 'Fuel', 'Labor', 'Cost of material you bought', 'Net weight (lb)', 'Payout', 'Profit', 'Profit per gross lb', 'Index price that day', 'Paid vs index']
    LR = lambda c: 'Loads!$%s$6:$%s$205' % (c, c)
    F = {9: '=IF(A{r}="","",D{r}*E{r})', 10: '=IF(A{r}="","",J{r}*F{r})', 11: '=IF(A{r}="","",K{r}-G{r}-H{r}-I{r})', 12: '=IF(OR(A{r}="",D{r}=0),"",L{r}/D{r})',
         13: '=IF(A{r}="","",IFERROR(AVERAGEIFS(%s,%s,A{r},%s,B{r}),""))' % (PRr('C'), PRr('A'), PRr('B')), 14: '=IF(OR(A{r}="",NOT(ISNUMBER(N{r}))),"",F{r}/N{r}-1)'}
    bk.table(ld, 5, 1, hd, loads, [12, 24, 26, 12, 11, 11, 9, 9, 13, 12, 11, 11, 11, 12, 11], {0: 'yyyy-mm-dd', 3: '#,##0', 4: '0%', 5: '0.000', 6: MONEY, 7: MONEY, 8: MONEY, 9: '#,##0', 10: MONEY, 11: MONEY, 12: '0.000', 13: '0.000', 14: '0.0%'}, F, extra=200 - len(loads), validations={1: MT, 2: BY})
    ld.row_dimensions[5].height = 44; bk.cf_neg(ld, 'L6:L205')
    sm = bk.sheet('Summary', tab='F59E0B'); bk.banner(sm, 'Summary', 'Which buyers pay closest to the index, and which materials earn.', 2); sm.column_dimensions['A'].width = 3
    for c in 'BCDEFGHI': sm.column_dimensions[c].width = 17
    sm.column_dimensions['B'].width = 28
    kp = [('Loads logged', 'COUNT(%s)' % LR('D'), INT), ('Total payout', 'SUM(%s)' % LR('K'), MONEY0), ('Total profit', 'SUM(%s)' % LR('L'), MONEY0), ('Average differential % (all offers)', 'IFERROR(AVERAGE(%s),0)' % PRr('G'), '0.0%')]
    for i, (lab, fx, fmt) in enumerate(kp): bk.kpi(sm, 5, 2 + 2 * i if i else 2, lab, '=' + fx, fmt, span=2) if False else None
    for i, (lab, fx, fmt) in enumerate(kp): bk.kpi(sm, 5 + 3 * (i // 3), 2 + 2 * (i % 3), lab, '=' + fx, fmt, span=2)
    bk.label(sm, 11, 2, 'By buyer', size=13, color=bk.accent)
    bk.head(sm, 12, 2, ['Buyer', 'Offers logged', 'Avg differential $/lb', 'Avg differential %', 'Loads', 'Payout', 'Profit'])
    for k in range(10):
        r = 13 + k; s = 'Buyers!$A$%d' % (6 + k)
        vals = ['=IF(%s="","",%s)' % (s, s), '=IF($B%d="","",COUNTIF(%s,$B%d))' % (r, PRr('D'), r), '=IF($B%d="","",IFERROR(AVERAGEIFS(%s,%s,$B%d),"-"))' % (r, PRr('F'), PRr('D'), r), '=IF($B%d="","",IFERROR(AVERAGEIFS(%s,%s,$B%d),"-"))' % (r, PRr('G'), PRr('D'), r),
                '=IF($B%d="","",COUNTIF(%s,$B%d))' % (r, LR('C'), r), '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, LR('K'), LR('C'), r), '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, LR('L'), LR('C'), r)]
        for j, v in enumerate(vals): bk.calc(sm, r, 2 + j, v, [None, INT, '0.000', '0.0%', INT, MONEY, MONEY][j])
    bk.label(sm, 25, 2, 'By material', size=13, color=bk.accent)
    bk.head(sm, 26, 2, ['Material', 'Loads', 'Gross lb', 'Net lb', 'Payout', 'Profit', 'Profit per gross lb'])
    for k in range(12):
        r = 27 + k; s = 'Materials!$A$%d' % (6 + k)
        vals = ['=IF(%s="","",%s)' % (s, s), '=IF($B%d="","",COUNTIF(%s,$B%d))' % (r, LR('B'), r), '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, LR('D'), LR('B'), r), '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, LR('J'), LR('B'), r),
                '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, LR('K'), LR('B'), r), '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, LR('L'), LR('B'), r), '=IF($B%d="","",IF(D%d=0,"-",G%d/D%d))' % (r, r, r, r)]
        for j, v in enumerate(vals): bk.calc(sm, r, 2 + j, v, [None, INT, '#,##0', '#,##0', MONEY, MONEY, '0.000'][j])
    # checks
    for i, r in enumerate(prices[:10]): bk.check('Prices', 'F%d' % (6 + i), r[4] - r[2], 0.001); bk.check('Prices', 'G%d' % (6 + i), (r[4] - r[2]) / r[2], 0.001)
    tp = 0; tpr = 0
    for i, r in enumerate(loads):
        net = r[3] * r[4]; pay = net * r[5]; prof = pay - r[6] - r[7] - r[8]; tp += pay; tpr += prof; rr = 6 + i
        bk.check('Loads', 'J%d' % rr, net, 0.001); bk.check('Loads', 'K%d' % rr, pay, 0.001); bk.check('Loads', 'L%d' % rr, prof, 0.001); bk.check('Loads', 'M%d' % rr, prof / r[3], 0.001)
    bk.check('Summary', 'B6', len(loads)); bk.check('Summary', 'D6', tp, 0.001); bk.check('Summary', 'F6', tpr, 0.001)
    b0 = buyers[0]; dl = [(p[4] - p[2]) / p[2] for p in prices if p[3] == b0]; bk.check('Summary', 'E13', sum(dl) / len(dl), 0.001); bk.check('Summary', 'C13', len(dl))
    p = bk.save(OUT); META.append(dict(id='ScrapDifferentialTracker', file=p, checks=bk.checks, na_ok=[]))
c03()

# ===================== C05 Route Day Profit Sheet =====================
def c05():
    bk = Book('RouteDayProfitSheet', 'Route Day Profit Sheet', '#e67700', 22, 'Pickups, drive time and revenue per truck hour.')
    bk.start('Plan or review a truck day of three to eight pickups. For each stop enter the job value, minutes on site, drive minutes and any dump run with its fee. The sheet adds up truck hours, revenue per truck hour, cost and profit for the day, flags days below your target revenue per hour, and rolls days up into a weekly summary.',
      ['Settings tab: enter your truck cost per hour (truck, fuel, insurance, driver: whatever you count) and the revenue per truck hour you want to hit. The numbers shown are examples.',
       'Stops tab: one row per stop (yellow): date, stop number, customer, job value, minutes on site, drive minutes to get there, and if you went to dump after this stop the dump-run minutes and dump fee.',
       'Days tab: list each work date once (yellow). The grey columns add up stops, hours, revenue per hour, cost and profit.',
       'Weekly tab summarises by week (Monday start). Delete the sample rows before entering your own.'],
      ['Truck hours = on-site + drive + dump-run minutes, divided by 60. Cost = truck hours x cost per hour + dump fees. Profit = revenue - cost. Revenue per truck hour = revenue / truck hours.',
       'Add the drive time home at the end of the day as drive minutes on an extra row if you want it counted, for example a final row with job value 0.',
       'Public sources describe routes of roughly 3 to 8 pickups per truck, but your market, job sizes and costs decide what a good day is. Sample data is made up. Not accounting advice.'])
    st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 52; st.column_dimensions['C'].width = 16
    bk.banner(st, 'Settings', 'Yellow = your inputs. Examples only.', 2)
    bk.label(st, 6, 2, 'Truck cost per hour (truck, fuel, driver, insurance)', bold=False); bk.inp(st, 6, 3, 58, MONEY)
    bk.label(st, 7, 2, 'Target revenue per truck hour', bold=False); bk.inp(st, 7, 3, 140, MONEY)
    CPH, TGT = 'Settings!$C$6', 'Settings!$C$7'
    custs = ['Lakeside Apartments', 'D. Foster', 'Maple Cafe', 'R. Kim', 'Westview Storage', 'A. Rossi', 'Summit Dental', 'J. Patel', 'Eastside Church', 'L. Moreau']
    stops = []; days = []
    for di in range(5):
        dte = D(2026, 11, 23) + dd(di + (2 if di > 4 else 0)); ns = [3, 5, 8, 4, 6][di]; days.append([dte])
        for sidx in range(ns):
            val = rnd.choice([120, 180, 240, 320, 450, 600]); on = rnd.choice([25, 35, 50, 70, 90]); dr = rnd.choice([12, 18, 25, 30, 40]); dump = (sidx + 1) % 3 == 0 or sidx == ns - 1
            stops.append([dte, sidx + 1, custs[(di * 3 + sidx) % 10], val, on, dr, 35 if dump else None, round(rnd.choice([45, 62, 78, 95]), 2) if dump else None])
    ss = bk.sheet('Stops'); bk.banner(ss, 'Stops', 'One row per stop. Yellow = you type.', 1)
    bk.table(ss, 5, 1, ['Date', 'Stop no.', 'Customer', 'Job value', 'Minutes on site', 'Drive minutes to this stop', 'Dump run minutes after this stop', 'Dump fee'], stops, [12, 8, 24, 12, 12, 14, 16, 11], {0: 'yyyy-mm-dd', 3: MONEY, 4: '0', 5: '0', 6: '0', 7: MONEY}, extra=300 - len(stops))
    ss.row_dimensions[5].height = 44
    SR = lambda c: 'Stops!$%s$6:$%s$305' % (c, c)
    dy = bk.sheet('Days'); bk.banner(dy, 'Days', 'List each work date once. Everything else is calculated.', 1)
    hd = ['Date', 'Stops', 'Revenue', 'On-site hours', 'Drive hours', 'Dump-run hours', 'Truck hours', 'Dump fees', 'Revenue per truck hour', 'Cost', 'Profit', 'Profit margin', 'Against target', 'Week starting (Mon)']
    F = {1: '=IF(A{r}="","",COUNTIFS(%s,A{r}))' % SR('A'), 2: '=IF(A{r}="","",SUMIFS(%s,%s,A{r}))' % (SR('D'), SR('A')), 3: '=IF(A{r}="","",SUMIFS(%s,%s,A{r})/60)' % (SR('E'), SR('A')), 4: '=IF(A{r}="","",SUMIFS(%s,%s,A{r})/60)' % (SR('F'), SR('A')), 5: '=IF(A{r}="","",SUMIFS(%s,%s,A{r})/60)' % (SR('G'), SR('A')),
         6: '=IF(A{r}="","",D{r}+E{r}+F{r})', 7: '=IF(A{r}="","",SUMIFS(%s,%s,A{r}))' % (SR('H'), SR('A')), 8: '=IF(OR(A{r}="",G{r}=0),"",C{r}/G{r})', 9: '=IF(A{r}="","",G{r}*%s+H{r})' % CPH, 10: '=IF(A{r}="","",C{r}-J{r})', 11: '=IF(OR(A{r}="",C{r}=0),"",K{r}/C{r})',
         12: '=IF(OR(A{r}="",NOT(ISNUMBER(I{r}))),"",IF(I{r}>=%s,"on target","BELOW TARGET"))' % TGT, 13: '=IF(A{r}="","",A{r}-WEEKDAY(A{r},2)+1)'}
    bk.table(dy, 5, 1, hd, [[d[0]] for d in days], [12, 8, 12, 10, 10, 10, 10, 10, 12, 11, 11, 10, 14, 14], {0: 'yyyy-mm-dd', 2: MONEY, 3: '0.00', 4: '0.00', 5: '0.00', 6: '0.00', 7: MONEY, 8: MONEY, 9: MONEY, 10: MONEY, 11: '0%', 13: 'yyyy-mm-dd'}, F, extra=100 - len(days))
    dy.row_dimensions[5].height = 44; bk.cf_formula(dy, 'A6:N105', '$M6="BELOW TARGET"'); bk.cf_neg(dy, 'K6:K105')
    DY = lambda c: 'Days!$%s$6:$%s$105' % (c, c)
    wk = bk.sheet('Weekly', tab='F59E0B'); bk.banner(wk, 'Weekly summary', 'Weeks are taken from the dates on the Days tab (Monday start).', 1)
    bk.head(wk, 5, 1, ['Week starting', 'Days worked', 'Stops', 'Revenue', 'Truck hours', 'Revenue per truck hour', 'Cost', 'Profit', 'Days below target'], [14, 10, 8, 12, 11, 14, 12, 12, 12])
    wk.cell(4, 1, 'First week (Monday):').font = Font(name=FONT, size=10, bold=True); bk.inp(wk, 4, 2, D(2026, 11, 23), 'yyyy-mm-dd')
    for k in range(12):
        r = 6 + k; wc = '$B$4+%d' % (7 * k) if True else ''
        bk.calc(wk, r, 1, '=$B$4+%d' % (7 * k), 'yyyy-mm-dd')
        vals = ['=COUNTIFS(%s,A%d)' % (DY('N'), r), '=SUMIFS(%s,%s,A%d)' % (DY('B'), DY('N'), r), '=SUMIFS(%s,%s,A%d)' % (DY('C'), DY('N'), r), '=SUMIFS(%s,%s,A%d)' % (DY('G'), DY('N'), r), '=IF(E%d=0,"",D%d/E%d)' % (r, r, r), '=SUMIFS(%s,%s,A%d)' % (DY('J'), DY('N'), r), '=SUMIFS(%s,%s,A%d)' % (DY('K'), DY('N'), r), '=COUNTIFS(%s,A%d,%s,"BELOW TARGET")' % (DY('N'), r, DY('M'))]
        for j, v in enumerate(vals): bk.calc(wk, r, 2 + j, v, [INT, INT, MONEY, '0.00', MONEY, MONEY, MONEY, INT][j])
    # checks
    cph = 58; tg = 140; tot_rev = 0; tot_prof = 0
    for i, d in enumerate(days):
        ss_ = [s for s in stops if s[0] == d[0]]; rev = sum(s[3] for s in ss_); hrs = sum((s[4] + s[5] + (s[6] or 0)) for s in ss_) / 60; fees = sum((s[7] or 0) for s in ss_); cost = hrs * cph + fees; rr = 6 + i
        tot_rev += rev; tot_prof += rev - cost
        bk.check('Days', 'B%d' % rr, len(ss_)); bk.check('Days', 'C%d' % rr, rev); bk.check('Days', 'G%d' % rr, hrs, 0.001); bk.check('Days', 'H%d' % rr, fees, 0.001); bk.check('Days', 'I%d' % rr, rev / hrs, 0.001); bk.check('Days', 'J%d' % rr, cost, 0.001); bk.check('Days', 'K%d' % rr, rev - cost, 0.001)
        bk.check('Days', 'M%d' % rr, 'on target' if rev / hrs >= tg else 'BELOW TARGET')
    bk.check('Weekly', 'D6', tot_rev); bk.check('Weekly', 'H6', tot_prof, 0.001); bk.check('Weekly', 'B6', len(days)); bk.check('Weekly', 'C6', len(stops))
    p = bk.save(OUT); META.append(dict(id='RouteDayProfitSheet', file=p, checks=bk.checks, na_ok=[]))
c05()
json.dump(META, open('meta.json', 'w')); print('built', [m['id'] for m in META])
