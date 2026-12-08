"""Builds Fleet-Utilization-and-Cost-per-Vehicle-Sheet.xlsx with the shared sheets framework (tools/sheets/xl.py).  Run: python3 build_xlsx.py"""
import os, sys, json, datetime as dtm
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '../../../../../../tools/sheets')))
from xl import *
OUT = os.path.abspath(os.path.join(HERE, '..')); FILE = os.path.join(OUT, 'Fleet-Utilization-and-Cost-per-Vehicle-Sheet.xlsx')
b = Book('fleet-utilization', 'Fleet Utilization and Cost-per-Vehicle Sheet', '#1d4ed8', 24, 'Utilization, revenue per rental day and profit per vehicle for a small car-hire fleet, against your own targets')
b.start('A monthly sheet for a small independent car-hire desk (5 to 30 vehicles). Enter each vehicle\'s purchase cost, resale estimate and fixed monthly costs, then one line per vehicle per month with days available, days rented, revenue and costs. The sheet shows utilization, revenue per rental day, profit per vehicle, the break-even days for each car, the five weakest vehicles and a month-by-month trend, with flags against targets you set yourself.',
        ['On the Settings sheet set the first month of your data and your own targets: utilization and profit per vehicle per month. The starting targets are examples: change or clear them.',
         'On the Fleet sheet list each vehicle: ID, make and model, purchase cost, resale estimate, how many months you expect to own it, and its monthly finance, insurance and other fixed cost.',
         'On the Monthly sheet add one line per vehicle per month: the first day of the month, vehicle ID, days available, days rented, rental revenue, extras revenue, maintenance, cleaning, damage cost, damage recovered from renters and fuel if you pay for it.',
         'Read the Dashboard: fleet totals, the five weakest vehicles by profit and the monthly trend. The Calc sheet has the full per-vehicle table with status flags.'],
        ['Sample vehicles and months are fictional (marked SAMPLE): replace them with your own.',
         'Utilization = days rented / days available. Depreciation per month = (purchase cost - resale estimate) / expected months of ownership. Fixed cost per month = depreciation + finance + insurance + other fixed. Profit = rental and extras revenue - variable costs (maintenance, cleaning, damage not recovered, fuel) - fixed cost. Break-even days = fixed cost / (revenue per rental day - variable cost per rental day), and break-even utilization = break-even days / days available, over the months entered.',
         'Context only, not used in any calculation: published articles often quote fleet utilization in the region of 65% to 75%, and one large listed rental company reported 74.0% for a recent quarter. Those figures are for large companies, are not verified here and may not suit a small desk. Set your own target from your own costs: the break-even utilization column shows what each vehicle needs.',
         'Not modelled: seasonality in rates, one-way fees, tax, loan interest changes, vehicle disposal timing and staff cost. Flags are prompts for a look, not decisions. This is a planning tool, not financial or accounting advice.'])
NV, NM = 30, 150; V0, V1 = 6, 6 + NV - 1; M0, M1 = 6, 6 + NM - 1
# ---------------- Settings
ST = b.sheet('Settings', '6B7280'); b.banner(ST, 'Settings', 'Yellow cells are yours. Starting targets are examples: set your own or clear them to switch the flags off', 2)
ST.column_dimensions['A'].width = 3; ST.column_dimensions['B'].width = 46; ST.column_dimensions['C'].width = 16; ST.column_dimensions['D'].width = 56
def srow(r, lab, v, fmt, note=''):
    b.label(ST, r, 2, lab, bold=False); b.inp(ST, r, 3, v, fmt); ST.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
srow(5, 'First month of data (first day of the month)', dtm.date(2026, 1, 1), DATE, 'The Dashboard trend starts here and shows 12 months')
srow(6, 'Target utilization', 0.65, '0%', 'Example value. Clear it to switch the flag off')
srow(7, 'Target profit per vehicle per month', 300, MONEY0, 'Example value. Clear it to switch the flag off')
# ---------------- Fleet
VEH = [  # id, model, purchase, resale, months, finance, insurance, other, rate, base util
    ['V01', 'Compact A (SAMPLE)', 18000, 11000, 36, 280, 110, 40, 42, .78], ['V02', 'Compact B (SAMPLE)', 17500, 10500, 36, 270, 110, 40, 40, .72], ['V03', 'Sedan C (SAMPLE)', 24000, 15000, 36, 360, 140, 50, 55, .68], ['V04', 'SUV D (SAMPLE)', 32000, 21000, 36, 480, 170, 60, 75, .66],
    ['V05', 'SUV E (SAMPLE)', 31000, 20000, 36, 460, 170, 60, 72, .52], ['V06', 'Van F (SAMPLE)', 36000, 24000, 36, 540, 200, 80, 95, .58], ['V07', 'Hatch G (SAMPLE)', 15000, 9500, 36, 230, 100, 40, 36, .80], ['V08', 'Pickup H (SAMPLE)', 38000, 26000, 36, 570, 210, 90, 100, .45]]
FL = b.sheet('Fleet'); b.banner(FL, 'Fleet', 'One line per vehicle. Yellow = you type, grey = fills itself', 1)
ff = {8: '=IF(OR(A{r}="",C{r}="",N(E{r})<=0),"",(C{r}-N(D{r}))/E{r})', 9: '=IF(I{r}="","",I{r}+N(F{r})+N(G{r})+N(H{r}))'}
b.table(FL, 5, 1, ['Vehicle ID', 'Make / model', 'Purchase cost', 'Resale estimate', 'Expected months of ownership', 'Monthly finance', 'Monthly insurance', 'Other monthly fixed', 'Depreciation per month', 'Fixed cost per month'],
        [v[:8] for v in VEH], [11, 24, 13, 13, 14, 12, 12, 12, 13, 13], {2: MONEY0, 3: MONEY0, 4: '0', 5: MONEY0, 6: MONEY0, 7: MONEY0, 8: MONEY, 9: MONEY}, ff, extra=NV - len(VEH))
FL.row_dimensions[5].height = 48
# ---------------- Monthly
MO = b.sheet('Monthly'); b.banner(MO, 'Monthly', 'One line per vehicle per month. Use the first day of the month in the Month column', 1)
months = [dtm.date(2026, m, 1) for m in range(1, 7)]; mdays = [31, 28, 31, 30, 31, 30]; off = [-.06, -.04, 0, .04, .07, .09]
down = {('V05', 3): 4, ('V08', 5): 6}; dmg = {('V02', 2): (350, 350), ('V05', 4): (900, 300), ('V08', 5): (1200, 0)}; maint_spike = {('V05', 3): 400, ('V06', 2): 250, ('V08', 4): 300}
ROWS = []
for vi, v in enumerate(VEH):
    for mi, m in enumerate(months):
        avail = mdays[mi] - down.get((v[0], mi + 1), 0); rented = round(avail * (v[9] + off[mi])); rev = rented * v[8]; extras = rented * 6
        maint = 60 + 25 * (vi % 3) + maint_spike.get((v[0], mi + 1), 0); clean = rented * 3; dc, dr = dmg.get((v[0], mi + 1), (0, 0))
        ROWS.append([m, v[0], avail, rented, rev, extras, maint, clean, dc, dr, 0])
mf = {11: '=IF(OR(B{r}="",D{r}=""),"",N(E{r})+N(F{r}))', 12: '=IF(L{r}="","",N(G{r})+N(H{r})+N(I{r})-N(J{r})+N(K{r}))', 13: '=IF(L{r}="","",IFERROR(N(INDEX(Fleet!$J$6:$J$35,MATCH(B{r},Fleet!$A$6:$A$35,0))),0))', 14: '=IF(L{r}="","",L{r}-M{r}-N{r})',
      15: '=IF(AND(L{r}<>"",N(C{r})>0),D{r}/C{r},"")', 16: '=IF(AND(L{r}<>"",N(D{r})>0),L{r}/D{r},"")', 17: '=IF(L{r}="","",L{r}-M{r})'}
m0, m1 = b.table(MO, 5, 1, ['Month', 'Vehicle ID', 'Days available', 'Days rented', 'Rental revenue', 'Extras revenue', 'Maintenance', 'Cleaning', 'Damage cost', 'Damage recovered from renters', 'Fuel (if you pay it)', 'Total revenue', 'Variable cost', 'Fixed cost', 'Profit', 'Utilization', 'Revenue per rental day', 'Contribution before fixed'],
                 ROWS, [11, 10, 10, 10, 12, 11, 11, 10, 10, 14, 11, 12, 11, 11, 11, 10, 12, 13], {0: 'mmm yyyy', 2: '0', 3: '0', 4: MONEY0, 5: MONEY0, 6: MONEY0, 7: MONEY0, 8: MONEY0, 9: MONEY0, 10: MONEY0, 11: MONEY0, 12: MONEY0, 13: MONEY0, 14: MONEY0, 15: PCT, 16: MONEY, 17: MONEY0}, mf, extra=NM - len(ROWS),
                 validations={1: '=Fleet!$A$6:$A$35'})
MO.row_dimensions[5].height = 48; assert (m0, m1) == (M0, M1); MO.freeze_panes = 'C6'
def MR(c): return 'Monthly!$%s$%d:$%s$%d' % (c, M0, c, M1)
# ---------------- Calc
CA = b.sheet('Calc'); b.banner(CA, 'Calc', 'Per vehicle, over all the months entered', 1)
b.head(CA, 5, 1, ['Vehicle', 'Make / model', 'Months with data', 'Days available', 'Days rented', 'Utilization', 'Revenue', 'Variable cost', 'Fixed cost', 'Profit', 'Profit per month', 'Revenue per rental day', 'Profit per rental day', 'Break-even days (period)', 'Break-even utilization', 'Status', 'Rank key'],
       [10, 22, 9, 10, 9, 10, 12, 12, 12, 12, 11, 12, 11, 12, 12, 19, 12])
CA.row_dimensions[5].height = 48
for k in range(NV):
    r = V0 + k; A = 'A%d' % r
    b.calc(CA, r, 1, '=IF(Fleet!A%d="","",Fleet!A%d)' % (r, r)); b.calc(CA, r, 2, '=IF(%s="","",Fleet!B%d)' % (A, r))
    b.calc(CA, r, 3, '=IF(%s="","",SUMPRODUCT((%s=%s)*ISNUMBER(%s)))' % (A, MR('B'), A, MR('L')), '0')
    for col, src, fmt in [(4, 'C', '0'), (5, 'D', '0'), (7, 'L', MONEY0), (8, 'M', MONEY0), (9, 'N', MONEY0)]: b.calc(CA, r, col, '=IF(%s="","",SUMIFS(%s,%s,%s))' % (A, MR(src), MR('B'), A), fmt)
    b.calc(CA, r, 6, '=IF(AND(ISNUMBER(D%d),N(D%d)>0),E%d/D%d,"")' % (r, r, r, r), PCT)
    b.calc(CA, r, 10, '=IF(%s="","",G%d-H%d-I%d)' % (A, r, r, r), MONEY0); b.calc(CA, r, 11, '=IF(AND(ISNUMBER(J%d),N(C%d)>0),J%d/C%d,"")' % (r, r, r, r), MONEY0)
    b.calc(CA, r, 12, '=IF(AND(ISNUMBER(E%d),N(E%d)>0),G%d/E%d,"")' % (r, r, r, r), MONEY); b.calc(CA, r, 13, '=IF(AND(ISNUMBER(E%d),N(E%d)>0),J%d/E%d,"")' % (r, r, r, r), MONEY)
    b.calc(CA, r, 14, '=IF(AND(ISNUMBER(L%d),N(E%d)>0),IF(L%d-H%d/E%d>0,I%d/(L%d-H%d/E%d),""),"")' % (r, r, r, r, r, r, r, r, r), '0.0')
    b.calc(CA, r, 15, '=IF(AND(ISNUMBER(N%d),N(D%d)>0),N%d/D%d,"")' % (r, r, r, r), PCT)
    b.calc(CA, r, 16, '=IF(OR(%s="",N(C%d)=0),"",IF(J%d<0,"Loss",IF(AND(Settings!$C$6<>"",ISNUMBER(F%d),F%d<Settings!$C$6),"Low utilization",IF(AND(Settings!$C$7<>"",ISNUMBER(K%d),K%d<Settings!$C$7),"Below profit target","OK"))))' % (A, r, r, r, r, r, r))
    b.calc(CA, r, 17, '=IF(OR(%s="",N(C%d)=0),"",J%d+ROW()/1000000)' % (A, r, r), '0.000000')
for txt, col, fo in (('Loss', 'FEE2E2', 'B91C1C'), ('Low utilization', 'FEF3C7', 'B45309'), ('Below profit target', 'FEF3C7', 'B45309'), ('OK', 'DCFCE7', '15803D')): b.cf_formula(CA, 'P6:P35', '$P6="%s"' % txt, col, fo)
b.cf_neg(CA, 'J6:K35'); CA.freeze_panes = 'C6'
# ---------------- Dashboard
DB = b.sheet('Dashboard'); b.banner(DB, 'Dashboard', 'Fleet totals, the five weakest vehicles and the month-by-month trend', 1)
for c in range(1, 15): DB.column_dimensions[CL(c)].width = 13
DB.column_dimensions['B'].width = 22
b.kpi(DB, 5, 1, 'Fleet utilization', '=IF(SUM(Calc!D6:D35)>0,SUM(Calc!E6:E35)/SUM(Calc!D6:D35),"")', PCT, 2)
b.kpi(DB, 5, 3, 'Revenue', '=SUM(Calc!G6:G35)', MONEY0, 2); b.kpi(DB, 5, 5, 'Total cost (variable + fixed)', '=SUM(Calc!H6:I35)', MONEY0, 2); b.kpi(DB, 5, 7, 'Profit', '=SUM(Calc!J6:J35)', MONEY0, 2)
b.kpi(DB, 5, 9, 'Vehicles with a loss', '=COUNTIF(Calc!P6:P35,"Loss")', '0', 2, 'B91C1C'); b.kpi(DB, 5, 11, 'Below utilization target', '=COUNTIF(Calc!P6:P35,"Low utilization")', '0', 2, 'B45309')
b.label(DB, 9, 1, 'Five weakest vehicles by profit', size=12, color=b.accent)
b.head(DB, 10, 1, ['#', 'Vehicle', 'Utilization', 'Profit', 'Profit per rental day', 'Break-even utilization', 'Status'], None)
for k in range(5):
    r = 11 + k; key = 'SMALL(Calc!$Q$6:$Q$35,A%d)' % r; idx = 'MATCH(%s,Calc!$Q$6:$Q$35,0)' % key; b.calc(DB, r, 1, k + 1, '0')
    for col, src, fmt in [(2, 'B', None), (3, 'F', PCT), (4, 'J', MONEY0), (5, 'M', MONEY), (6, 'O', PCT), (7, 'P', None)]: b.calc(DB, r, col, '=IFERROR(INDEX(Calc!$%s$6:$%s$35,%s),"")' % (src, src, idx), fmt)
DB.cell(10, 2).value = 'Vehicle (make / model)'
b.cf_formula(DB, 'G11:G15', '$G11="Loss"'); b.cf_formula(DB, 'G11:G15', '$G11="Low utilization"', 'FEF3C7', 'B45309'); b.cf_neg(DB, 'D11:D15')
b.label(DB, 18, 1, 'Month by month', size=12, color=b.accent)
b.head(DB, 19, 1, ['Month', 'Days available', 'Days rented', 'Utilization', 'Revenue', 'Total cost', 'Profit'], None)
for k in range(12):
    r = 20 + k; mm = 'DATE(YEAR(Settings!$C$5),MONTH(Settings!$C$5)+%d,1)' % k
    b.calc(DB, r, 1, '=IF(Settings!$C$5="","",%s)' % mm, 'mmm yyyy')
    b.calc(DB, r, 2, '=IF(A%d="","",IF(SUMIFS(%s,%s,A%d)>0,SUMIFS(%s,%s,A%d),""))' % (r, MR('C'), MR('A'), r, MR('C'), MR('A'), r), '0')
    b.calc(DB, r, 3, '=IF(B%d="","",SUMIFS(%s,%s,A%d))' % (r, MR('D'), MR('A'), r), '0'); b.calc(DB, r, 4, '=IF(B%d="","",C%d/B%d)' % (r, r, r), PCT)
    b.calc(DB, r, 5, '=IF(B%d="","",SUMIFS(%s,%s,A%d))' % (r, MR('L'), MR('A'), r), MONEY0); b.calc(DB, r, 6, '=IF(B%d="","",SUMIFS(%s,%s,A%d)+SUMIFS(%s,%s,A%d))' % (r, MR('M'), MR('A'), r, MR('N'), MR('A'), r), MONEY0)
    b.calc(DB, r, 7, '=IF(B%d="","",E%d-F%d)' % (r, r, r), MONEY0)
b.cf_neg(DB, 'G20:G31')
DB.column_dimensions['G'].width = 20
b.bar(DB, 'I18', 'Profit by month', Reference(DB, min_col=1, min_row=20, max_row=31), Reference(DB, min_col=7, min_row=19, max_row=31), 14, 7)
# ---------------- expected values (independent Python)
checks = []; TU, TP = .65, 300
def serial(x): return (x - dtm.date(1899, 12, 30)).days
fx = {}
for v in VEH:
    dep = (v[2] - v[3]) / v[4]; fx[v[0]] = dep + v[5] + v[6] + v[7]
    checks += [('Fleet', 'I%d' % (6 + VEH.index(v)), dep, 1e-12, 'dep'), ('Fleet', 'J%d' % (6 + VEH.index(v)), fx[v[0]], 1e-12, 'fixed')]
mrow = []
for i, rw in enumerate(ROWS):
    r = 6 + i; m, vid, av, rt, rev, ex, mt, cl, dc, dr, fu = rw; tr = rev + ex; vc = mt + cl + dc - dr + fu; f = fx[vid]; pr = tr - vc - f
    mrow.append(dict(m=m, v=vid, av=av, rt=rt, tr=tr, vc=vc, f=f, pr=pr))
    checks += [('Monthly', 'L%d' % r, tr, 1e-12, 'revenue'), ('Monthly', 'M%d' % r, vc, 1e-12, 'variable'), ('Monthly', 'N%d' % r, f, 1e-12, 'fixed'), ('Monthly', 'O%d' % r, pr, 1e-12, 'profit'), ('Monthly', 'P%d' % r, rt / av, 1e-12, 'util'), ('Monthly', 'Q%d' % r, tr / rt, 1e-12, 'rev/day'), ('Monthly', 'R%d' % r, tr - vc, 1e-12, 'contribution')]
CV = []
for k, v in enumerate(VEH):
    r = 6 + k; mine = [x for x in mrow if x['v'] == v[0]]; av = sum(x['av'] for x in mine); rt = sum(x['rt'] for x in mine); rev = sum(x['tr'] for x in mine); vc = sum(x['vc'] for x in mine); fc = sum(x['f'] for x in mine); pr = rev - vc - fc; n = len(mine)
    util = rt / av; rpd = rev / rt; be = fc / (rpd - vc / rt); st = 'Loss' if pr < 0 else ('Low utilization' if util < TU else ('Below profit target' if pr / n < TP else 'OK'))
    CV.append(dict(id=v[0], model=v[1], n=n, av=av, rt=rt, util=util, rev=rev, vc=vc, fc=fc, pr=pr, st=st, row=r))
    checks += [('Calc', 'C%d' % r, n, 0, 'months'), ('Calc', 'D%d' % r, av, 0, 'avail'), ('Calc', 'E%d' % r, rt, 0, 'rented'), ('Calc', 'F%d' % r, util, 1e-12, 'util'), ('Calc', 'G%d' % r, rev, 1e-9, 'rev'), ('Calc', 'H%d' % r, vc, 1e-9, 'var'), ('Calc', 'I%d' % r, fc, 1e-9, 'fixed'), ('Calc', 'J%d' % r, pr, 1e-9, 'profit'),
               ('Calc', 'K%d' % r, pr / n, 1e-9, 'profit/month'), ('Calc', 'L%d' % r, rpd, 1e-12, 'rev/day'), ('Calc', 'M%d' % r, pr / rt, 1e-12, 'profit/day'), ('Calc', 'N%d' % r, be, 1e-9, 'be days'), ('Calc', 'O%d' % r, be / av, 1e-9, 'be util'), ('Calc', 'P%d' % r, st, 0, 'status')]
TA = sum(c['av'] for c in CV); TR_ = sum(c['rt'] for c in CV); TRev = sum(c['rev'] for c in CV); TC = sum(c['vc'] + c['fc'] for c in CV); TPf = sum(c['pr'] for c in CV)
checks += [('Dashboard', 'A6', TR_ / TA, 1e-12, 'fleet util'), ('Dashboard', 'C6', TRev, 1e-9, 'revenue'), ('Dashboard', 'E6', TC, 1e-9, 'cost'), ('Dashboard', 'G6', TPf, 1e-9, 'profit'), ('Dashboard', 'I6', sum(c['st'] == 'Loss' for c in CV), 0, 'loss n'), ('Dashboard', 'K6', sum(c['st'] == 'Low utilization' for c in CV), 0, 'low util n')]
weak = sorted(CV, key=lambda c: c['pr'] + c['row'] / 1000000)[:5]
for k, c in enumerate(weak):
    r = 11 + k; checks += [('Dashboard', 'B%d' % r, c['model'], 0, 'weak model'), ('Dashboard', 'C%d' % r, c['util'], 1e-12, 'weak util'), ('Dashboard', 'D%d' % r, c['pr'], 1e-9, 'weak profit'), ('Dashboard', 'G%d' % r, c['st'], 0, 'weak status')]
for k, m in enumerate(months):
    r = 20 + k; mm = [x for x in mrow if x['m'] == m]; av = sum(x['av'] for x in mm); rt = sum(x['rt'] for x in mm); rev = sum(x['tr'] for x in mm); cost = sum(x['vc'] + x['f'] for x in mm)
    checks += [('Dashboard', 'A%d' % r, serial(m), 0, 'month'), ('Dashboard', 'B%d' % r, av, 0, 'avail'), ('Dashboard', 'C%d' % r, rt, 0, 'rented'), ('Dashboard', 'D%d' % r, rt / av, 1e-12, 'util'), ('Dashboard', 'E%d' % r, rev, 1e-9, 'rev'), ('Dashboard', 'F%d' % r, cost, 1e-9, 'cost'), ('Dashboard', 'G%d' % r, rev - cost, 1e-9, 'profit')]
for ws in b.wb.worksheets:
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
b.wb.active = 5; b.wb.save(FILE)
json.dump({'file': FILE, 'checks': checks, 'weak': [c['id'] for c in weak]}, open(os.path.join(HERE, 'checks.json'), 'w'), indent=1)
print('built', FILE, len(checks), 'checks; fleet util %.3f profit %.0f' % (TR_ / TA, TPf)); [print(c['id'], round(c['util'], 3), round(c['pr']), c['st']) for c in CV]
