# Lane C 2026-12-04 build1: C01 ThriftBasis and C05 Reseller Payout Reconciler. usage: python3 lanec1.py <outdir>
import sys, os, json, datetime, random
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date; META = []; rnd = random.Random(1204)

# ===================== C01 ThriftBasis =====================
def c01():
    bk = Book('ThriftBasis', 'ThriftBasis', '#7048e8', 24, 'Real profit per thrifted item, with the fees of the platform that sold it.')
    bk.start('Track one-off thrift and resale finds item by item: what you paid, where you listed, what it sold for and what the platform actually took. ThriftBasis works out profit and margin per item using the fee profile of the platform that sold it, days to sell, the 90-day sell-through rate by category and which listings are going stale.',
      ['Fees tab: check each platform fee against its current fee page and edit the yellow cells. The starting numbers are only examples.',
       'Settings tab: set the "as of" date (type =TODAY() to track live), the days after which a listing counts as aged, and the sell-through window (default 90 days).',
       'Items tab: one row per item (yellow cells): date bought, store, cost, category, listed date, platform, list price, and when sold the sold date, sale price and shipping you paid.',
       'Read profit, margin and days to sell on each row, then the Dashboard for totals, sell-through by category and platform results.',
       'Delete the sample rows (select the yellow cells and press Delete) before entering your own.'],
      ['Profit = sale price - platform and payment fees - shipping you paid - item cost. Fee = sale price x (fee % + payment %) + fixed fee + fixed payment fee. Buyer-paid shipping is not counted as your income here: enter only the shipping cost YOU paid.',
       'Sell-through % = items listed at least N days ago that sold within N days of listing, divided by items listed at least N days ago.',
       'The fee tables are examples. Platforms change fees and have exceptions (item price tiers, promoted listings, category rates). Check current fees before relying on the margins.',
       'Sample items and prices are made up.'])
    fs = bk.sheet('Fees'); fs.column_dimensions['A'].width = 3
    bk.banner(fs, 'Fees', 'EXAMPLE values: check each platform\'s current fees and edit the yellow cells.', 2)
    plats = [['eBay (example)', 0.136, 0.40, 0.0, 0.0], ['Poshmark (example)', 0.20, 0.0, 0.0, 0.0], ['Mercari (example)', 0.10, 0.0, 0.029, 0.50], ['Depop (example)', 0.0, 0.0, 0.033, 0.45], ['Local / cash', 0.0, 0.0, 0.0, 0.0]]
    bk.table(fs, 5, 2, ['Platform', 'Selling fee % of price', 'Fixed fee per order', 'Payment fee %', 'Fixed payment fee'], plats + [], [26, 16, 16, 14, 16], {1: PCT, 2: MONEY, 3: PCT, 4: MONEY}, extra=5, freeze=False)
    FP = 'Fees!$B$6:$B$15'; FPC = 'Fees!$C$6:$C$15'; FFX = 'Fees!$D$6:$D$15'; FPY = 'Fees!$E$6:$E$15'; FPX = 'Fees!$F$6:$F$15'
    st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 44; st.column_dimensions['C'].width = 16; st.column_dimensions['E'].width = 22
    bk.banner(st, 'Settings', 'Yellow = your inputs.', 2)
    bk.label(st, 6, 2, 'As-of date (type =TODAY() to track live)', bold=False); bk.inp(st, 6, 3, D(2026, 12, 1), 'yyyy-mm-dd')
    bk.label(st, 7, 2, 'Listing counts as AGED after (days)', bold=False); bk.inp(st, 7, 3, 60, '0')
    bk.label(st, 8, 2, 'Sell-through window (days)', bold=False); bk.inp(st, 8, 3, 90, '0')
    ASOF, AGED, WIN = 'Settings!$C$6', 'Settings!$C$7', 'Settings!$C$8'
    cats = ['Tops', 'Dresses', 'Jackets', 'Shoes', 'Bags', 'Home', 'Other']
    bk.label(st, 10, 2, 'CATEGORIES', color=bk.accent, size=12)
    for i, c in enumerate(cats + [''] * 3): bk.inp(st, 11 + i, 2, c or None)
    CAT = 'Settings!$B$11:$B$20'
    # sample data
    stores = ['Goodwill North', 'Estate sale', 'Salvation Army', 'Church sale', 'Thrift Hub']
    desc = [('Wool blazer', 'Jackets', 8, 62), ('Floral midi dress', 'Dresses', 5, 38), ('Leather boots', 'Shoes', 12, 85), ('Coach-style tote', 'Bags', 15, 70), ('Denim jacket', 'Jackets', 7, 45), ('Silk blouse', 'Tops', 4, 34), ('Running shoes', 'Shoes', 9, 48), ('Ceramic vase', 'Home', 3, 28), ('Cashmere sweater', 'Tops', 10, 58), ('Wrap dress', 'Dresses', 6, 40), ('Messenger bag', 'Bags', 7, 36), ('Linen shirt', 'Tops', 3, 24), ('Trench coat', 'Jackets', 14, 90), ('Sandals', 'Shoes', 5, 30), ('Cast iron pan', 'Home', 6, 35), ('Graphic tee', 'Tops', 2, 22), ('Maxi dress', 'Dresses', 5, 36), ('Clutch', 'Bags', 4, 26), ('Fleece jacket', 'Jackets', 6, 38), ('Loafers', 'Shoes', 8, 52), ('Throw blanket', 'Home', 4, 25), ('Vintage scarf', 'Other', 2, 20), ('Cardigan', 'Tops', 5, 32), ('Sundress', 'Dresses', 3, 27), ('Backpack', 'Bags', 6, 34)]
    platn = [p[0] for p in plats[:4]]
    items = []; t0 = D(2026, 7, 1)
    for i, (n, c, cost, lp) in enumerate(desc):
        bought = t0 + datetime.timedelta(days=i * 5); listed = bought + datetime.timedelta(days=rnd.randint(1, 4)); pl = platn[i % 4]
        r = i % 5
        if i in (3, 12, 18, 21): row = ['T%03d' % (i + 1), n, bought, stores[i % 5], cost, c, listed, pl, lp, None, None, None, 'Listed']        # unsold listed (aged)
        elif i in (22, 23, 24): row = ['T%03d' % (i + 1), n, bought, stores[i % 5], cost, c, None, None, None, None, None, None, 'In stock']
        else:
            dts = rnd.randint(4, 70); sold = listed + datetime.timedelta(days=dts); sp = round(lp * rnd.choice([0.85, 0.9, 1.0]), 2); ship = rnd.choice([0, 5.5, 7.2, 8.5]) if c != 'Home' else 11.0
            row = ['T%03d' % (i + 1), n, bought, stores[i % 5], cost, c, listed, pl, lp, sold, sp, ship, 'Sold']
        items.append(row)
    it = bk.sheet('Items'); bk.banner(it, 'Items', 'One row per item. Yellow = you type. Grey = calculated.', 1)
    hd = ['Item ID', 'Description', 'Date bought', 'Store', 'Cost', 'Category', 'Listed date', 'Platform', 'List price', 'Sold date', 'Sale price', 'Shipping you paid', 'Status', 'Fees', 'Profit', 'Margin %', 'Days to sell', 'Age of listing (days)', 'Aged?', 'In sell-through cohort', 'Sold within window']
    lk = lambda rng: 'INDEX(%s,MATCH(H{r},%s,0))' % (rng, FP)
    F = {13: '=IF(OR(K{r}="",H{r}=""),"",IFERROR(K{r}*(%s+%s)+%s+%s,"check platform"))' % (lk(FPC), lk(FPY), lk(FFX), lk(FPX)),
         14: '=IF(OR(K{r}="",NOT(ISNUMBER(N{r}))),"",K{r}-N{r}-L{r}-E{r})',
         15: '=IF(OR(K{r}="",NOT(ISNUMBER(O{r}))),"",IF(K{r}=0,0,O{r}/K{r}))',
         16: '=IF(OR(J{r}="",G{r}=""),"",J{r}-G{r})',
         17: '=IF(OR(G{r}="",J{r}<>""),"",%s-G{r})' % ASOF,
         18: '=IF(AND(ISNUMBER(R{r}),R{r}>%s),"AGED","")' % AGED,
         19: '=IF(G{r}="","",IF(G{r}<=%s-%s,1,0))' % (ASOF, WIN),
         20: '=IF(G{r}="","",IF(AND(T{r}=1,J{r}<>"",ISNUMBER(Q{r}),Q{r}<=%s),1,0))' % WIN}
    fm = {2: 'yyyy-mm-dd', 4: MONEY, 6: 'yyyy-mm-dd', 8: MONEY, 9: 'yyyy-mm-dd', 10: MONEY, 11: MONEY, 13: MONEY, 14: MONEY, 15: PCT, 16: '0', 17: '0'}
    bk.table(it, 5, 1, hd, items, [9, 22, 12, 16, 9, 12, 12, 20, 10, 12, 10, 11, 10, 9, 10, 9, 9, 11, 8, 11, 11], fm, F, extra=200 - len(items), validations={5: CAT, 7: FP, 12: ['In stock', 'Listed', 'Sold']})
    it.row_dimensions[5].height = 44
    bk.cf_formula(it, 'A6:U205', '$S6="AGED"', color='FEF3C7', font='92400E')
    bk.cf_neg(it, 'O6:O205')
    # dashboard
    db = bk.sheet('Dashboard', tab='F59E0B'); bk.banner(db, 'Dashboard', 'Totals, platform results and sell-through by category.', 2); db.column_dimensions['A'].width = 3
    for c in 'BCDEFGHIJ': db.column_dimensions[c].width = 16
    IR = lambda c: 'Items!$%s$6:$%s$205' % (c, c)
    kp = [('Items logged', 'COUNTA(%s)' % IR('A'), INT), ('Items sold', 'COUNT(%s)' % IR('K'), INT), ('Money spent on items', 'SUM(%s)' % IR('E'), MONEY0), ('Sales revenue', 'SUM(%s)' % IR('K'), MONEY0),
          ('Fees paid', 'SUM(%s)' % IR('N'), MONEY0), ('Profit on sold items', 'SUM(%s)' % IR('O'), MONEY0), ('Average margin on sold items', 'IFERROR(SUM(%s)/SUM(%s),0)' % (IR('O'), IR('K')), PCT),
          ('Average days to sell', 'IFERROR(AVERAGE(%s),0)' % IR('Q'), '0.0'), ('Aged listings', 'COUNTIF(%s,"AGED")' % IR('S'), INT), ('Cost still tied up in unsold items', 'SUMIFS(%s,%s,"<>Sold")' % (IR('E'), IR('A')) if False else 'SUM(%s)-SUMIFS(%s,%s,"Sold")' % (IR('E'), IR('E'), IR('M')), MONEY0)]
    for i, (lab, fx, fmt) in enumerate(kp): bk.kpi(db, 5 + 3 * (i // 5), 2 + 2 * (i % 5), lab, '=' + fx, fmt, span=2)
    r0 = 13
    bk.label(db, r0 - 1, 2, 'Sell-through by category (items listed at least N days ago, sold within N days)', size=13, color=bk.accent)
    bk.head(db, r0, 2, ['Category', 'Items logged', 'Items sold', 'Profit', 'Avg margin', 'Cohort (listed >= N days ago)', 'Sold within N days', 'Sell-through %'])
    for k in range(10):
        r = r0 + 1 + k; s = 'Settings!$B$%d' % (11 + k)
        vals = ['=IF(%s="","",%s)' % (s, s), '=IF($B%d="","",COUNTIF(%s,$B%d))' % (r, IR('F'), r), '=IF($B%d="","",COUNTIFS(%s,$B%d,%s,"Sold"))' % (r, IR('F'), r, IR('M')),
                '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, IR('O'), IR('F'), r), '=IF($B%d="","",IFERROR(SUMIFS(%s,%s,$B%d)/SUMIFS(%s,%s,$B%d),0))' % (r, IR('O'), IR('F'), r, IR('K'), IR('F'), r),
                '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, IR('T'), IR('F'), r), '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, IR('U'), IR('F'), r), '=IF($B%d="","",IF(G%d=0,"n/a",H%d/G%d))' % (r, r, r, r)]
        for j, v in enumerate(vals): bk.calc(db, r, 2 + j, v, [None, INT, INT, MONEY, PCT, INT, INT, PCT][j])
    r1 = r0 + 14
    bk.label(db, r1 - 1, 2, 'Results by platform (sold items)', size=13, color=bk.accent)
    bk.head(db, r1, 2, ['Platform', 'Items sold', 'Revenue', 'Fees', 'Profit', 'Margin', 'Avg days to sell'])
    for k in range(10):
        r = r1 + 1 + k; s = 'Fees!$B$%d' % (6 + k)
        vals = ['=IF(%s="","",%s)' % (s, s), '=IF($B%d="","",COUNTIFS(%s,$B%d,%s,"Sold"))' % (r, IR('H'), r, IR('M')), '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, IR('K'), IR('H'), r), '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, IR('N'), IR('H'), r),
                '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, IR('O'), IR('H'), r), '=IF($B%d="","",IF(D%d=0,0,F%d/D%d))' % (r, r, r, r), '=IF($B%d="","",IFERROR(AVERAGEIFS(%s,%s,$B%d),0))' % (r, IR('Q'), IR('H'), r)]
        for j, v in enumerate(vals): bk.calc(db, r, 2 + j, v, [None, INT, MONEY, MONEY, MONEY, PCT, '0.0'][j])
    # checks (independent python)
    pf = {p[0]: p for p in plats}
    def calc(row):
        if row[10] is None: return None
        p = pf[row[7]]; fee = row[10] * (p[1] + p[3]) + p[2] + p[4]; return fee, row[10] - fee - row[11] - row[4]
    sold = [r for r in items if r[10] is not None]; asof = D(2026, 12, 1)
    for i in (0, 1, 2, 5):
        c = calc(items[i])
        if c: bk.check('Items', 'N%d' % (6 + i), c[0]); bk.check('Items', 'O%d' % (6 + i), c[1]); bk.check('Items', 'Q%d' % (6 + i), (items[i][9] - items[i][6]).days)
    bk.check('Dashboard', 'B6', len(items)); bk.check('Dashboard', 'D6', len(sold)); bk.check('Dashboard', 'F6', sum(r[4] for r in items)); bk.check('Dashboard', 'H6', sum(r[10] for r in sold), 0.001)
    bk.check('Dashboard', 'J6', sum(calc(r)[0] for r in sold), 0.001); bk.check('Dashboard', 'B9', sum(calc(r)[1] for r in sold), 0.001)
    bk.check('Dashboard', 'D9', sum(calc(r)[1] for r in sold) / sum(r[10] for r in sold), 0.001); bk.check('Dashboard', 'F9', sum((r[9] - r[6]).days for r in sold) / len(sold), 0.001)
    bk.check('Dashboard', 'H9', sum(1 for r in items if r[12] != 'Sold' and r[6] is not None and (asof - r[6]).days > 60))
    bk.check('Dashboard', 'J9', sum(r[4] for r in items if r[12] != 'Sold'))
    for cat in cats[:4]:
        row = r0 + 1 + cats.index(cat); coh = [r for r in items if r[5] == cat and r[6] is not None and r[6] <= asof - datetime.timedelta(days=90)]; sw = [r for r in coh if r[9] is not None and (r[9] - r[6]).days <= 90]
        bk.check('Dashboard', 'G%d' % row, len(coh)); bk.check('Dashboard', 'H%d' % row, len(sw))
        if coh: bk.check('Dashboard', 'I%d' % row, len(sw) / len(coh), 0.001)
    p = bk.save(OUT); META.append(dict(id='ThriftBasis', file=p, checks=bk.checks, na_ok=[]))
c01()

# ===================== C05 Reconciler =====================
def c05():
    bk = Book('ResellerPayoutReconciler', 'Reseller Year-End Records Pack', '#2b8a3e', 22, 'Platform payouts and 1099-K gross vs your own sales records.')
    bk.start('A record-keeping workbook for resellers: reconcile what each selling platform reports (monthly gross, fees, shipping, payouts and the 1099-K style gross you were sent) against your own item sales, then print a year summary for your accountant. It spots differences, it does not decide what is taxable.',
      ['Settings tab: set the year, your platform names, the variance % that should be flagged (default 1%) and, if you use it, your mileage rate (check the current official rate yourself: left blank on purpose).',
       'Monthly tab: for each platform and month enter what the platform reports: gross sales, fees, shipping labels and payouts received.',
       'Sales tab: paste or type your own item sales (date, platform, item, sale price, fees, shipping paid, cost of goods).',
       'Reconcile tab: type the gross shown on each platform tax form (if you received one) and read the differences and CHECK flags.',
       'Mileage tab: log sourcing trips. Year Summary tab: print it and hand it to your accountant with the exports.'],
      ['NOT TAX ADVICE. This workbook only organises records. Platform reports, tax forms and rules differ by country and year, and many items sold at a loss are not income. Ask a qualified accountant what applies to you.',
       'A flag means the numbers differ by more than your threshold: common causes are refunds, cancelled orders, sales tax collected, tips, fees netted from payouts and timing at year end.',
       'Sample data is made up. The platforms named are examples.'])
    st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 44; st.column_dimensions['C'].width = 16
    bk.banner(st, 'Settings', 'Yellow = your inputs.', 2)
    bk.label(st, 6, 2, 'Tax / record year', bold=False); bk.inp(st, 6, 3, 2026, '0')
    bk.label(st, 7, 2, 'Flag when a difference is larger than (% of platform gross)', bold=False); bk.inp(st, 7, 3, 0.01, PCT)
    bk.label(st, 8, 2, 'Mileage rate per mile (check the current official rate; blank = not used)', bold=False); bk.inp(st, 8, 3, None, MONEY)
    YR, THR, MR = 'Settings!$C$6', 'Settings!$C$7', 'Settings!$C$8'
    plats = ['eBay', 'Poshmark', 'Mercari']
    bk.label(st, 10, 2, 'PLATFORMS (up to 8)', color=bk.accent, size=12)
    for i, p in enumerate(plats + [''] * 5): bk.inp(st, 11 + i, 2, p or None)
    PL = 'Settings!$B$11:$B$18'
    # sample sales
    sales = []; n = 0
    for m in range(1, 13):
        for pi, pl in enumerate(plats):
            for k in range(1 if m % 2 else 2):
                if (m + pi) % 3 == 0 and k == 1: continue
                n += 1; price = round(rnd.uniform(18, 95), 2); rate = {'eBay': 0.136, 'Poshmark': 0.20, 'Mercari': 0.10}[pl]
                fee = round(price * rate + (0.40 if pl == 'eBay' else 0), 2); ship = round(rnd.choice([0, 5.5, 7.8, 9.0]), 2); cogs = round(price * rnd.uniform(0.15, 0.4), 2)
                sales.append([D(2026, m, rnd.randint(2, 26)), pl, 'Item %d' % n, price, fee, ship, cogs])
    sa = bk.sheet('Sales'); bk.banner(sa, 'Sales', 'Your own record of every item sold. Paste or type (yellow).', 1)
    SR = lambda c: 'Sales!$%s$6:$%s$505' % (c, c)
    bk.table(sa, 5, 1, ['Sale date', 'Platform', 'Item', 'Sale price', 'Fees', 'Shipping paid', 'Cost of goods', 'Net (price - fees - shipping - cost)', 'Month'], sales, [12, 16, 24, 11, 10, 12, 12, 18, 8], {0: 'yyyy-mm-dd', 3: MONEY, 4: MONEY, 5: MONEY, 6: MONEY, 7: MONEY},
             {7: '=IF(D{r}="","",D{r}-E{r}-F{r}-G{r})', 8: '=IF(A{r}="","",MONTH(A{r}))'}, extra=500 - len(sales), validations={1: PL}); sa.row_dimensions[5].height = 40
    # monthly: platform reported
    rep = {}
    for s in sales:
        k = (s[1], s[0].month); g = rep.setdefault(k, [0, 0, 0]); g[0] += s[3]; g[1] += s[4]; g[2] += s[5]
    mrows = []
    for pl in plats:
        for m in range(1, 13):
            g = rep.get((pl, m), [0, 0, 0]); gross = g[0]; fee = g[1]; sh = g[2]
            if pl == 'Poshmark' and m == 11: gross = round(gross + 41.0, 2)      # deliberate variance: platform shows a sale you did not record
            exp = gross - fee - sh; pay = round(exp - (12.5 if (pl == 'Mercari' and m == 6) else 0), 2)
            mrows.append([pl, m, round(gross, 2), round(fee, 2), round(sh, 2), pay, None])
    mo = bk.sheet('Monthly'); bk.banner(mo, 'Monthly platform totals', 'From each platform\'s own sales / payout reports (yellow).', 1)
    MR_ = lambda c: 'Monthly!$%s$6:$%s$305' % (c, c)
    bk.table(mo, 5, 1, ['Platform', 'Month (1-12)', 'Gross sales reported', 'Fees reported', 'Shipping labels', 'Payouts received', 'Notes', 'Expected payout (gross - fees - shipping)', 'Payout gap'], mrows, [16, 10, 14, 12, 12, 14, 26, 18, 12], {2: MONEY, 3: MONEY, 4: MONEY, 5: MONEY, 7: MONEY, 8: MONEY},
             {7: '=IF(A{r}="","",C{r}-D{r}-E{r})', 8: '=IF(A{r}="","",F{r}-H{r})'}, extra=300 - len(mrows), validations={0: PL}); mo.row_dimensions[5].height = 44
    mo.freeze_panes = 'A6'
    # mileage
    mi = bk.sheet('Mileage'); bk.banner(mi, 'Mileage log', 'Sourcing trips (yellow). Rate is on the Settings tab.', 1)
    miles = [[D(2026, 2, 14), 'Estate sale and two thrift stores', 38], [D(2026, 5, 9), 'Thrift run', 52], [D(2026, 9, 20), 'Goodwill outlet and post office', 44], [D(2026, 11, 7), 'Estate sale', 61]]
    bk.table(mi, 5, 1, ['Date', 'Purpose / stores', 'Miles'], miles, [12, 40, 10], {0: 'yyyy-mm-dd', 2: '0.0'}, extra=100 - len(miles))
    MI = 'Mileage!$C$6:$C$105'
    # reconcile
    rc = bk.sheet('Reconcile', tab='F59E0B'); bk.banner(rc, 'Reconcile', 'Differences by platform. Type the form gross in the yellow column.', 2); rc.column_dimensions['A'].width = 3
    hd = ['Platform', 'Platform-reported gross (Monthly)', 'Tax-form gross (you type)', 'My recorded sales (Sales)', 'Platform vs mine', '% of platform gross', 'Flag', 'Form vs platform', '% of platform gross', 'Flag', 'Expected payouts', 'Payouts received', 'Payout gap', 'Flag']
    bk.head(rc, 5, 2, hd, [20, 16, 16, 16, 13, 11, 9, 13, 11, 9, 14, 14, 11, 9]); rc.row_dimensions[5].height = 52
    formg = {'eBay': None, 'Poshmark': None, 'Mercari': None}
    # form gross for sample: equals platform gross except Mercari +60
    tot = {pl: sum(m[2] for m in mrows if m[0] == pl) for pl in plats}
    for k in range(8):
        r = 6 + k; s = 'Settings!$B$%d' % (11 + k)
        bk.calc(rc, r, 2, '=IF(%s="","",%s)' % (s, s), None, bold=True)
        bk.calc(rc, r, 3, '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, MR_('C'), MR_('A'), r), MONEY)
        c = bk.inp(rc, r, 4, round(tot[plats[k]] + (60 if plats[k] == 'Mercari' else 0), 2) if k < 3 else None, MONEY)
        bk.calc(rc, r, 5, '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, SR('D'), SR('B'), r), MONEY)
        bk.calc(rc, r, 6, '=IF($B%d="","",C%d-E%d)' % (r, r, r), MONEY)
        bk.calc(rc, r, 7, '=IF($B%d="","",IF(C%d=0,0,F%d/C%d))' % (r, r, r, r), PCT)
        bk.calc(rc, r, 8, '=IF($B%d="","",IF(ABS(G%d)>%s,"CHECK",""))' % (r, r, THR))
        bk.calc(rc, r, 9, '=IF(OR($B%d="",D%d=""),"",D%d-C%d)' % (r, r, r, r), MONEY)
        bk.calc(rc, r, 10, '=IF(OR($B%d="",D%d=""),"",IF(C%d=0,0,I%d/C%d))' % (r, r, r, r, r), PCT)
        bk.calc(rc, r, 11, '=IF(OR($B%d="",D%d=""),"",IF(ABS(J%d)>%s,"CHECK",""))' % (r, r, r, THR))
        bk.calc(rc, r, 12, '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, MR_('H'), MR_('A'), r), MONEY)
        bk.calc(rc, r, 13, '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, MR_('F'), MR_('A'), r), MONEY)
        bk.calc(rc, r, 14, '=IF($B%d="","",M%d-L%d)' % (r, r, r), MONEY)
        bk.calc(rc, r, 15, '=IF($B%d="","",IF(C%d=0,0,IF(ABS(N%d/C%d)>%s,"CHECK","")))' % (r, r, r, r, THR))
    bk.cf_formula(rc, 'H6:H13', '$H6="CHECK"'); bk.cf_formula(rc, 'K6:K13', '$K6="CHECK"'); bk.cf_formula(rc, 'O6:O13', '$O6="CHECK"')
    bk.label(rc, 15, 2, 'Why do they differ? Refunds, cancelled orders, sales tax collected by the platform, tips, fees netted from payouts and timing at year end are common causes. A flag is a prompt to look, not a conclusion.', bold=False, size=10, color='6B7280')
    # year summary
    ys = bk.sheet('Year Summary', tab='2B8A3E'); ys.column_dimensions['A'].width = 3; ys.column_dimensions['B'].width = 46; ys.column_dimensions['C'].width = 18
    bk.banner(ys, 'Year summary', 'Printable records summary for your accountant.', 2)
    ys.cell(4, 2, '=Settings!$C$6&" resale records. NOT TAX ADVICE: records only, ask a qualified accountant what applies to you."').font = Font(name=FONT, size=10, bold=True, color='B91C1C')
    lines = [('Items sold (recorded)', '=COUNT(%s)' % SR('D'), INT), ('Gross sales (your records)', '=SUM(%s)' % SR('D'), MONEY), ('Platform and payment fees (your records)', '=SUM(%s)' % SR('E'), MONEY), ('Shipping paid (your records)', '=SUM(%s)' % SR('F'), MONEY),
             ('Cost of goods sold (your records)', '=SUM(%s)' % SR('G'), MONEY), ('Net from item sales (records)', '=C7-C8-C9-C10', MONEY), ('Sourcing miles logged', '=SUM(%s)' % MI, '0.0'),
             ('Mileage amount at your entered rate (blank rate = 0)', '=IF(ISNUMBER(%s),SUM(%s)*%s,0)' % (MR, MI, MR), MONEY), ('Net after mileage (records, before any other expenses)', '=C11-C13', MONEY),
             ('Platform-reported gross (all platforms)', '=SUM(%s)' % MR_('C'), MONEY), ('Difference: platform-reported vs your records', '=C15-C7', MONEY), ('Reconcile rows flagged CHECK', '=COUNTIF(Reconcile!$H$6:$H$13,"CHECK")+COUNTIF(Reconcile!$K$6:$K$13,"CHECK")+COUNTIF(Reconcile!$O$6:$O$13,"CHECK")', INT)]
    # row numbers: start at 6
    for i, (lab, fx, fmt) in enumerate(lines):
        r = 6 + i; ys.cell(r, 2, lab).font = Font(name=FONT, size=11, bold=lab.startswith('Net')); bk.calc(ys, r, 3, fx, fmt, bold=lab.startswith('Net'))
    # fix refs: lines begin row 6, so items sold=C6, gross=C7, fees=C8, ship=C9, cogs=C10, net=C11 (=C7-C8-C9-C10) ok, miles C12, mileage amount C13, net after C14, platform gross C15?? recompute below
    ys.cell(6 + len(lines) + 1, 2, 'By platform (your records)').font = Font(name=FONT, bold=True, size=12, color=bk.accent)
    r0 = 6 + len(lines) + 2; bk.head(ys, r0, 2, ['Platform', 'Gross (records)', 'Fees (records)', 'Cost of goods'])
    for c in 'DE': ys.column_dimensions[c].width = 16
    for k in range(8):
        r = r0 + 1 + k; s = 'Settings!$B$%d' % (11 + k)
        bk.calc(ys, r, 2, '=IF(%s="","",%s)' % (s, s)); bk.calc(ys, r, 3, '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, SR('D'), SR('B'), r), MONEY); bk.calc(ys, r, 4, '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, SR('E'), SR('B'), r), MONEY); bk.calc(ys, r, 5, '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, SR('G'), SR('B'), r), MONEY)
    ys.page_setup.orientation = 'portrait'
    # checks
    G = sum(s[3] for s in sales); FE = sum(s[4] for s in sales); SH = sum(s[5] for s in sales); CG = sum(s[6] for s in sales)
    # Year Summary rows: 6 items,7 gross,8 fees,9 ship,10 cogs,11 net,12 miles,13 mileage amt,14 net after,15 platform gross,16 diff,17 flagged
    bk.check('Year Summary', 'C6', len(sales)); bk.check('Year Summary', 'C7', G); bk.check('Year Summary', 'C8', FE); bk.check('Year Summary', 'C9', SH); bk.check('Year Summary', 'C10', CG); bk.check('Year Summary', 'C11', G - FE - SH - CG)
    bk.check('Year Summary', 'C12', sum(m[2] for m in miles)); bk.check('Year Summary', 'C13', 0); bk.check('Year Summary', 'C15', sum(m[2] for m in mrows)); bk.check('Year Summary', 'C16', sum(m[2] for m in mrows) - G)
    # Reconcile checks: Poshmark (row 7) gross differs by 41 from records -> flagged if >1%; Mercari form +60 -> form flag if >1%
    for k, pl in enumerate(plats):
        r = 6 + k; pg = tot[pl]; mine = sum(s[3] for s in sales if s[1] == pl)
        bk.check('Reconcile', 'C%d' % r, pg); bk.check('Reconcile', 'E%d' % r, mine); bk.check('Reconcile', 'F%d' % r, pg - mine); 
        if abs((pg - mine) / pg) > 0.01: bk.check('Reconcile', 'H%d' % r, 'CHECK')
        form = pg + (60 if pl == 'Mercari' else 0)
        if abs((form - pg) / pg) > 0.01: bk.check('Reconcile', 'K%d' % r, 'CHECK')
    pay_gap = lambda pl: sum(m[5] - (m[2] - m[3] - m[4]) for m in mrows if m[0] == pl)
    bk.check('Reconcile', 'N8', pay_gap('Mercari')); bk.check('Reconcile', 'N6', pay_gap('eBay'), 0.001)
    p = bk.save(OUT); META.append(dict(id='ResellerPayoutReconciler', file=p, checks=bk.checks, na_ok=[]))
c05()
json.dump(META, open('meta.json', 'w')); print('built', [m['id'] for m in META])
