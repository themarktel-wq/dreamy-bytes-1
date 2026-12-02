# Lane C 2026-12-03 build3: C11 Consignment Settlement Ledger and C14 Seasonal Range and Margin Planner (farm shops).
# usage (from tools/sheets/d20261203): python3 lanec3.py <outdir>
import sys, os, json, datetime
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date
META = []
NOTE = Font(name=FONT, size=9, italic=True, color='6B7280')

# ====================== C11 Consignment Settlement Ledger ======================
SUP = [  # name, contact, commission, terms
    ('Hollow Hill Eggs', 'sample@example.com', 0.20, 'Monthly'),
    ('Birch Lane Preserves', 'sample@example.com', 0.30, 'Monthly'),
    ('Ridge Meadow Lamb', 'sample@example.com', 0.25, 'Monthly'),
    ('Willow Crafts', 'sample@example.com', 0.35, 'Monthly'),
]
DELIV = [  # date, supplier, item, qty, retail
    (D(2026, 11, 2), 'Hollow Hill Eggs', 'Dozen eggs', 40, 5.00), (D(2026, 11, 16), 'Hollow Hill Eggs', 'Dozen eggs', 40, 5.00),
    (D(2026, 11, 2), 'Birch Lane Preserves', 'Strawberry jam', 24, 7.50), (D(2026, 11, 2), 'Birch Lane Preserves', 'Piccalilli', 12, 6.00),
    (D(2026, 11, 9), 'Ridge Meadow Lamb', 'Lamb chops pack', 10, 14.00), (D(2026, 11, 9), 'Ridge Meadow Lamb', 'Mince 500g', 12, 8.00),
    (D(2026, 11, 5), 'Willow Crafts', 'Beeswax candle', 15, 12.00), (D(2026, 11, 5), 'Willow Crafts', 'Wool mittens', 6, 28.00),
]
SALES = [  # date, supplier, item, qty, unit price
    (D(2026, 11, 3), 'Hollow Hill Eggs', 'Dozen eggs', 8, 5.00), (D(2026, 11, 7), 'Hollow Hill Eggs', 'Dozen eggs', 12, 5.00),
    (D(2026, 11, 14), 'Hollow Hill Eggs', 'Dozen eggs', 10, 5.00), (D(2026, 11, 20), 'Hollow Hill Eggs', 'Dozen eggs', 14, 5.00),
    (D(2026, 11, 26), 'Hollow Hill Eggs', 'Dozen eggs', 16, 5.00),
    (D(2026, 11, 4), 'Birch Lane Preserves', 'Strawberry jam', 6, 7.50), (D(2026, 11, 11), 'Birch Lane Preserves', 'Strawberry jam', 8, 7.50),
    (D(2026, 11, 18), 'Birch Lane Preserves', 'Strawberry jam', 5, 7.50), (D(2026, 11, 8), 'Birch Lane Preserves', 'Piccalilli', 3, 6.00),
    (D(2026, 11, 22), 'Birch Lane Preserves', 'Piccalilli', 4, 6.00),
    (D(2026, 11, 10), 'Ridge Meadow Lamb', 'Lamb chops pack', 3, 14.00), (D(2026, 11, 17), 'Ridge Meadow Lamb', 'Lamb chops pack', 4, 14.00),
    (D(2026, 11, 12), 'Ridge Meadow Lamb', 'Mince 500g', 5, 8.00), (D(2026, 11, 24), 'Ridge Meadow Lamb', 'Mince 500g', 4, 8.00),
    (D(2026, 11, 6), 'Willow Crafts', 'Beeswax candle', 4, 12.00), (D(2026, 11, 15), 'Willow Crafts', 'Beeswax candle', 5, 12.00),
    (D(2026, 11, 21), 'Willow Crafts', 'Wool mittens', 2, 28.00), (D(2026, 11, 28), 'Willow Crafts', 'Wool mittens', 1, 28.00),
    (D(2026, 12, 2), 'Hollow Hill Eggs', 'Dozen eggs', 9, 5.00),   # outside the November period on purpose
]
RETS = [  # date, supplier, item, qty returned unsold
    (D(2026, 11, 30), 'Birch Lane Preserves', 'Piccalilli', 2), (D(2026, 11, 30), 'Willow Crafts', 'Beeswax candle', 3),
]
DED = {'Willow Crafts': 4.50}   # deduction in the period (e.g. broken item), on Settlement
PFROM, PTO = D(2026, 11, 1), D(2026, 11, 30)
SEL = 'Birch Lane Preserves'

def c11():
    bk = Book('ConsignmentLedger', 'Consignment Settlement Ledger', '#7a3e12', 24, 'Pay every local producer the right amount, with a statement to match.')
    bk.start('A ledger for farm shops and farm stops that sell local producers\' goods on consignment (jam, eggs, meat, crafts). Log what each supplier delivers, what sells and what comes back unsold; the workbook applies each supplier\'s commission, works out the payout for any period and prints a one-page statement per supplier.',
      ['Suppliers tab: add each producer once with the commission % your shop keeps. Names here feed the drop-downs everywhere else.',
       'Deliveries tab: one row each time a supplier drops off stock (date, supplier, item, quantity, shelf price).',
       'Sales tab: log what sold, per supplier. Type the shelf price actually charged; the commission and payout are worked out for you.',
       'Returns tab: log unsold goods you hand back so the shelf count stays right.',
       'Settlement tab: type the period start and end dates and any deductions (for example breakage). Read each supplier\'s sales, commission, payout and stock still on the shelf.',
       'Statement tab: pick a supplier in the yellow cell and print. Delete the sample rows and type your own.'],
      ['Commission is worked out on sales inside the period you set. The stock-on-shelf count uses all deliveries, sales and returns to date.',
       'All suppliers, prices and commission rates here are made-up samples. This is a record-keeping tool, not tax, payroll or legal advice. Check local rules on paying suppliers and on sales tax.',
       'The Statement lists up to 40 sales lines for the chosen period; the totals always include every line, and a note appears if there are more than 40.'])
    S0, S1 = 6, 25      # Suppliers rows
    ws = bk.sheet('Suppliers'); ws.column_dimensions['A'].width = 3
    bk.banner(ws, 'Suppliers', 'One row per producer. Commission % is what the shop keeps.', 2)
    bk.table(ws, 5, 2, ['Supplier', 'Contact (optional)', 'Shop commission %', 'Payout terms'], [list(s) for s in SUP], widths=[30, 28, 18, 18], fmts={2: '0%'}, extra=16, freeze=True)
    S_RNG = 'Suppliers!$B$%d:$B$%d' % (S0, S1)
    dvs = lambda: '=' + S_RNG
    # Deliveries
    dv = bk.sheet('Deliveries'); dv.column_dimensions['A'].width = 3
    bk.banner(dv, 'Deliveries', 'Stock a supplier brought in. Retail price is your shelf price.', 2)
    DL0, DL1 = 6, 205
    bk.table(dv, 5, 2, ['Date', 'Supplier', 'Item', 'Qty delivered', 'Shelf price each'], [[a, b, c, d_, e] for a, b, c, d_, e in DELIV], widths=[14, 28, 28, 14, 16],
             fmts={0: DATE, 3: INT, 4: MONEY}, extra=len(range(DL0, DL1 + 1)) - len(DELIV), validations={1: dvs()})
    # Sales
    sl = bk.sheet('Sales'); sl.column_dimensions['A'].width = 3
    bk.banner(sl, 'Sales', 'Log what sold. Commission and payout columns fill themselves.', 2)
    SL0, SL1 = 6, 505
    bk.table(sl, 5, 2, ['Date', 'Supplier', 'Item', 'Qty sold', 'Unit price', 'Line total', 'Shop commission', 'Supplier share', 'Statement line #'], [[a, b, c, d_, e] for a, b, c, d_, e in SALES],
             widths=[14, 28, 28, 11, 12, 13, 15, 15, 14], fmts={0: DATE, 3: INT, 4: MONEY, 5: MONEY, 6: MONEY, 7: MONEY, 8: '0'},
             formulas={5: '=IF(OR(E{r}="",F{r}=""),"",E{r}*F{r})',
                       6: '=IF(G{r}="","",ROUND(G{r}*IFERROR(VLOOKUP(C{r},Suppliers!$B$%d:$D$%d,3,FALSE),0),2))' % (S0, S1),
                       7: '=IF(G{r}="","",G{r}-H{r})',
                       8: '=IF(AND(C{r}=Statement!$C$4,B{r}<>"",B{r}>=Settlement!$C$4,B{r}<=Settlement!$C$5),1+MAX(J$5:J%d),"")' % 0},
             extra=SL1 - SL0 + 1 - len(SALES), validations={1: dvs()})
    # fix the running-index formula (needs the previous row, so rewrite per row)
    for r in range(SL0, SL1 + 1):
        sl.cell(r, 10).value = '=IF(AND(C%d=Statement!$C$4,B%d<>"",B%d>=Settlement!$C$4,B%d<=Settlement!$C$5),1+MAX(J$5:J%d),"")' % (r, r, r, r, r - 1)
    # Returns
    rt = bk.sheet('Returns'); rt.column_dimensions['A'].width = 3
    bk.banner(rt, 'Returns', 'Unsold goods handed back to the supplier.', 2)
    RT0, RT1 = 6, 105
    bk.table(rt, 5, 2, ['Date', 'Supplier', 'Item', 'Qty returned'], [list(x) for x in RETS], widths=[14, 28, 28, 14], fmts={0: DATE, 3: INT}, extra=RT1 - RT0 + 1 - len(RETS), validations={1: dvs()})
    # Settlement
    st = bk.sheet('Settlement', tab='F59E0B'); st.column_dimensions['A'].width = 3
    bk.banner(st, 'Settlement', 'Payout per supplier for the period below. Yellow cells are yours.', 2)
    bk.label(st, 4, 2, 'Period start', bold=True); bk.inp(st, 4, 3, PFROM, DATE)
    bk.label(st, 5, 2, 'Period end', bold=True); bk.inp(st, 5, 3, PTO, DATE)
    hdr = ['Supplier', 'Commission %', 'Sales in period', 'Units sold in period', 'Shop commission', 'Supplier payout (before deductions)', 'Deductions (you type)', 'NET PAYOUT', 'Shop share of sales', 'Delivered to date', 'Sold to date', 'Returned to date', 'On shelf now']
    ST0 = 8
    bk.head(st, ST0 - 1, 2, hdr, [30, 13, 15, 13, 15, 18, 15, 15, 12, 13, 12, 13, 12])
    NS = 20
    for i in range(NS):
        r = ST0 + i; sr = S0 + i
        bk.calc(st, r, 2, '=IF(Suppliers!B%d="","",Suppliers!B%d)' % (sr, sr))
        bk.calc(st, r, 3, '=IF(B%d="","",Suppliers!D%d)' % (r, sr), '0%')
        bk.calc(st, r, 4, '=IF(B%d="","",SUMIFS(Sales!$G$%d:$G$%d,Sales!$C$%d:$C$%d,B%d,Sales!$B$%d:$B$%d,">="&$C$4,Sales!$B$%d:$B$%d,"<="&$C$5))' % (r, SL0, SL1, SL0, SL1, r, SL0, SL1, SL0, SL1), MONEY)
        bk.calc(st, r, 5, '=IF(B%d="","",SUMIFS(Sales!$E$%d:$E$%d,Sales!$C$%d:$C$%d,B%d,Sales!$B$%d:$B$%d,">="&$C$4,Sales!$B$%d:$B$%d,"<="&$C$5))' % (r, SL0, SL1, SL0, SL1, r, SL0, SL1, SL0, SL1), INT)
        bk.calc(st, r, 6, '=IF(B%d="","",SUMIFS(Sales!$H$%d:$H$%d,Sales!$C$%d:$C$%d,B%d,Sales!$B$%d:$B$%d,">="&$C$4,Sales!$B$%d:$B$%d,"<="&$C$5))' % (r, SL0, SL1, SL0, SL1, r, SL0, SL1, SL0, SL1), MONEY)
        bk.calc(st, r, 7, '=IF(B%d="","",D%d-F%d)' % (r, r, r), MONEY)
        x = bk.inp(st, r, 8, DED.get(SUP[i][0]) if i < len(SUP) else None, MONEY)
        bk.calc(st, r, 9, '=IF(B%d="","",G%d-N(H%d))' % (r, r, r), MONEY, bold=True)
        bk.calc(st, r, 10, '=IF(OR(B%d="",D%d=0),"",F%d/D%d)' % (r, r, r, r), '0.0%')
        bk.calc(st, r, 11, '=IF(B%d="","",SUMIFS(Deliveries!$E$%d:$E$%d,Deliveries!$C$%d:$C$%d,B%d))' % (r, DL0, DL1, DL0, DL1, r), INT)
        bk.calc(st, r, 12, '=IF(B%d="","",SUMIFS(Sales!$E$%d:$E$%d,Sales!$C$%d:$C$%d,B%d))' % (r, SL0, SL1, SL0, SL1, r), INT)
        bk.calc(st, r, 13, '=IF(B%d="","",SUMIFS(Returns!$E$%d:$E$%d,Returns!$C$%d:$C$%d,B%d))' % (r, RT0, RT1, RT0, RT1, r), INT)
        bk.calc(st, r, 14, '=IF(B%d="","",K%d-L%d-M%d)' % (r, r, r, r), INT)
    tr = ST0 + NS
    bk.label(st, tr, 2, 'TOTAL', bold=True)
    for col, fmt in ((4, MONEY), (5, INT), (6, MONEY), (7, MONEY), (8, MONEY), (9, MONEY)):
        bk.calc(st, tr, col, '=SUM(%s%d:%s%d)' % (CL(col), ST0, CL(col), tr - 1), fmt, bold=True)
    bk.calc(st, tr, 10, '=IF(D%d=0,"",F%d/D%d)' % (tr, tr, tr), '0.0%', bold=True)
    bk.cf_neg(st, 'I%d:I%d' % (ST0, tr))
    st.cell(tr + 2, 2, 'Net payout = sales in period minus shop commission minus deductions. Stock on shelf = delivered - sold - returned, all to date. A negative on-shelf number means a sale or return was logged that was never delivered.').font = NOTE
    bk.cf_formula(st, 'N%d:N%d' % (ST0, tr - 1), 'AND(ISNUMBER(N%d),N%d<0)' % (ST0, ST0))
    bk.kpi(st, 4, 5, 'Sales in period', '=D%d' % tr, MONEY0); bk.kpi(st, 4, 7, 'Shop commission', '=F%d' % tr, MONEY0); bk.kpi(st, 4, 9, 'To pay suppliers', '=I%d' % tr, MONEY0)
    # Statement
    sm = bk.sheet('Statement', tab='10B981'); sm.column_dimensions['A'].width = 3
    bk.banner(sm, 'Supplier Statement', 'Pick a supplier, then print this sheet. Period comes from the Settlement tab.', 2)
    bk.label(sm, 4, 2, 'Supplier:', bold=True); sm.merge_cells('C4:E4'); c = bk.inp(sm, 4, 3, SEL)
    dvx = DataValidation(type='list', formula1='=' + S_RNG, allow_blank=False); sm.add_data_validation(dvx); dvx.add('C4')
    bk.label(sm, 5, 2, 'Period:', bold=True); sm.cell(5, 3, '=TEXT(Settlement!C4,"d mmm yyyy")&" to "&TEXT(Settlement!C5,"d mmm yyyy")').font = Font(name=FONT, size=11)
    bk.label(sm, 6, 2, 'Shop commission %:', bold=True); bk.calc(sm, 6, 3, '=IFERROR(VLOOKUP($C$4,Suppliers!$B$%d:$D$%d,3,FALSE),"?")' % (S0, S1), '0%')
    for col, w in zip('BCDEFG', [22, 30, 10, 13, 14, 14]): sm.column_dimensions[col].width = w
    bk.head(sm, 8, 2, ['Date', 'Item', 'Qty', 'Unit price', 'Line total', 'Shop commission'])
    NL = 40
    for k in range(1, NL + 1):
        r = 8 + k
        m = 'MATCH(%d,Sales!$J$%d:$J$%d,0)' % (k, SL0, SL1)
        bk.calc(sm, r, 2, '=IFERROR(INDEX(Sales!$B$%d:$B$%d,%s),"")' % (SL0, SL1, m), DATE)
        bk.calc(sm, r, 3, '=IFERROR(INDEX(Sales!$D$%d:$D$%d,%s),"")' % (SL0, SL1, m))
        bk.calc(sm, r, 4, '=IFERROR(INDEX(Sales!$E$%d:$E$%d,%s),"")' % (SL0, SL1, m), INT)
        bk.calc(sm, r, 5, '=IFERROR(INDEX(Sales!$F$%d:$F$%d,%s),"")' % (SL0, SL1, m), MONEY)
        bk.calc(sm, r, 6, '=IFERROR(INDEX(Sales!$G$%d:$G$%d,%s),"")' % (SL0, SL1, m), MONEY)
        bk.calc(sm, r, 7, '=IFERROR(INDEX(Sales!$H$%d:$H$%d,%s),"")' % (SL0, SL1, m), MONEY)
    t = 8 + NL + 2
    sm.cell(t - 1, 2, '=IF(MAX(Sales!$J$%d:$J$%d)>%d,"NOTE: more than %d sales lines in this period - totals below include all of them.","")' % (SL0, SL1, NL, NL)).font = Font(name=FONT, size=9, bold=True, color='B91C1C')
    rows = [('Sales in period', '=IFERROR(INDEX(Settlement!$D$%d:$D$%d,MATCH($C$4,Settlement!$B$%d:$B$%d,0)),0)' % (ST0, ST0 + NS - 1, ST0, ST0 + NS - 1), MONEY),
            ('Less shop commission', '=IFERROR(INDEX(Settlement!$F$%d:$F$%d,MATCH($C$4,Settlement!$B$%d:$B$%d,0)),0)' % (ST0, ST0 + NS - 1, ST0, ST0 + NS - 1), MONEY),
            ('Less deductions', '=IFERROR(N(INDEX(Settlement!$H$%d:$H$%d,MATCH($C$4,Settlement!$B$%d:$B$%d,0))),0)' % (ST0, ST0 + NS - 1, ST0, ST0 + NS - 1), MONEY),
            ('NET PAYOUT TO SUPPLIER', '=F%d-F%d-F%d' % (t, t + 1, t + 2), MONEY),
            ('Unsold goods returned in period (units)', '=SUMIFS(Returns!$E$%d:$E$%d,Returns!$C$%d:$C$%d,$C$4,Returns!$B$%d:$B$%d,">="&Settlement!$C$4,Returns!$B$%d:$B$%d,"<="&Settlement!$C$5)' % (RT0, RT1, RT0, RT1, RT0, RT1, RT0, RT1), INT),
            ('Units still on our shelf', '=IFERROR(INDEX(Settlement!$N$%d:$N$%d,MATCH($C$4,Settlement!$B$%d:$B$%d,0)),0)' % (ST0, ST0 + NS - 1, ST0, ST0 + NS - 1), INT)]
    for i, (lab, fx, fmt) in enumerate(rows):
        bk.label(sm, t + i, 2, lab, bold=(i == 3)); sm.merge_cells(start_row=t + i, start_column=2, end_row=t + i, end_column=5)
        bk.calc(sm, t + i, 6, fx, fmt, bold=(i == 3))
    sm.cell(t + 7, 2, 'Prepared from the shop\'s own records. Sample figures only until you replace the sample data.').font = NOTE
    sm.print_area = 'A1:G%d' % (t + 7)
    # ----- expected values
    def sup_sales(n, lo=PFROM, hi=PTO): return sum(q * p for dd, s, i, q, p in SALES if s == n and lo <= dd <= hi)
    def comm(n): return dict((s[0], s[2]) for s in SUP)[n]
    bk.check('Settlement', 'C4', (PFROM - D(1899, 12, 30)).days)
    for i, s in enumerate(SUP):
        n = s[0]; r = ST0 + i; sal = sup_sales(n); cm = round(sum(round(q * p * s[2], 2) for dd, ss, it, q, p in SALES if ss == n and PFROM <= dd <= PTO), 2)
        bk.check('Settlement', 'D%d' % r, sal); bk.check('Settlement', 'F%d' % r, cm); bk.check('Settlement', 'G%d' % r, sal - cm); bk.check('Settlement', 'I%d' % r, sal - cm - DED.get(n, 0))
        deliv = sum(q for dd, ss, it, q, p in DELIV if ss == n); sold = sum(q for dd, ss, it, q, p in SALES if ss == n); ret = sum(q for dd, ss, it, q in RETS if ss == n)
        bk.check('Settlement', 'K%d' % r, deliv); bk.check('Settlement', 'L%d' % r, sold); bk.check('Settlement', 'M%d' % r, ret); bk.check('Settlement', 'N%d' % r, deliv - sold - ret)
    tot = sum(sup_sales(s[0]) for s in SUP); bk.check('Settlement', 'D%d' % tr, tot)
    bk.check('Settlement', 'E%d' % tr, sum(q for dd, s, i, q, p in SALES if PFROM <= dd <= PTO))
    # statement for SEL
    ls = [(dd, it, q, p) for dd, s, it, q, p in SALES if s == SEL and PFROM <= dd <= PTO]
    bk.check('Statement', 'C9', ls[0][1]); bk.check('Statement', 'D9', ls[0][2]); bk.check('Statement', 'F9', ls[0][2] * ls[0][3]); bk.check('Statement', 'C%d' % (8 + len(ls)), ls[-1][1]); bk.check('Statement', 'C%d' % (9 + len(ls)), None)
    scm = round(sum(round(q * p * comm(SEL), 2) for dd, it, q, p in ls), 2); ssal = sum(q * p for dd, it, q, p in ls)
    bk.check('Statement', 'F%d' % t, ssal); bk.check('Statement', 'F%d' % (t + 1), scm); bk.check('Statement', 'F%d' % (t + 3), ssal - scm - DED.get(SEL, 0))
    bk.check('Statement', 'F%d' % (t + 4), sum(q for dd, s, i, q in RETS if s == SEL)); bk.check('Statement', 'F%d' % (t + 5), sum(q for dd, s, i, q, p in DELIV if s == SEL) - sum(q for dd, s, i, q, p in SALES if s == SEL) - sum(q for dd, s, i, q in RETS if s == SEL))
    p = bk.save(OUT); META.append(dict(id='ConsignmentLedger', file=p, checks=bk.checks, na_ok=[]))

# ====================== C14 Seasonal Range and Margin Planner ======================
CATS = ['Fresh produce', 'Eggs and dairy', 'Meat', 'Preserves and pantry', 'Baked', 'Gifts and crafts']
SUPS = ['Orchard Row', 'Hollow Hill Eggs', 'Ridge Meadow Lamb', 'Birch Lane Preserves', 'Corner Bakehouse', 'Willow Crafts']
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
def mm(*rng):
    s = set()
    for a in rng:
        if isinstance(a, tuple): s.update(range(a[0], a[1] + 1))
        else: s.add(a)
    return s
ITEMS = [  # item, category, supplier, cost, price, months(1-12)
    ('Strawberries', 'Fresh produce', 'Orchard Row', 3.20, 5.50, mm((6, 7))), ('Apples', 'Fresh produce', 'Orchard Row', 1.40, 2.60, mm((8, 12), 1)),
    ('Plums', 'Fresh produce', 'Orchard Row', 2.00, 3.80, mm((8, 9))), ('Winter squash', 'Fresh produce', 'Orchard Row', 1.10, 2.40, mm((9, 12), 1, 2)),
    ('Salad leaves', 'Fresh produce', 'Orchard Row', 1.20, 2.90, mm((4, 10))),
    ('Eggs, dozen', 'Eggs and dairy', 'Hollow Hill Eggs', 3.00, 5.00, mm((1, 12))), ('Duck eggs, half dozen', 'Eggs and dairy', 'Hollow Hill Eggs', 3.20, 5.50, mm((3, 8))),
    ('Soft cheese', 'Eggs and dairy', 'Hollow Hill Eggs', 3.40, 6.50, mm((4, 10))),
    ('Lamb chops pack', 'Meat', 'Ridge Meadow Lamb', 9.00, 14.00, mm((6, 11))), ('Mince 500g', 'Meat', 'Ridge Meadow Lamb', 5.00, 8.00, mm((6, 12), 1)),
    ('Sausages pack', 'Meat', 'Ridge Meadow Lamb', 3.80, 6.50, mm((1, 12))),
    ('Strawberry jam', 'Preserves and pantry', 'Birch Lane Preserves', 2.60, 7.50, mm((1, 12))), ('Piccalilli', 'Preserves and pantry', 'Birch Lane Preserves', 2.10, 6.00, mm((1, 12))),
    ('Apple chutney', 'Preserves and pantry', 'Birch Lane Preserves', 2.30, 6.50, mm((9, 12), 1, 2)), ('Honey', 'Preserves and pantry', 'Birch Lane Preserves', 4.00, 8.50, mm((7, 12))),
    ('Sourdough loaf', 'Baked', 'Corner Bakehouse', 1.80, 4.50, mm((1, 12))), ('Fruit pie', 'Baked', 'Corner Bakehouse', 3.40, 8.00, mm((5, 12))),
    ('Christmas cake', 'Baked', 'Corner Bakehouse', 6.50, 16.00, mm(11, 12)),
    ('Beeswax candle', 'Gifts and crafts', 'Willow Crafts', 5.50, 12.00, mm((9, 12))), ('Wool mittens', 'Gifts and crafts', 'Willow Crafts', 13.00, 28.00, mm((10, 12), 1, 2)),
    ('Wreath', 'Gifts and crafts', 'Willow Crafts', 9.00, 22.00, mm(12)),
]
NMIN = 2
IDEAS = [  # idea, category, cost, price, months
    ('Winter soup jars', 'Preserves and pantry', 2.20, 6.00, mm((11, 12), (1, 3))), ('Frozen lamb cuts', 'Meat', 8.00, 12.50, mm((1, 5))),
    ('Dried herb bundles', 'Gifts and crafts', 1.50, 4.50, mm((1, 5))), ('Frozen berry packs', 'Fresh produce', 2.60, 5.00, mm((1, 5))),
]
def c14():
    bk = Book('SeasonalPlanner', 'Seasonal Range and Margin Planner', '#3f6b2a', 24, 'See the months your shelves go thin, and what each item earns.')
    bk.start('A planning workbook for farm shops whose range follows the seasons. List every item with its cost, price and the months it is on the shelf. The workbook shows margin per item, how many items you have in each category each month, which months fall below your minimum (the gaps), and which supplier covers which months, so you can plan value-added goods to fill the winter gap.',
      ['Setup tab: set the minimum number of items you want in each category every month. Edit the category and supplier names if yours differ.',
       'Items tab: one row per item with category, supplier, cost, price, and a Y under every month it is available. Margin $ and margin % fill themselves.',
       'Gaps tab: a category by month grid of item counts. Red cells are below your minimum; the right-hand column counts the gap months for each category.',
       'Coverage tab: items and active suppliers per month, plus the average margin of what is on the shelf that month.',
       'Plan tab: see how many items you are short by, then list value-added ideas (cost, price, months) and see how many gap months each would fill.',
       'Delete the sample rows and type your own. Sample items, costs and prices are made-up illustrations.'],
      ['"Available" means you can sell it that month, whether fresh, stored or preserved. Mark Y for each month. Leave blank if not on the shelf.',
       'Margin % here is (price - cost) / price. Cost is what you pay the supplier or your cost to make it; it does not include labor, rent or shrink.',
       'The planner counts items, not volume: a month with the minimum number of items can still have thin stock. Use it to spot gaps, then use your own sales data to decide quantities.'])
    ws = bk.sheet('Setup'); ws.column_dimensions['A'].width = 3
    bk.banner(ws, 'Setup', 'Minimum range per month, category names and supplier names.', 2)
    bk.label(ws, 5, 2, 'Minimum items per category every month', bold=True); bk.inp(ws, 5, 3, NMIN, '0')
    ws.column_dimensions['B'].width = 44; ws.column_dimensions['C'].width = 28; ws.column_dimensions['E'].width = 28
    bk.head(ws, 7, 2, ['Categories (6)']); bk.head(ws, 7, 5, ['Suppliers (up to 12)'])
    for i in range(6): bk.inp(ws, 8 + i, 2, CATS[i])
    for i in range(12): bk.inp(ws, 8 + i, 5, SUPS[i] if i < len(SUPS) else None)
    it = bk.sheet('Items'); it.column_dimensions['A'].width = 3
    bk.banner(it, 'Items', 'One row per item. Put Y in every month it is on the shelf.', 2)
    I0, I1 = 6, 65
    rows = [[n, c, s, co, pr] + ['Y' if m in mset else None for m in range(1, 13)] for n, c, s, co, pr, mset in ITEMS]
    bk.table(it, 5, 2, ['Item', 'Category', 'Supplier', 'Cost', 'Price', 'Margin $', 'Margin %'] + MON + ['Months available'], [r[:5] for r in rows], widths=[26, 22, 22, 9, 9, 10, 10] + [5] * 12 + [11],
             fmts={3: MONEY, 4: MONEY, 5: MONEY, 6: '0.0%'},
             formulas={5: '=IF(OR(E{r}="",F{r}=""),"",F{r}-E{r})', 6: '=IF(OR(F{r}="",F{r}=0),"",G{r}/F{r})', 19: '=IF(B{r}="","",COUNTIF(I{r}:T{r},"Y"))'},
             extra=I1 - I0 + 1 - len(ITEMS), validations={1: '=Setup!$B$8:$B$13', 2: '=Setup!$E$8:$E$19'})
    for k, r_ in enumerate(rows):
        for m in range(12):
            c = it.cell(I0 + k, 9 + m, r_[5 + m]); c.fill = fill('FFF4C2'); c.border = BOX; c.alignment = Alignment(horizontal='center')
    for r in range(I0, I1 + 1):
        for m in range(12):
            c = it.cell(r, 9 + m); c.fill = fill('FFF4C2'); c.border = BOX; c.alignment = Alignment(horizontal='center'); c.font = Font(name=FONT, size=10, bold=True, color='3F6B2A')
    dvY = DataValidation(type='list', formula1='"Y"', allow_blank=True); it.add_data_validation(dvY); dvY.add('I%d:T%d' % (I0, I1))
    it.conditional_formatting.add('I%d:T%d' % (I0, I1), CellIsRule(operator='equal', formula=['"Y"'], fill=fill('BBF7D0')))
    IR = lambda col: 'Items!$%s$%d:$%s$%d' % (col, I0, col, I1)
    # Gaps
    gp = bk.sheet('Gaps', tab='EF4444'); gp.column_dimensions['A'].width = 3; gp.column_dimensions['B'].width = 26
    bk.banner(gp, 'Gaps', 'Items on the shelf per category per month. Red = below your minimum.', 2)
    G0 = 7
    bk.head(gp, G0 - 1, 2, ['Category'] + MON + ['Gap months'], [26] + [7] * 12 + [12])
    for i in range(6):
        r = G0 + i; bk.calc(gp, r, 2, '=Setup!B%d' % (8 + i), bold=True)
        for m in range(12):
            col = CL(9 + m)
            x = bk.calc(gp, r, 3 + m, '=COUNTIFS(%s,$B%d,Items!%s$%d:%s$%d,"Y")' % (IR('C'), r, col, I0, col, I1), '0'); x.alignment = Alignment(horizontal='center')
        bk.calc(gp, r, 15, '=COUNTIF(C%d:N%d,"<"&Setup!$C$5)' % (r, r), '0', bold=True)
    gp.conditional_formatting.add('C%d:N%d' % (G0, G0 + 5), FormulaRule(formula=['C%d<Setup!$C$5' % G0], fill=fill('FECACA'), font=Font(color='B91C1C', bold=True)))
    bk.label(gp, G0 + 6, 2, 'Total gap months', bold=True); bk.calc(gp, G0 + 6, 15, '=SUM(O%d:O%d)' % (G0, G0 + 5), '0', bold=True)
    bk.label(gp, G0 + 7, 2, 'Categories below minimum', bold=True)
    for m in range(12): bk.calc(gp, G0 + 7, 3 + m, '=COUNTIF(%s%d:%s%d,"<"&Setup!$C$5)' % (CL(3 + m), G0, CL(3 + m), G0 + 5), '0')
    gp.cell(G0 + 9, 2, 'Reading it: a month with a red cell is a month a customer could find an empty category. Fill the thinnest months first (see Plan).').font = NOTE
    # Coverage
    cv = bk.sheet('Coverage', tab='0EA5E9'); cv.column_dimensions['A'].width = 3; cv.column_dimensions['B'].width = 38
    bk.banner(cv, 'Coverage', 'Items, suppliers and margin by month.', 2)
    bk.head(cv, 5, 2, ['Month'] + MON, [38] + [8] * 12)
    bk.label(cv, 6, 2, 'Items on the shelf', bold=True)
    for m in range(12): bk.calc(cv, 6, 3 + m, '=COUNTIF(Items!%s$%d:%s$%d,"Y")' % (CL(9 + m), I0, CL(9 + m), I1), '0')
    bk.label(cv, 7, 2, 'Average margin % of items on the shelf (by price)', bold=True)
    for m in range(12):
        col = CL(9 + m)
        bk.calc(cv, 7, 3 + m, '=IFERROR(SUMIFS(Items!$G$%d:$G$%d,Items!%s$%d:%s$%d,"Y")/SUMIFS(Items!$F$%d:$F$%d,Items!%s$%d:%s$%d,"Y"),"")' % (I0, I1, col, I0, col, I1, I0, I1, col, I0, col, I1), '0.0%')
    bk.head(cv, 9, 2, ['Supplier (items on the shelf per month)'] + MON, None)
    for i in range(12):
        r = 10 + i; bk.calc(cv, r, 2, '=IF(Setup!E%d="","",Setup!E%d)' % (8 + i, 8 + i))
        for m in range(12):
            col = CL(9 + m)
            x = bk.calc(cv, r, 3 + m, '=IF($B%d="","",COUNTIFS(%s,$B%d,Items!%s$%d:%s$%d,"Y"))' % (r, IR('D'), r, col, I0, col, I1), '0'); x.alignment = Alignment(horizontal='center')
    bk.label(cv, 22, 2, 'Suppliers active this month', bold=True)
    for m in range(12): bk.calc(cv, 22, 3 + m, '=COUNTIF(%s10:%s21,">0")' % (CL(3 + m), CL(3 + m)), '0', bold=True)
    cv.conditional_formatting.add('C10:N21', CellIsRule(operator='equal', formula=['0'], fill=fill('FEE2E2')))
    # Plan
    pl = bk.sheet('Plan', tab='F59E0B'); pl.column_dimensions['A'].width = 3; pl.column_dimensions['B'].width = 26
    bk.banner(pl, 'Plan', 'How many items you are short by, and what your ideas would fill.', 2)
    bk.head(pl, 5, 2, ['Items short (to reach the minimum)'] + MON + ['Total short'], [26] + [7] * 12 + [12])
    for i in range(6):
        r = 6 + i; bk.calc(pl, r, 2, '=Setup!B%d' % (8 + i), bold=True)
        for m in range(12):
            x = bk.calc(pl, r, 3 + m, '=MAX(0,Setup!$C$5-Gaps!%s%d)' % (CL(3 + m), G0 + i), '0'); x.alignment = Alignment(horizontal='center')
        bk.calc(pl, r, 15, '=SUM(C%d:N%d)' % (r, r), '0', bold=True)
    pl.conditional_formatting.add('C6:N11', CellIsRule(operator='greaterThan', formula=['0'], fill=fill('FEE2E2'), font=Font(color='B91C1C', bold=True)))
    bk.label(pl, 12, 2, 'Total items short', bold=True); bk.calc(pl, 12, 15, '=SUM(O6:O11)', '0', bold=True)
    bk.head(pl, 15, 2, ['Value-added idea', 'Category', 'Cost', 'Price', 'Margin %'] + MON + ['Gap months it fills'], [26, 22, 9, 9, 10] + [5] * 12 + [14])
    PL0 = 16
    for i in range(12):
        r = PL0 + i; idea = IDEAS[i] if i < len(IDEAS) else (None, None, None, None, set())
        for j, v in enumerate(idea[:4]): bk.inp(pl, r, 2 + j, v, MONEY if j in (2, 3) else None)
        bk.calc(pl, r, 6, '=IF(OR(E%d="",E%d=0),"",(E%d-D%d)/E%d)' % (r, r, r, r, r), '0.0%')
        for m in range(12):
            c = bk.inp(pl, r, 7 + m, 'Y' if (m + 1) in idea[4] else None); c.alignment = Alignment(horizontal='center')
        bk.calc(pl, r, 19, '=IF(C%d="","",SUMPRODUCT((G%d:R%d="Y")*(INDEX($C$6:$N$11,MATCH(C%d,$B$6:$B$11,0),0)>0)))' % (r, r, r, r), '0', bold=True)
    dvc = DataValidation(type='list', formula1='=Setup!$B$8:$B$13', allow_blank=True); pl.add_data_validation(dvc); dvc.add('C%d:C%d' % (PL0, PL0 + 11))
    dvY2 = DataValidation(type='list', formula1='"Y"', allow_blank=True); pl.add_data_validation(dvY2); dvY2.add('G%d:R%d' % (PL0, PL0 + 11))
    pl.cell(PL0 + 13, 2, 'Gap months it fills = months you mark Y that are currently short in that idea\'s category. It does not check that the idea would be a strong seller; use your own sales data for that.').font = NOTE
    # checks
    counts = {c: [sum(1 for n, cc, s, co, pr, ms in ITEMS if cc == c and m in ms) for m in range(1, 13)] for c in CATS}
    for i, c in enumerate(CATS):
        bk.check('Gaps', 'O%d' % (G0 + i), sum(1 for v in counts[c] if v < NMIN))
        bk.check('Plan', 'O%d' % (6 + i), sum(max(0, NMIN - v) for v in counts[c]))
    bk.check('Gaps', 'C%d' % G0, counts['Fresh produce'][0]); bk.check('Gaps', 'H%d' % G0, counts['Fresh produce'][5]); bk.check('Gaps', 'C%d' % (G0 + 5), counts['Gifts and crafts'][0]); bk.check('Gaps', 'N%d' % (G0 + 5), counts['Gifts and crafts'][11])
    bk.check('Gaps', 'O%d' % (G0 + 6), sum(1 for c in CATS for v in counts[c] if v < NMIN)); bk.check('Plan', 'O12', sum(max(0, NMIN - v) for c in CATS for v in counts[c]))
    bk.check('Items', 'G6', 5.50 - 3.20); bk.check('Items', 'H6', (5.50 - 3.20) / 5.50); bk.check('Items', 'U6', 2)
    for m in (0, 6, 11):
        on = [(co, pr) for n, c, s, co, pr, ms in ITEMS if (m + 1) in ms]
        bk.check('Coverage', '%s6' % CL(3 + m), len(on)); bk.check('Coverage', '%s7' % CL(3 + m), sum(pr - co for co, pr in on) / sum(pr for co, pr in on))
        bk.check('Coverage', '%s22' % CL(3 + m), len(set(s for n, c, s, co, pr, ms in ITEMS if (m + 1) in ms)))
    # supplier Willow Crafts (row 10+5=15) in Dec = 3 items (candle, mittens, wreath)
    bk.check('Coverage', 'N15', 3); bk.check('Coverage', 'C15', 1)
    for i, (idea, cat, co, pr, ms) in enumerate(IDEAS):
        short = [m for m in ms if counts[cat][m - 1] < NMIN]
        bk.check('Plan', 'S%d' % (PL0 + i), len(short)); bk.check('Plan', 'F%d' % (PL0 + i), (pr - co) / pr)
    p = bk.save(OUT); META.append(dict(id='SeasonalPlanner', file=p, checks=bk.checks, na_ok=[]))

c11(); c14()
json.dump(META, open('meta.json', 'w'))
print('built', [m['id'] for m in META])
