"""Builds Load-Paperwork-and-Cash-Tracker.xlsx with the shared sheets framework (tools/sheets/xl.py).  Run: python3 build_xlsx.py"""
import os, sys, json, datetime as dtm
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '../../../../../../tools/sheets')))
from xl import *

OUT = os.path.abspath(os.path.join(HERE, '..'))
FILE = os.path.join(OUT, 'Load-Paperwork-and-Cash-Tracker.xlsx')
b = Book('load-paperwork-cash', 'Load Paperwork and Cash Tracker', '#0f766e', 24,
         'Rate con, BOL, POD, invoice, paid: see what is unbilled, what is overdue and what cash is due this week')
b.start('A workbook for small carriers and dispatchers who handle the paperwork for 1 to 10 trucks. List each load with its paperwork status (rate confirmation, bill of lading, proof of delivery), invoice date, payment terms and paid date. It shows which delivered loads are not invoiced yet and why, which invoices are past terms or 30, 45 and 60 days old, the cash you can expect each week, the fee if a load was factored, and how many days each broker really takes to pay.',
        ['On the Brokers sheet list the brokers or customers you work with.',
         'On the Settings sheet set the As-of date (clear it to use today\'s date), your factoring fee % and advance % if you factor (both are blank until you enter them), and the aging limits.',
         'On the Loads sheet enter one line per load: reference, truck, broker, dates, gross, Y or N for rate con, BOL and POD, invoice date, terms in days, whether it was factored, and the paid date and amount when paid. Grey columns fill themselves.',
         'Read the Dashboard: unbilled loads (and how many are held up by a missing POD), open invoices, past-terms and aged invoices, paid totals, and expected net cash by week. Read the Brokers sheet for each broker\'s average days to pay.'],
        ['The sample loads and brokers are fictional (marked SAMPLE) and the As-of date is set to a sample date so the dashboard makes sense: clear the As-of date cell on Settings to use today\'s date.',
         'Status rules: Paid if a paid date is entered; otherwise Invoiced if an invoice date is entered; otherwise In transit if there is no delivery date; otherwise Ready to invoice if POD is Y, or Missing POD if not.',
         'Due date = invoice date + terms. Days outstanding = as-of date - invoice date for unpaid invoices. Factoring fee = gross x your fee % for loads marked factored, net cash = gross - fee. Expected cash is placed in the week of the due date: it is a simple view that does not model a factor\'s advance timing.',
         'No fee or terms are assumed: the factoring fee % is blank until you enter your own. This is a record-keeping tool, not financial, legal or accounting advice.'])

NR = 60  # loads rows 6..65
BR = 16  # brokers rows 6..21
L0, L1 = 6, 6 + NR - 1
def LR(col): return 'Loads!$%s$%d:$%s$%d' % (col, L0, col, L1)

# ---------------- Settings
S = b.sheet('Settings', '6B7280'); b.banner(S, 'Settings', 'Yellow cells are yours. Sample values are examples', 2)
S.column_dimensions['A'].width = 3; S.column_dimensions['B'].width = 52; S.column_dimensions['C'].width = 18; S.column_dimensions['D'].width = 66
ASOF = dtm.date(2026, 6, 30)
def srow(r, lab, v, fmt, note, inp=True):
    b.label(S, r, 2, lab, bold=False); (b.inp if inp else b.calc)(S, r, 3, v, fmt); S.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
srow(5, 'As-of date (clear it to use today\'s date)', ASOF, DATE, 'Set to a sample date so the sample dashboard makes sense')
srow(6, 'Date used for all calculations', '=IF(C5="",TODAY(),C5)', DATE, '', inp=False)
srow(7, 'Factoring fee (% of gross), blank if you do not factor', None, PCT, 'Enter your factor\'s rate. Blank = 0')
srow(8, 'Advance rate (% of gross paid up front), optional', None, PCT, 'Only used for the advance figure on the Dashboard')
srow(9, 'Aging limit 1 (days since invoice)', 30, '0', '')
srow(10, 'Aging limit 2 (days since invoice)', 45, '0', '')
srow(11, 'Aging limit 3 (days since invoice)', 60, '0', '')

# ---------------- Brokers
BROK = ['Broker A (SAMPLE)', 'Broker B (SAMPLE)', 'Broker C (SAMPLE)', 'Broker D (SAMPLE)']
BK = b.sheet('Brokers'); b.banner(BK, 'Brokers', 'List brokers here; they feed the dropdown on the Loads sheet', 1)
def bf(col, expr): return expr
bfm = {1: '=IF(A{r}="","",COUNTIFS(%s,A{r}))' % LR('C'), 2: '=IF(A{r}="","",SUMIFS(%s,%s,A{r}))' % (LR('F'), LR('C')), 3: '=IF(A{r}="","",COUNTIFS(%s,A{r},%s,"Paid"))' % (LR('C'), LR('O')),
       4: '=IF(A{r}="","",IFERROR(AVERAGEIFS(%s,%s,A{r}),""))' % (LR('V'), LR('C')), 5: '=IF(A{r}="","",COUNTIFS(%s,A{r},%s,"Invoiced"))' % (LR('C'), LR('O')),
       6: '=IF(A{r}="","",SUMIFS(%s,%s,A{r},%s,"Invoiced"))' % (LR('F'), LR('C'), LR('O')), 7: '=IF(A{r}="","",COUNTIFS(%s,A{r},%s,">0"))' % (LR('C'), LR('S'))}
k0, k1 = b.table(BK, 5, 1, ['Broker or customer', 'Loads', 'Gross', 'Paid loads', 'Average days to pay (invoice to paid)', 'Open invoices', 'Open gross', 'Open invoices past terms'], [[x] for x in BROK], [30, 9, 14, 11, 20, 11, 14, 15],
                 {1: '0', 2: MONEY0, 3: '0', 4: '0.0', 5: '0', 6: MONEY0, 7: '0'}, bfm, extra=BR - len(BROK))
assert (k0, k1) == (6, 21)
BK.row_dimensions[5].height = 48

# ---------------- Loads
def d(m, dd): return dtm.date(2026, m, dd)
LOADS = [  # ref, truck, broker, pickup, delivery, gross, RC, BOL, POD, invoice, terms, factored, paid date, paid amt
    ['L-1001', 'Truck 1', BROK[0], d(4, 6), d(4, 8), 1800, 'Y', 'Y', 'Y', d(4, 9), 30, 'N', d(5, 7), 1800],
    ['L-1002', 'Truck 2', BROK[1], d(4, 10), d(4, 12), 2400, 'Y', 'Y', 'Y', d(4, 13), 30, 'Y', d(5, 20), 2400],
    ['L-1003', 'Truck 1', BROK[2], d(4, 20), d(4, 22), 1500, 'Y', 'Y', 'Y', d(4, 23), 30, 'N', None, None],
    ['L-1004', 'Truck 2', BROK[0], d(5, 2), d(5, 4), 2100, 'Y', 'Y', 'Y', d(5, 5), 30, 'N', d(6, 2), 2100],
    ['L-1005', 'Truck 1', BROK[1], d(5, 8), d(5, 10), 1950, 'Y', 'Y', 'Y', d(5, 11), 45, 'Y', None, None],
    ['L-1006', 'Truck 2', BROK[3], d(5, 12), d(5, 14), 2750, 'Y', 'Y', 'Y', d(5, 15), 30, 'N', None, None],
    ['L-1007', 'Truck 1', BROK[2], d(5, 18), d(5, 20), 1600, 'Y', 'Y', 'Y', d(5, 21), 30, 'N', d(6, 25), 1600],
    ['L-1008', 'Truck 2', BROK[0], d(5, 26), d(5, 28), 2300, 'Y', 'Y', 'Y', d(5, 29), 30, 'N', None, None],
    ['L-1009', 'Truck 1', BROK[3], d(6, 2), d(6, 4), 1850, 'Y', 'Y', 'Y', d(6, 5), 30, 'Y', None, None],
    ['L-1010', 'Truck 2', BROK[1], d(6, 8), d(6, 10), 2000, 'Y', 'Y', 'Y', d(6, 11), 30, 'N', None, None],
    ['L-1011', 'Truck 1', BROK[0], d(6, 12), d(6, 14), 1700, 'Y', 'Y', 'N', None, None, 'N', None, None],
    ['L-1012', 'Truck 2', BROK[2], d(6, 16), d(6, 18), 2200, 'Y', 'Y', 'Y', None, None, 'N', None, None],
    ['L-1013', 'Truck 1', BROK[3], d(6, 20), d(6, 22), 1400, 'Y', 'Y', 'Y', None, None, 'N', None, None],
    ['L-1014', 'Truck 2', BROK[1], d(6, 24), d(6, 26), 2600, 'Y', 'N', 'N', None, None, 'N', None, None],
    ['L-1015', 'Truck 1', BROK[2], d(6, 28), None, 1900, 'Y', 'N', 'N', None, None, 'N', None, None]]
H = ['Load ref', 'Truck', 'Broker', 'Pickup date', 'Delivery date', 'Gross', 'Rate con (Y/N)', 'BOL (Y/N)', 'POD (Y/N)', 'Invoice date', 'Terms (days)', 'Factored (Y/N)', 'Paid date', 'Paid amount',
     'Status', 'Paperwork', 'Due date', 'Days outstanding', 'Days past due', 'Factoring fee', 'Net cash expected', 'Days to pay', 'Expected cash week (Mon)']
lf = {14: '=IF(A{r}="","",IF(M{r}<>"","Paid",IF(J{r}<>"","Invoiced",IF(E{r}="","In transit",IF(I{r}="Y","Ready to invoice","Missing POD")))))',
      15: '=IF(A{r}="","",IF(AND(G{r}="Y",H{r}="Y",I{r}="Y"),"Complete",TRIM("Missing: "&IF(G{r}="Y","","rate con ")&IF(H{r}="Y","","BOL ")&IF(I{r}="Y","","POD"))))',
      16: '=IF(OR(A{r}="",J{r}="",K{r}=""),"",J{r}+K{r})', 17: '=IF(OR(A{r}="",J{r}="",M{r}<>""),"",Settings!$C$6-J{r})', 18: '=IF(OR(Q{r}="",M{r}<>""),"",MAX(0,Settings!$C$6-Q{r}))',
      19: '=IF(OR(A{r}="",F{r}=""),"",IF(AND(L{r}="Y",ISNUMBER(Settings!$C$7)),F{r}*Settings!$C$7,0))', 20: '=IF(OR(A{r}="",F{r}=""),"",F{r}-T{r})',
      21: '=IF(OR(A{r}="",J{r}="",M{r}=""),"",M{r}-J{r})', 22: '=IF(OR(Q{r}="",M{r}<>""),"",Q{r}-WEEKDAY(Q{r},2)+1)'}
LD = b.sheet('Loads'); b.banner(LD, 'Loads', 'One line per load. Yellow = you type, grey = fills itself', 1)
a0, a1 = b.table(LD, 5, 1, H, LOADS, [10, 10, 22, 12, 12, 11, 9, 9, 9, 12, 8, 9, 12, 12, 16, 22, 12, 11, 10, 11, 13, 9, 14],
                 {3: DATE, 4: DATE, 5: MONEY0, 9: DATE, 10: '0', 12: DATE, 13: MONEY0, 16: DATE, 17: '0', 18: '0', 19: MONEY, 20: MONEY, 21: '0', 22: DATE}, lf, extra=NR - len(LOADS),
                 validations={2: '=Brokers!$A$6:$A$21', 6: ['Y', 'N'], 7: ['Y', 'N'], 8: ['Y', 'N'], 11: ['Y', 'N']})
assert (a0, a1) == (L0, L1)
LD.row_dimensions[5].height = 48; LD.freeze_panes = 'B6'
for txt, col, font in (('Missing POD', 'FEE2E2', 'B91C1C'), ('Ready to invoice', 'FEF3C7', 'B45309'), ('Paid', 'DCFCE7', '15803D')):
    LD.conditional_formatting.add('O6:O65', FormulaRule(formula=['$O6="%s"' % txt], fill=fill(col), font=Font(color=font, bold=True)))
LD.conditional_formatting.add('S6:S65', CellIsRule(operator='greaterThan', formula=['0'], fill=fill('FEE2E2'), font=Font(color='B91C1C', bold=True)))
LD.conditional_formatting.add('R6:R65', FormulaRule(formula=['AND(ISNUMBER($R6),$R6>=Settings!$C$9)'], fill=fill('FEF3C7'), font=Font(color='B45309', bold=True)))

# ---------------- Dashboard
D_ = b.sheet('Dashboard'); b.banner(D_, 'Dashboard', 'Everything updates from the Loads sheet', 1)
D_.column_dimensions['A'].width = 62; D_.column_dimensions['B'].width = 14; D_.column_dimensions['C'].width = 18
b.head(D_, 4, 1, ['', 'Loads', 'Gross / cash'], None)
O, F_, R_, S_, U_, N_, T_, L_, W_ = LR('O'), LR('F'), LR('R'), LR('S'), LR('U'), LR('N'), LR('T'), LR('L'), LR('W')
rows = [
 (5, 'Delivered but not invoiced', '=COUNTIFS(%s,"Ready to invoice")+COUNTIFS(%s,"Missing POD")' % (O, O), '=SUMIFS(%s,%s,"Ready to invoice")+SUMIFS(%s,%s,"Missing POD")' % (F_, O, F_, O)),
 (6, '   of which held up by a missing POD', '=COUNTIFS(%s,"Missing POD")' % O, '=SUMIFS(%s,%s,"Missing POD")' % (F_, O)),
 (7, '   of which ready to invoice now', '=COUNTIFS(%s,"Ready to invoice")' % O, '=SUMIFS(%s,%s,"Ready to invoice")' % (F_, O)),
 (8, 'Invoiced, not yet paid', '=COUNTIFS(%s,"Invoiced")' % O, '=SUMIFS(%s,%s,"Invoiced")' % (F_, O)),
 (9, 'Net cash expected from open invoices (after factoring fees)', None, '=SUMIFS(%s,%s,"Invoiced")' % (U_, O)),
 (10, 'Open invoices past their terms (days past due above 0)', '=COUNTIFS(%s,">0")' % S_, '=SUMIFS(%s,%s,">0")' % (F_, S_)),
 (11, '="Open invoices "&Settings!C9&" days or more since invoice"', '=COUNTIFS(%s,">="&Settings!C9)' % R_, '=SUMIFS(%s,%s,">="&Settings!C9)' % (F_, R_)),
 (12, '="Open invoices "&Settings!C10&" days or more since invoice"', '=COUNTIFS(%s,">="&Settings!C10)' % R_, '=SUMIFS(%s,%s,">="&Settings!C10)' % (F_, R_)),
 (13, '="Open invoices "&Settings!C11&" days or more since invoice"', '=COUNTIFS(%s,">="&Settings!C11)' % R_, '=SUMIFS(%s,%s,">="&Settings!C11)' % (F_, R_)),
 (14, 'Paid loads (paid amount)', '=COUNTIFS(%s,"Paid")' % O, '=SUMIFS(%s,%s,"Paid")' % (N_, O)),
 (15, 'Factoring fees on all loads marked factored', '=COUNTIFS(%s,"Y")' % L_, '=SUM(%s)' % T_),
 (16, 'Advance available on open factored invoices (needs the advance % in Settings)', None, '=IF(ISNUMBER(Settings!C8),SUMIFS(%s,%s,"Invoiced",%s,"Y")*Settings!C8,"")' % (F_, O, L_))]
for r, lab, cnt, amt in rows:
    c = b.label(D_, r, 1, lab, bold=r in (5, 8, 9)); c.value = lab
    if cnt: b.calc(D_, r, 2, cnt, '0', bold=r in (5, 8))
    b.calc(D_, r, 3, amt, MONEY0 if r != 15 else MONEY, bold=r in (5, 8, 9))
b.calc(D_, 17, 1, '=IF(ISNUMBER(Settings!C7),"","Factoring fee % is blank in Settings: fees show as 0. Enter your factor\'s rate to see them.")', None); D_.merge_cells('A17:C17')
b.cf_formula(D_, 'B10:C10', '$B$10>0'); b.cf_formula(D_, 'B6:C6', '$B$6>0', color='FEF3C7', font='B45309')
b.label(D_, 19, 1, 'Expected net cash by week (invoices not yet paid, in the week of their due date)', size=12, color=b.accent)
b.head(D_, 20, 1, ['Week starting (Monday)', 'Invoices', 'Net cash due'], None)
b.calc(D_, 21, 1, 'Due before this week (past due)', None); b.calc(D_, 21, 2, '=COUNTIFS(%s,"<"&A22)' % W_, '0'); b.calc(D_, 21, 3, '=SUMIFS(%s,%s,"<"&A22)' % (U_, W_), MONEY0)
for k in range(8):
    r = 22 + k
    b.calc(D_, r, 1, '=Settings!$C$6-WEEKDAY(Settings!$C$6,2)+1' if k == 0 else '=A%d+7' % (r - 1), DATE)
    b.calc(D_, r, 2, '=COUNTIFS(%s,A%d)' % (W_, r), '0'); b.calc(D_, r, 3, '=SUMIFS(%s,%s,A%d)' % (U_, W_, r), MONEY0)
b.calc(D_, 30, 1, 'Later than the weeks shown', None); b.calc(D_, 30, 2, '=COUNTIFS(%s,">"&(A29+6))' % W_, '0'); b.calc(D_, 30, 3, '=SUMIFS(%s,%s,">"&(A29+6))' % (U_, W_), MONEY0)
b.label(D_, 31, 1, 'Total (invoices that have a due date)'); b.calc(D_, 31, 2, '=SUM(B21:B30)', '0', bold=True); b.calc(D_, 31, 3, '=SUM(C21:C30)', MONEY0, bold=True)

# ---------------- independent expected values (plain Python)
def status(L):
    ref, tr, br, pk, dv, g, rc, bol, pod, inv, terms, fac, paid, pamt = L
    if paid: return 'Paid'
    if inv: return 'Invoiced'
    if not dv: return 'In transit'
    return 'Ready to invoice' if pod == 'Y' else 'Missing POD'
def monday(x): return x - dtm.timedelta(days=x.weekday())
def serial(x): return (x - dtm.date(1899, 12, 30)).days
checks = []; fee = 0.0
rowsx = []
for i, L in enumerate(LOADS):
    ref, tr, br, pk, dv, g, rc, bol, pod, inv, terms, fac, paid, pamt = L; r = 6 + i; st = status(L)
    due = inv + dtm.timedelta(days=terms) if inv and terms else None
    out = (ASOF - inv).days if inv and not paid else None
    pastd = max(0, (ASOF - due).days) if due and not paid else None
    miss = 'Complete' if (rc == 'Y' and bol == 'Y' and pod == 'Y') else ('Missing: ' + ' '.join(x for x, ok in (('rate con', rc == 'Y'), ('BOL', bol == 'Y'), ('POD', pod == 'Y')) if not ok))
    dtp = (paid - inv).days if inv and paid else None
    wk = monday(due) if due and not paid else None
    rowsx.append(dict(br=br, g=g, st=st, due=due, out=out, pastd=pastd, dtp=dtp, wk=wk, fac=fac, pamt=pamt))
    checks += [('Loads', 'O%d' % r, st, 0, 'status'), ('Loads', 'P%d' % r, miss, 0, 'paperwork'), ('Loads', 'T%d' % r, 0, 0, 'fee blank=0'), ('Loads', 'U%d' % r, g, 0, 'net cash')]
    if due: checks.append(('Loads', 'Q%d' % r, serial(due), 0, 'due'))
    if out is not None: checks.append(('Loads', 'R%d' % r, out, 0, 'days out'))
    if pastd is not None: checks.append(('Loads', 'S%d' % r, pastd, 0, 'past due'))
    if dtp is not None: checks.append(('Loads', 'V%d' % r, dtp, 0, 'days to pay'))
    if wk: checks.append(('Loads', 'W%d' % r, serial(wk), 0, 'week'))
cnt = lambda f: sum(1 for x in rowsx if f(x)); sm = lambda f, k='g': sum(x[k] for x in rowsx if f(x))
nb = lambda x: x['st'] in ('Ready to invoice', 'Missing POD')
checks += [('Dashboard', 'B5', cnt(nb), 0, 'unbilled'), ('Dashboard', 'C5', sm(nb), 0, 'unbilled $'), ('Dashboard', 'B6', cnt(lambda x: x['st'] == 'Missing POD'), 0, 'missing POD'), ('Dashboard', 'C6', sm(lambda x: x['st'] == 'Missing POD'), 0, 'missing POD $'),
           ('Dashboard', 'B7', cnt(lambda x: x['st'] == 'Ready to invoice'), 0, 'ready'), ('Dashboard', 'C7', sm(lambda x: x['st'] == 'Ready to invoice'), 0, 'ready $'),
           ('Dashboard', 'B8', cnt(lambda x: x['st'] == 'Invoiced'), 0, 'open inv'), ('Dashboard', 'C8', sm(lambda x: x['st'] == 'Invoiced'), 0, 'open $'), ('Dashboard', 'C9', sm(lambda x: x['st'] == 'Invoiced'), 0, 'open net'),
           ('Dashboard', 'B10', cnt(lambda x: x['pastd']), 0, 'past terms'), ('Dashboard', 'C10', sm(lambda x: x['pastd']), 0, 'past terms $'),
           ('Dashboard', 'B14', cnt(lambda x: x['st'] == 'Paid'), 0, 'paid n'), ('Dashboard', 'C14', sm(lambda x: x['st'] == 'Paid', 'pamt'), 0, 'paid $'), ('Dashboard', 'B15', cnt(lambda x: x['fac'] == 'Y'), 0, 'factored n'), ('Dashboard', 'C15', 0, 0, 'fees')]
for r, lim in ((11, 30), (12, 45), (13, 60)):
    checks += [('Dashboard', 'B%d' % r, cnt(lambda x: x['out'] is not None and x['out'] >= lim), 0, 'aging n'), ('Dashboard', 'C%d' % r, sm(lambda x: x['out'] is not None and x['out'] >= lim), 0, 'aging $')]
wk0 = monday(ASOF)
checks.append(('Dashboard', 'A22', serial(wk0), 0, 'first week'))
checks += [('Dashboard', 'B21', cnt(lambda x: x['wk'] and x['wk'] < wk0), 0, 'before n'), ('Dashboard', 'C21', sm(lambda x: x['wk'] and x['wk'] < wk0), 0, 'before $')]
for k in range(8):
    w = wk0 + dtm.timedelta(days=7 * k); checks += [('Dashboard', 'B%d' % (22 + k), cnt(lambda x: x['wk'] == w), 0, 'wk n'), ('Dashboard', 'C%d' % (22 + k), sm(lambda x: x['wk'] == w), 0, 'wk $')]
last = wk0 + dtm.timedelta(days=7 * 7 + 6)
checks += [('Dashboard', 'B30', cnt(lambda x: x['wk'] and x['wk'] > last), 0, 'later n'), ('Dashboard', 'C30', sm(lambda x: x['wk'] and x['wk'] > last), 0, 'later $'), ('Dashboard', 'B31', cnt(lambda x: x['wk']), 0, 'total n'), ('Dashboard', 'C31', sm(lambda x: x['wk']), 0, 'total $')]
for i, nm in enumerate(BROK):
    r = 6 + i; mine = [x for x in rowsx if x['br'] == nm]; dd = [x['dtp'] for x in mine if x['dtp'] is not None]
    checks += [('Brokers', 'B%d' % r, len(mine), 0, 'loads'), ('Brokers', 'C%d' % r, sum(x['g'] for x in mine), 0, 'gross'), ('Brokers', 'D%d' % r, len([x for x in mine if x['st'] == 'Paid']), 0, 'paid'),
               ('Brokers', 'F%d' % r, len([x for x in mine if x['st'] == 'Invoiced']), 0, 'open n'), ('Brokers', 'G%d' % r, sum(x['g'] for x in mine if x['st'] == 'Invoiced'), 0, 'open $'), ('Brokers', 'H%d' % r, len([x for x in mine if x['pastd']]), 0, 'past terms')]
    checks.append(('Brokers', 'E%d' % r, sum(dd) / len(dd) if dd else '', 1e-12, 'avg days'))
for ws in b.wb.worksheets:
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
b.wb.active = 5
b.wb.save(FILE)
json.dump({'file': FILE, 'checks': checks, 'rows': [{k: (str(v) if isinstance(v, dtm.date) else v) for k, v in x.items()} for x in rowsx]}, open(os.path.join(HERE, 'checks.json'), 'w'), indent=1)
print('built', FILE, len(checks), 'checks; unbilled', cnt(nb), 'open', cnt(lambda x: x['st'] == 'Invoiced'), 'past terms', cnt(lambda x: x['pastd']), 'aging', [cnt(lambda x: x['out'] is not None and x['out'] >= l) for l in (30, 45, 60)])
