# Lane C 2026-12-06 build1: C01 CommissionChase. usage: python3 lanec1.py <outdir>
import sys, os, json, datetime, random
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date; META = []; rnd = random.Random(1206)
bk = Book('CommissionChase', 'CommissionChase', '#e8590c', 24, 'Expected vs received commission per booking, with an overdue chase list.')
bk.start('Track every booking you expect commission on: the supplier, the travel dates, the booking value, the commission rate and your share after the host agency split. CommissionChase works out the expected pay date from each supplier\'s typical payment time, shows what is outstanding, short-paid or overdue, and builds a chase list you can work through.',
  ['Settings tab: set the "as of" date (type =TODAY() to track live) and the default payment days for suppliers that are not in your table.',
   'Suppliers tab: list your suppliers and how many days after travel ends they usually pay you (the examples are placeholders: use your own experience or the supplier\'s published terms).',
   'Bookings tab: one row per booking (yellow): reference, client, supplier, travel dates, booking value, commission %, your share of the commission after the host split, and status. When commission arrives, type the date and amount received.',
   'Read expected commission, expected pay date, outstanding amount and the chase flag on each row. The Chase tab lists everything overdue; the Summary tab shows totals by supplier and by month.',
   'Delete the sample rows (select the yellow cells and press Delete) before entering your own.'],
  ['Expected pay date = travel end date + the supplier\'s typical payment days. Overdue = the as-of date is after the expected pay date and money is still outstanding. Some suppliers pay on different triggers (final payment, travel start, travel end): adjust the days to match each supplier\'s terms.',
   'Your expected share = booking value x commission % x your split %. Check your host agency or supplier agreement for the real split and for how cancellations and refunds affect commission.',
   'Public industry reports describe commission payment delays of weeks or months, and an industry association has published a list of suppliers that pay within 30 days; 30 is used here only as an editable example.',
   'Sample bookings, suppliers and numbers are made up. This is a tracking template, not accounting or tax advice.'])
st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 50; st.column_dimensions['C'].width = 16
bk.banner(st, 'Settings', 'Yellow = your inputs.', 2)
bk.label(st, 6, 2, 'As-of date (type =TODAY() to track live)', bold=False); bk.inp(st, 6, 3, D(2026, 12, 1), 'yyyy-mm-dd')
bk.label(st, 7, 2, 'Default payment days after travel end (suppliers not in the table)', bold=False); bk.inp(st, 7, 3, 30, '0')
bk.label(st, 8, 2, 'Summary year', bold=False); bk.inp(st, 8, 3, 2026, '0')
ASOF, DEFD, YR = 'Settings!$C$6', 'Settings!$C$7', 'Settings!$C$8'
sup = [['Cruise line (example)', 30], ['Tour operator (example)', 45], ['Hotel chain (example)', 60], ['Resort group (example)', 30], ['Rail and transfers (example)', 21], ['Destination service (example)', 45]]
ss = bk.sheet('Suppliers'); bk.banner(ss, 'Suppliers', 'Typical days after travel END until the supplier pays you (examples: use your own).', 1)
bk.table(ss, 5, 1, ['Supplier', 'Typical payment days'], sup, [34, 20], {1: '0'}, extra=20, freeze=False)
SUP, SUPD = 'Suppliers!$A$6:$A$30', 'Suppliers!$B$6:$B$30'
clients = ['Rivera', 'Okafor', 'Lindqvist', 'Haddad', 'Tanaka', 'Morgan', 'Petrov', 'Nguyen', 'Alvarez', 'Whitfield']
rows = []; st_ = ['Booked', 'Travelled', 'Commission paid', 'Cancelled']
for i in range(25):
    s = sup[i % len(sup)]; trav_end = D(2026, 4, 5) + datetime.timedelta(days=i * 11); trav_start = trav_end - datetime.timedelta(days=rnd.choice([5, 7, 10, 14])); val = rnd.choice([2400, 3800, 5200, 7600, 9800, 12500]); pct = rnd.choice([0.10, 0.12, 0.15, 0.08])
    split = rnd.choice([0.7, 0.8, 0.9]); share = val * pct * split; paydate = trav_end + datetime.timedelta(days=s[1])
    if i == 5: row = ['B%03d' % (i + 1), clients[i % 10] + ' family', s[0], trav_start, trav_end, val, pct, split, 'Cancelled', None, None]
    elif paydate < D(2026, 11, 1) and i % 3 != 0: rec = round(share, 2); row = ['B%03d' % (i + 1), clients[i % 10] + ' family', s[0], trav_start, trav_end, val, pct, split, 'Commission paid', paydate + datetime.timedelta(days=rnd.randint(-3, 20)), rec]
    elif i in (7, 13): row = ['B%03d' % (i + 1), clients[i % 10] + ' family', s[0], trav_start, trav_end, val, pct, split, 'Travelled', trav_end + datetime.timedelta(days=s[1] + 5), round(share * 0.6, 2)]  # short paid
    elif trav_end < D(2026, 12, 1): row = ['B%03d' % (i + 1), clients[i % 10] + ' family', s[0], trav_start, trav_end, val, pct, split, 'Travelled', None, None]
    else: row = ['B%03d' % (i + 1), clients[i % 10] + ' family', s[0], trav_start, trav_end, val, pct, split, 'Booked', None, None]
    rows.append(row)
bs = bk.sheet('Bookings'); bk.banner(bs, 'Bookings', 'One row per booking. Yellow = you type. Grey = calculated.', 1)
hd = ['Booking ref', 'Client', 'Supplier', 'Travel start', 'Travel end', 'Booking value', 'Commission %', 'Your share after host split %', 'Status', 'Date commission received', 'Amount received', 'Expected commission (gross)', 'Your expected share', 'Payment days', 'Expected pay date', 'Outstanding', 'Days overdue', 'Chase status', 'Days to pay', 'Chase #']
F = {11: '=IF(A{r}="","",F{r}*G{r})', 12: '=IF(A{r}="","",L{r}*H{r})', 13: '=IF(A{r}="","",IFERROR(INDEX(%s,MATCH(C{r},%s,0)),%s))' % (SUPD, SUP, DEFD), 14: '=IF(OR(A{r}="",E{r}=""),"",E{r}+N{r})',
     15: '=IF(A{r}="","",IF(I{r}="Cancelled",0,MAX(0,ROUND(M{r}-K{r},2))))', 16: '=IF(A{r}="","",IF(AND(P{r}>0,ISNUMBER(O{r}),%s>O{r}),%s-O{r},0))' % (ASOF, ASOF),
     17: '=IF(A{r}="","",IF(I{r}="Cancelled","cancelled",IF(P{r}<=0,"paid",IF(Q{r}>0,IF(K{r}>0,"SHORT PAID: CHASE","CHASE"),IF(K{r}>0,"short paid, not due yet","waiting")))))',
     18: '=IF(OR(J{r}="",E{r}=""),"",J{r}-E{r})', 19: '=IF(A{r}="","",IF(Q{r}>0,COUNTIF($Q$6:Q{r},">0"),""))'}
fm = {3: 'yyyy-mm-dd', 4: 'yyyy-mm-dd', 5: MONEY0, 6: PCT, 7: '0%', 9: 'yyyy-mm-dd', 10: MONEY, 11: MONEY, 12: MONEY, 13: '0', 14: 'yyyy-mm-dd', 15: MONEY, 16: '0', 18: '0'}
bk.table(bs, 5, 1, hd, rows, [10, 18, 26, 12, 12, 11, 11, 13, 15, 13, 12, 13, 13, 9, 13, 12, 9, 22, 8, 8], fm, F, extra=200 - len(rows), validations={2: SUP, 8: st_})
bs.row_dimensions[5].height = 52
bk.cf_formula(bs, 'A6:T205', 'LEFT($R6,5)="CHASE"'); bk.cf_formula(bs, 'A6:T205', 'LEFT($R6,5)="SHORT"'); bk.cf_formula(bs, 'A6:T205', '$R6="paid"', color='DCFCE7', font='166534')
ch = bk.sheet('Chase', tab='F59E0B'); bk.banner(ch, 'Chase list', 'Everything overdue and unpaid or short paid, in booking order (up to 40).', 2); ch.column_dimensions['A'].width = 3
BR = lambda c: 'Bookings!$%s$6:$%s$205' % (c, c)
bk.head(ch, 5, 2, ['Booking ref', 'Client', 'Supplier', 'Travel end', 'Expected pay date', 'Days overdue', 'Outstanding', 'Received so far', 'Status'], [12, 20, 28, 12, 14, 10, 13, 13, 22])
for k in range(40):
    r = 6 + k; mt = 'MATCH(%d,%s,0)' % (k + 1, BR('T'))
    for j, (c, fmt) in enumerate([('A', None), ('B', None), ('C', None), ('E', 'yyyy-mm-dd'), ('O', 'yyyy-mm-dd'), ('Q', '0'), ('P', MONEY), ('K', MONEY), ('R', None)]):
        bk.calc(ch, r, 2 + j, '=IFERROR(INDEX(%s,%s),"")' % (BR(c), mt), fmt)
sm = bk.sheet('Summary', tab='F59E0B'); bk.banner(sm, 'Summary', 'Expected vs received, by supplier and by month.', 2); sm.column_dimensions['A'].width = 3
for c in 'BCDEFGHIJ': sm.column_dimensions[c].width = 16
sm.column_dimensions['B'].width = 30
kp = [('Bookings logged', 'COUNTA(%s)' % BR('A'), INT), ('Your expected commission (all)', 'SUM(%s)' % BR('M'), MONEY0), ('Received so far', 'SUM(%s)' % BR('K'), MONEY0), ('Outstanding', 'SUM(%s)' % BR('P'), MONEY0), ('Overdue amount', 'SUMIFS(%s,%s,">0")' % (BR('P'), BR('Q')), MONEY0), ('Bookings to chase', 'COUNTIF(%s,">0")' % BR('Q'), INT)]
for i, (lab, fx, fmt) in enumerate(kp): bk.kpi(sm, 5 + 3 * (i // 3), 2 + 2 * (i % 3) if i % 3 else 2, lab, '=' + fx, fmt, span=2) if False else None
for i, (lab, fx, fmt) in enumerate(kp): bk.kpi(sm, 5 + 3 * (i // 3), 2 + 2 * (i % 3), lab, '=' + fx, fmt, span=2)
r0 = 13; bk.label(sm, r0 - 1, 2, 'By supplier', size=13, color=bk.accent)
bk.head(sm, r0, 2, ['Supplier', 'Bookings', 'Your expected share', 'Received', 'Outstanding', 'Overdue', 'Avg days from travel end to payment'])
for k in range(25):
    r = r0 + 1 + k; s = 'Suppliers!$A$%d' % (6 + k)
    vals = ['=IF(%s="","",%s)' % (s, s), '=IF($B%d="","",COUNTIF(%s,$B%d))' % (r, BR('C'), r), '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, BR('M'), BR('C'), r), '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, BR('K'), BR('C'), r),
            '=IF($B%d="","",SUMIFS(%s,%s,$B%d))' % (r, BR('P'), BR('C'), r), '=IF($B%d="","",SUMIFS(%s,%s,$B%d,%s,">0"))' % (r, BR('P'), BR('C'), r, BR('Q')), '=IF($B%d="","",IFERROR(AVERAGEIFS(%s,%s,$B%d),"no payments yet"))' % (r, BR('S'), BR('C'), r)]
    for j, v in enumerate(vals): bk.calc(sm, r, 2 + j, v, [None, INT, MONEY, MONEY, MONEY, MONEY, '0'][j])
r1 = r0 + 28; bk.label(sm, r1 - 1, 2, 'By month of expected payment (summary year on the Settings tab)', size=13, color=bk.accent)
bk.head(sm, r1, 2, ['Month', 'Expected to arrive', 'Received in the month'])
for m in range(1, 13):
    r = r1 + m; bk.calc(sm, r, 2, '=DATE(%s,%d,1)' % (YR, m), 'mmm yyyy')
    bk.calc(sm, r, 3, '=SUMIFS(%s,%s,">="&B%d,%s,"<"&EDATE(B%d,1),%s,"<>Cancelled")' % (BR('M'), BR('O'), r, BR('O'), r, BR('I')), MONEY)
    bk.calc(sm, r, 4, '=SUMIFS(%s,%s,">="&B%d,%s,"<"&EDATE(B%d,1))' % (BR('K'), BR('J'), r, BR('J'), r), MONEY)
# ---- checks (python)
asof = D(2026, 12, 1); pd = {s[0]: s[1] for s in sup}
def calc(r):
    val, pct, split = r[5], r[6], r[7]; gross = val * pct; share = gross * split; payd = r[4] + datetime.timedelta(days=pd[r[2]]); rec = r[10] or 0
    out = 0 if r[8] == 'Cancelled' else max(0, round(share - rec, 2)); over = (asof - payd).days if (out > 0 and asof > payd) else 0
    return gross, share, payd, out, over
tot_share = 0; tot_rec = 0; tot_out = 0; over_amt = 0; n_over = 0
for i, r in enumerate(rows):
    g, sh, pdte, out, over = calc(r); rr = 6 + i
    tot_share += sh; tot_rec += (r[10] or 0); tot_out += out
    if over > 0: over_amt += out; n_over += 1
    if i < 12 or over > 0: bk.check('Bookings', 'L%d' % rr, g, 0.001); bk.check('Bookings', 'M%d' % rr, sh, 0.001); bk.check('Bookings', 'P%d' % rr, out, 0.001); bk.check('Bookings', 'Q%d' % rr, over)
bk.check('Summary', 'B6', len(rows)); bk.check('Summary', 'D6', tot_share, 0.001); bk.check('Summary', 'F6', tot_rec, 0.001); bk.check('Summary', 'B9', tot_out, 0.001); bk.check('Summary', 'D9', over_amt, 0.001); bk.check('Summary', 'F9', n_over)
p = bk.save(OUT); META.append(dict(id='CommissionChase', file=p, checks=bk.checks, na_ok=[]))
json.dump(META, open('meta.json', 'w')); print('built; overdue', n_over, 'outstanding', round(tot_out, 2))
