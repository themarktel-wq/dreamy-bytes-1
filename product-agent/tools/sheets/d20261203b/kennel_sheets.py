# Lane B 2026-12-03 S4: kennel xlsx products. usage: python3 kennel_sheets.py <outdir>
import sys, os, json, datetime
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); D = datetime.date
meta = []
# ================= B13 Holiday Peak Booking and Deposit Planner =================
bk = Book('d20261203-B13', 'Holiday Peak Booking and Deposit Planner', '#c2410c', 25, 'Pick deposit and minimum-stay rules with numbers before the holiday rush')
bk.start('Models each peak date for a kennel or boarding business: runs booked, waitlist, expected late cancels, stay revenue, the deposit held, what your policy keeps, what the waitlist refills and the revenue still at risk. A side-by-side tab compares three deposit policies on the same calendar.',
         ['Setup tab: enter runs and nightly rates by size, the holiday premium, your minimum nights, and the policy you use now (flat or percent deposit, late-cancel fee, how many freed runs the waitlist refills).', 'Calendar tab: one row per peak date with runs booked, waitlist, the cancel rate you expect and the average stay (yellow cells).', 'Revenue tab: totals and the net revenue still at risk. Policy Compare tab: three policies side by side (edit the yellow policy cells and your own cancel-rate assumptions).', 'Checklist tab: items to settle before you publish a policy.', 'All starting numbers are labeled EXAMPLES, not real kennel results.'],
         ['Stay revenue per booking = average nightly rate x (1 + holiday premium) x the larger of average stay and your minimum nights.', 'Late-cancel revenue kept = the deposit if you take one, otherwise the late-cancel fee % x stay revenue. Waitlist refill = the smaller of waitlist and expected cancels, times your refill rate.', 'The cancel-rate effect of a deposit is YOUR assumption (a multiplier). No published number is applied.', 'Check your own state or local rules on deposits and fees. Not legal, tax or financial advice.'])
st = bk.sheet('Setup'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 44; st.column_dimensions['C'].width = 14; st.column_dimensions['D'].width = 16
bk.banner(st, 'Setup', 'Yellow = your inputs. EXAMPLE numbers shown.', 2)
bk.label(st, 5, 2, 'RUNS AND NIGHTLY RATES', color='C2410C', size=12); st.cell(5, 3, 'Runs').font = Font(name=FONT, bold=True); st.cell(5, 4, 'Base nightly rate').font = Font(name=FONT, bold=True)
for i, (n, r, p) in enumerate([('Small runs', 12, 45), ('Medium runs', 14, 55), ('Large runs', 8, 70)]):
    bk.label(st, 6 + i, 2, n, bold=False); bk.inp(st, 6 + i, 3, r, INT); bk.inp(st, 6 + i, 4, p, MONEY)
bk.label(st, 10, 2, 'POLICY YOU USE (feeds the Calendar tab)', color='C2410C', size=12)
rows = [('Holiday premium on the nightly rate', 0.20, PCT), ('Deposit mode (Flat or Percent or None)', 'Percent', None), ('Flat deposit per booking ($)', 75, MONEY), ('Percent deposit (of stay revenue)', 0.5, PCT), ('Minimum nights on peak dates', 3, INT), ('Refund window (days before arrival, for your policy text)', 7, INT), ('Late-cancel fee when no deposit (% of stay revenue)', 0.5, PCT), ('Waitlist dogs who take a freed run', 0.6, PCT), ('Cancel-rate multiplier under this policy (1 = no change)', 0.8, NUM)]
for i, (lab, v, f) in enumerate(rows): bk.label(st, 11 + i, 2, lab, bold=False); bk.inp(st, 11 + i, 3, v, f)
dv = DataValidation(type='list', formula1='"Flat,Percent,None"', allow_blank=False); st.add_data_validation(dv); dv.add('C12')
bk.label(st, 21, 2, 'Total runs', bold=False); bk.calc(st, 21, 3, '=SUM(C6:C8)', INT); bk.label(st, 22, 2, 'Average base nightly rate (weighted by runs)', bold=False); bk.calc(st, 22, 3, '=SUMPRODUCT(C6:C8,D6:D8)/C21', MONEY)
cal = bk.sheet('Calendar'); bk.banner(cal, 'Peak calendar', 'One row per peak date (yellow = you type, grey = calculated). EXAMPLE dates and numbers.', 1)
ex = [(D(2026, 12, 19), 'Sat before Christmas week', 40, 6, .08, 4), (D(2026, 12, 20), 'Sun', 42, 8, .08, 5), (D(2026, 12, 22), 'Christmas week', 48, 12, .10, 6), (D(2026, 12, 23), 'Christmas Eve eve', 50, 14, .10, 6), (D(2026, 12, 24), 'Christmas Eve', 52, 15, .12, 5), (D(2026, 12, 26), 'Day after', 44, 9, .09, 5), (D(2026, 12, 28), 'New Year week', 46, 10, .10, 5), (D(2026, 12, 30), 'New Year approach', 49, 11, .11, 4), (D(2026, 12, 31), "New Year's Eve", 51, 16, .12, 3), (D(2027, 1, 2), 'Return weekend', 38, 5, .07, 4)]
F = {6: '=IF(A{r}="","",Setup!$C$21)', 7: '=IF(A{r}="","",C{r}/G{r})', 8: '=IF(A{r}="","",Setup!$C$22*(1+Setup!$C$11)*MAX(F{r},Setup!$C$15))', 9: '=IF(A{r}="","",IF(Setup!$C$12="Flat",Setup!$C$13,IF(Setup!$C$12="Percent",Setup!$C$14*I{r},0)))', 10: '=IF(A{r}="","",C{r}*E{r})', 11: '=IF(A{r}="","",K{r}*Setup!$C$19)', 12: '=IF(A{r}="","",L{r}*I{r})', 13: '=IF(A{r}="","",L{r}*IF(J{r}>0,J{r},Setup!$C$17*I{r}))', 14: '=IF(A{r}="","",MIN(D{r},L{r})*Setup!$C$18*I{r})', 15: '=IF(A{r}="","",M{r}-N{r}-O{r})', 16: '=IF(A{r}="","",C{r}*J{r})'}
bk.table(cal, 5, 1, ['Date', 'Label', 'Runs booked', 'Waitlist (dogs)', 'Base cancel % expected', 'Average stay (nights)', 'Runs available', 'Occupancy', 'Stay revenue per booking', 'Deposit per booking', 'Base expected cancels', 'Expected cancels (your policy)', 'Revenue lost to cancels', 'Kept by policy', 'Refilled from waitlist', 'Net revenue at risk', 'Deposits held'],
         [list(x) for x in ex], [12, 24, 9, 10, 11, 10, 10, 10, 13, 12, 11, 12, 13, 12, 12, 13, 12], {0: 'yyyy-mm-dd', 2: INT, 3: INT, 4: PCT, 5: NUM, 6: INT, 7: PCT, 8: MONEY, 9: MONEY, 10: NUM, 11: NUM, 12: MONEY, 13: MONEY, 14: MONEY, 15: MONEY, 16: MONEY}, F, extra=50 - len(ex))
cal.row_dimensions[5].height = 46; bk.cf_formula(cal, 'P6:P55', 'AND($P6<>"",$P6>0)', 'FEF3C7', '92400E')
rv = bk.sheet('Revenue'); bk.banner(rv, 'Revenue', 'Totals across all dates on the Calendar tab.', 1); rv.column_dimensions['A'].width = 3
R = lambda c: "Calendar!$%s$6:$%s$55" % (c, c)
for i, (lab, fx, fm) in enumerate([('Peak dates modelled', '=COUNT(%s)' % R('A'), INT), ('Stay revenue booked', '=SUMPRODUCT(%s,%s)' % (R('C'), R('I')), MONEY0), ('Deposits held now', '=SUM(%s)' % R('Q'), MONEY0), ('Expected cancels (runs)', '=SUM(%s)' % R('L'), NUM), ('Revenue lost to cancels', '=SUM(%s)' % R('M'), MONEY0), ('Kept by policy', '=SUM(%s)' % R('N'), MONEY0), ('Refilled from waitlist', '=SUM(%s)' % R('O'), MONEY0), ('Net revenue at risk', '=SUM(%s)' % R('P'), MONEY0), ('Net at risk as % of booked', '=IFERROR(SUM(%s)/SUMPRODUCT(%s,%s),0)' % (R('P'), R('C'), R('I')), PCT)]):
    bk.kpi(rv, 5 + 3 * (i // 3), 2 + 3 * (i % 3), lab, fx, fm, span=3 if False else 2)
for k in range(2, 9): rv.column_dimensions[CL(k)].width = 15
rv.cell(15, 2, 'Net revenue at risk by date (first 10 dates)').font = Font(name=FONT, bold=True, size=12)
rv.cell(16, 2, 'Date'); rv.cell(16, 3, 'Net at risk')
for k in range(10):
    rv.cell(17 + k, 2, '=IF(Calendar!A%d="","",Calendar!A%d)' % (6 + k, 6 + k)).number_format = 'mmm d'; rv.cell(17 + k, 3, '=IF(Calendar!A%d="",0,Calendar!P%d)' % (6 + k, 6 + k)).number_format = MONEY0
bk.bar(rv, 'E15', 'Net revenue at risk by date', Reference(rv, min_col=2, min_row=17, max_row=26), Reference(rv, min_col=3, min_row=16, max_row=26), w=16, h=7)
pc = bk.sheet('Policy Compare'); bk.banner(pc, 'Policy compare', 'Same calendar, three policies. Yellow = your policy settings and YOUR cancel-rate assumptions.', 1)
bk.head(pc, 5, 1, ['Policy', 'Mode (Flat/Percent/None)', 'Flat deposit $', 'Percent deposit', 'Cancel-rate multiplier'], [26, 22, 14, 14, 16])
for i, (n, m, fl, pe, mu) in enumerate([('No deposit', 'None', 0, 0, 1.0), ('Flat deposit', 'Flat', 75, 0, 0.8), ('50% deposit', 'Percent', 0, 0.5, 0.6)]):
    bk.inp(pc, 6 + i, 1, n); bk.inp(pc, 6 + i, 2, m); bk.inp(pc, 6 + i, 3, fl, MONEY); bk.inp(pc, 6 + i, 4, pe, PCT); bk.inp(pc, 6 + i, 5, mu, NUM)
dv2 = DataValidation(type='list', formula1='"Flat,Percent,None"'); pc.add_data_validation(dv2); dv2.add('B6:B8')
hdr = ['Date'] + ['Net at risk: %s' % n for n in ('policy 1', 'policy 2', 'policy 3')] + ['Deposits held: policy 1', 'policy 2', 'policy 3']
bk.head(pc, 11, 1, hdr, [26, 22, 14, 14, 16, 16, 14, 14])
pc.cell(10, 1, 'Totals').font = Font(name=FONT, bold=True)
def dep(p, r): return 'IF($B$%d="Flat",$C$%d,IF($B$%d="Percent",$D$%d*Calendar!$I%d,0))' % (p, p, p, p, r)
for k in range(50):
    r = 12 + k; cr = 6 + k
    c = pc.cell(r, 1, '=IF(Calendar!A%d="","",Calendar!A%d)' % (cr, cr)); c.number_format = 'yyyy-mm-dd'; c.border = BOX
    for j, p in enumerate((6, 7, 8)):
        can = '(Calendar!$K%d*$E$%d)' % (cr, p)
        fx = '=IF(Calendar!$A%d="","",%s*Calendar!$I%d-%s*IF(%s>0,%s,Setup!$C$17*Calendar!$I%d)-MIN(Calendar!$D%d,%s)*Setup!$C$18*Calendar!$I%d)' % (cr, can, cr, can, dep(p, cr).replace('Calendar!$I%d' % cr, 'Calendar!$I%d' % cr), dep(p, cr), cr, cr, can, cr)
        x = pc.cell(r, 2 + j, fx); x.number_format = MONEY0; x.border = BOX; x.fill = fill('F3F4F6')
        y = pc.cell(r, 5 + j, '=IF(Calendar!$A%d="","",Calendar!$C%d*%s)' % (cr, cr, dep(p, cr))); y.number_format = MONEY0; y.border = BOX; y.fill = fill('F3F4F6')
for j in range(6):
    c = pc.cell(10, 2 + j, '=SUM(%s12:%s61)' % (CL(2 + j), CL(2 + j))); c.number_format = MONEY0; c.font = Font(name=FONT, bold=True); c.fill = fill('F3F4F6'); c.border = BOX
pc.cell(9, 1, 'Lower net-at-risk is better. Deposits held is cash in hand before arrival.').font = Font(name=FONT, italic=True, size=10)
ck = bk.sheet('Checklist'); bk.banner(ck, 'Policy checklist', 'Settle each item before you publish a holiday policy.', 2); ck.column_dimensions['A'].width = 3; ck.column_dimensions['B'].width = 6; ck.column_dimensions['C'].width = 100
for i, t in enumerate(['Decide deposit type (flat or percent) and when it is due (at booking or by a set date).', 'Write the refund window in days and the exact date for each peak date.', 'Set the minimum nights for each peak date and say it on every booking page.', 'Decide whether the deposit is refundable, transferable to another date, or forfeited.', 'State the late-cancel fee if no deposit is taken.', 'Keep a written waitlist with phone or email and the order you offer freed runs.', 'Tell clients about vaccine rules before they pay, so deposits are not stuck on a turn-away.', 'Check your local rules on deposits, fees and what must be in your agreement.', 'Review actual cancels after the holiday and replace the example cancel rates with your own.']):
    c = ck.cell(5 + i, 2, '[  ]'); c.border = BOX; d2 = ck.cell(5 + i, 3, t); d2.border = BOX; d2.alignment = Alignment(wrap_text=True)
# independent expected values (python) for checks
tot_runs = 34; avg = (12 * 45 + 14 * 55 + 8 * 70) / 34
def row(booked, wait, base, stay):
    I = avg * 1.2 * max(stay, 3); J = .5 * I; K = booked * base; L = K * .8; M = L * I; N = L * J; O = min(wait, L) * .6 * I; return I, J, K, L, M, N, O, booked * J
t = [row(*x[2:]) for x in ex]
bk.check('Revenue', 'B6', 10, 0.001, 'dates')
bk.check('Revenue', 'E6', sum(x[2] * y[0] for x, y in zip(ex, t)), 0.001, 'stay revenue booked')
bk.check('Revenue', 'H6', sum(y[7] for y in t), 0.001, 'deposits held')
bk.check('Revenue', 'B9', sum(y[3] for y in t), 0.001, 'expected cancels (policy)')
bk.check('Revenue', 'E9', sum(y[4] for y in t), 0.001, 'revenue lost')
bk.check('Revenue', 'H9', sum(y[5] for y in t), 0.001, 'kept by policy')
bk.check('Revenue', 'B12', sum(y[6] for y in t), 0.001, 'refilled from waitlist')
bk.check('Revenue', 'E12', sum(y[4] - y[5] - y[6] for y in t), 0.001, 'net at risk')
# policy compare totals: policy 2 flat $75, multiplier 0.8 ; policy 3 percent 50%, multiplier 0.6 ; policy 1 none, 1.0
def net(mode, flat, pct, mu):
    tot = 0
    for x in ex:
        booked, wait, base, stay = x[2:]; I = avg * 1.2 * max(stay, 3); c = booked * base * mu; d = flat if mode == 'Flat' else (pct * I if mode == 'Percent' else 0)
        tot += c * I - c * (d if d > 0 else .5 * I) - min(wait, c) * .6 * I
    return tot
bk.check('Policy Compare', 'B10', net('None', 0, 0, 1.0), 0.001, 'policy 1 net at risk')
bk.check('Policy Compare', 'C10', net('Flat', 75, 0, 0.8), 0.001, 'policy 2 net at risk')
bk.check('Policy Compare', 'D10', net('Percent', 0, .5, 0.6), 0.001, 'policy 3 net at risk')
p = bk.save(OUT); meta.append(dict(id=bk.id, title=bk.title, file=p, checks=bk.checks, na_ok=[], slug='holiday-peak-booking-and-deposit-planner', price=25)); print('built', p)
# ================= B14 Kennel Run Profit and Add-On Mix Sheet =================
b2 = Book('d20261203-B14', 'Kennel Run Profit and Add-On Mix Sheet', '#0f766e', 29, 'Know the occupancy you must hit and what price and add-on changes do to profit')
b2.start('Computes yearly profit, profit per run and break-even occupancy for a kennel or boarding business from your nightly rates, season occupancy, add-on menu, staff labor AND your own (owner) hours at an owner wage, and your fixed costs. A What-if tab tests price, add-on and occupancy changes.',
         ['Inputs tab: runs and nightly rates by size, occupancy by season, and your add-on menu (price, your cost, share of stays that buy it).', 'Labor tab: staff hours per day and wages plus a payroll burden %, and YOUR hours at an owner wage (count them, they hide losses).', 'Costs tab: monthly fixed costs. P&L tab: profit, margin, profit per run and break-even occupancy. What-if tab: price and add-on and occupancy tests. Dashboard tab: the headline numbers and a chart.', 'All starting numbers are labeled EXAMPLES.'],
         ['Break-even occupancy = fixed costs (all labor + other costs) / (contribution per occupied night x run-nights available). Contribution per night = average nightly rate + add-on margin per stay-night. Labor is treated as fixed here.', 'Owner wage is the pay you would need to hire a replacement: a business that only "profits" because you work for free is not profitable.', 'Not tax, legal or accounting advice.'])
inp = b2.sheet('Inputs'); inp.column_dimensions['A'].width = 3; inp.column_dimensions['B'].width = 34
for k in 'CDEF': inp.column_dimensions[k].width = 16
b2.banner(inp, 'Inputs', 'Yellow = your inputs. EXAMPLE numbers.', 2)
b2.label(inp, 5, 2, 'RUNS AND NIGHTLY RATES', color='0F766E', size=12); inp.cell(5, 3, 'Runs').font = Font(name=FONT, bold=True); inp.cell(5, 4, 'Nightly rate').font = Font(name=FONT, bold=True)
for i, (n, r, p) in enumerate([('Small runs', 10, 42), ('Medium runs', 12, 52), ('Large runs', 6, 65)]): b2.label(inp, 6 + i, 2, n, bold=False); b2.inp(inp, 6 + i, 3, r, INT); b2.inp(inp, 6 + i, 4, p, MONEY)
b2.label(inp, 9, 2, 'Total runs / average rate', bold=False); b2.calc(inp, 9, 3, '=SUM(C6:C8)', INT); b2.calc(inp, 9, 4, '=SUMPRODUCT(C6:C8,D6:D8)/C9', MONEY)
b2.label(inp, 11, 2, 'OCCUPANCY BY SEASON', color='0F766E', size=12); inp.cell(11, 3, 'Share of year').font = Font(name=FONT, bold=True); inp.cell(11, 4, 'Occupancy').font = Font(name=FONT, bold=True)
for i, (n, sh, oc) in enumerate([('Peak holidays', 0.10, 0.92), ('Summer', 0.25, 0.75), ('Spring and fall', 0.40, 0.55), ('Winter off-peak', 0.25, 0.40)]): b2.label(inp, 12 + i, 2, n, bold=False); b2.inp(inp, 12 + i, 3, sh, PCT); b2.inp(inp, 12 + i, 4, oc, PCT)
b2.label(inp, 16, 2, 'Share of year (must total 100%) / weighted occupancy', bold=False); b2.calc(inp, 16, 3, '=SUM(C12:C15)', PCT); b2.calc(inp, 16, 4, '=SUMPRODUCT(C12:C15,D12:D15)', PCT)
b2.label(inp, 17, 2, 'Days open per year', bold=False); b2.inp(inp, 17, 3, 365, INT)
b2.label(inp, 19, 2, 'ADD-ON MENU', color='0F766E', size=12)
for j, h in enumerate(['Price', 'Your cost', 'Share of stays that buy it']): inp.cell(19, 3 + j, h).font = Font(name=FONT, bold=True)
for i, (n, pr, co, at) in enumerate([('Bath before pickup', 30, 8, 0.25), ('Extra play session', 15, 5, 0.40), ('Medication administration', 8, 1, 0.12), ('Premium bedding', 12, 2, 0.15), ('Webcam or photo update', 6, 0.5, 0.30)]): b2.label(inp, 20 + i, 2, n, bold=False); b2.inp(inp, 20 + i, 3, pr, MONEY); b2.inp(inp, 20 + i, 4, co, MONEY); b2.inp(inp, 20 + i, 5, at, PCT)
b2.label(inp, 25, 2, 'Add-on revenue / cost / margin per stay-night', bold=False); b2.calc(inp, 25, 3, '=SUMPRODUCT(C20:C24,E20:E24)', MONEY); b2.calc(inp, 25, 4, '=SUMPRODUCT(D20:D24,E20:E24)', MONEY); b2.calc(inp, 25, 5, '=C25-D25', MONEY)
lb = b2.sheet('Labor'); lb.column_dimensions['A'].width = 3; lb.column_dimensions['B'].width = 34
for k in 'CDEF': lb.column_dimensions[k].width = 16
b2.banner(lb, 'Labor', 'Staff and OWNER hours. Yellow = you type.', 2)
for j, h in enumerate(['Hours per day', 'Hourly wage', 'Days per year', 'Annual cost']): lb.cell(5, 3 + j, h).font = Font(name=FONT, bold=True)
for i, (n, h, w) in enumerate([('Kennel attendants', 24, 16), ('Front desk / admin', 8, 18), ('Weekend and holiday extra', 6, 16)]):
    b2.label(lb, 6 + i, 2, n, bold=False); b2.inp(lb, 6 + i, 3, h, NUM); b2.inp(lb, 6 + i, 4, w, MONEY); b2.inp(lb, 6 + i, 5, 365, INT); b2.calc(lb, 6 + i, 6, '=C%d*D%d*E%d' % (6 + i, 6 + i, 6 + i), MONEY0)
b2.label(lb, 9, 2, 'Payroll burden (taxes, workers comp) %', bold=False); b2.inp(lb, 9, 3, 0.12, PCT)
b2.label(lb, 10, 2, 'Staff labor incl. burden', bold=False); b2.calc(lb, 10, 6, '=SUM(F6:F8)*(1+C9)', MONEY0)
b2.label(lb, 12, 2, 'OWNER hours per day', bold=False); b2.inp(lb, 12, 3, 5, NUM); b2.label(lb, 13, 2, 'Owner wage you would pay a manager ($/hr)', bold=False); b2.inp(lb, 13, 3, 24, MONEY); b2.label(lb, 14, 2, 'Owner days per year', bold=False); b2.inp(lb, 14, 3, 300, INT)
b2.label(lb, 15, 2, 'Owner labor (counted)', bold=False); b2.calc(lb, 15, 6, '=C12*C13*C14', MONEY0)
co = b2.sheet('Costs'); co.column_dimensions['A'].width = 3; co.column_dimensions['B'].width = 34; co.column_dimensions['C'].width = 16; co.column_dimensions['D'].width = 16
b2.banner(co, 'Fixed costs', 'Monthly amounts. Yellow = you type.', 2); co.cell(5, 3, 'Per month').font = Font(name=FONT, bold=True); co.cell(5, 4, 'Per year').font = Font(name=FONT, bold=True)
for i, (n, v) in enumerate([('Rent or mortgage', 3800), ('Utilities', 900), ('Insurance', 450), ('Software and website', 150), ('Supplies and cleaning', 600), ('Laundry', 250), ('Repairs and maintenance', 300), ('Marketing', 200), ('Other', 150)]): b2.label(co, 6 + i, 2, n, bold=False); b2.inp(co, 6 + i, 3, v, MONEY0); b2.calc(co, 6 + i, 4, '=C%d*12' % (6 + i), MONEY0)
b2.label(co, 15, 2, 'Total', bold=True); b2.calc(co, 15, 3, '=SUM(C6:C14)', MONEY0); b2.calc(co, 15, 4, '=SUM(D6:D14)', MONEY0)
pl = b2.sheet('P&L'); pl.column_dimensions['A'].width = 3; pl.column_dimensions['B'].width = 44; pl.column_dimensions['C'].width = 18
b2.banner(pl, 'Profit and loss (yearly)', 'Grey = calculated.', 2)
L = [('Run-nights available', '=Inputs!C9*Inputs!C17', INT), ('Occupied run-nights', '=C6*Inputs!D16', INT), ('Boarding revenue', '=C7*Inputs!D9', MONEY0), ('Add-on revenue', '=C7*Inputs!C25', MONEY0), ('Total revenue', '=C8+C9', MONEY0), ('Add-on direct cost', '=C7*Inputs!D25', MONEY0), ('Staff labor', '=Labor!F10', MONEY0), ('Owner labor (counted)', '=Labor!F15', MONEY0), ('Fixed costs', '=Costs!D15', MONEY0), ('Total costs', '=SUM(C11:C14)', MONEY0), ('Profit', '=C10-C15', MONEY0), ('Profit margin', '=IF(C10>0,C16/C10,0)', PCT), ('Profit per run per year', '=C16/Inputs!C9', MONEY0), ('Contribution per occupied night', '=Inputs!D9+Inputs!E25', MONEY), ('Break-even occupied nights', '=(C12+C13+C14)/C19', INT), ('BREAK-EVEN OCCUPANCY', '=C20/C6', PCT), ('Cushion over break-even (points)', '=Inputs!D16-C21', PCT)]
for i, (lab, fx, fm) in enumerate(L): b2.label(pl, 6 + i, 2, lab, bold=lab.isupper() or lab in ('Profit', 'Total revenue')); b2.calc(pl, 6 + i, 3, fx, fm, bold=lab in ('Profit', 'BREAK-EVEN OCCUPANCY', 'Total revenue'))
b2.cf_neg(pl, 'C16:C22')
wi = b2.sheet('What-if'); b2.banner(wi, 'What-if', 'Yellow = scenario changes. Blank occupancy = your base occupancy.', 1)
b2.head(wi, 5, 1, ['Scenario', 'Price change %', 'Add-on buy-rate change (points)', 'Occupancy override', 'Occupancy used', 'Revenue', 'Profit', 'Profit vs base', 'Break-even occupancy'], [32, 12, 16, 14, 12, 14, 14, 14, 14])
sc = [('Base case', 0, 0, None), ('Price +5%', .05, 0, None), ('Price +10%', .10, 0, None), ('Add-on buy-rate +10 points', 0, .10, None), ('Occupancy 60%', 0, 0, .60), ('Occupancy 70%', 0, 0, .70), ('Occupancy 75%', 0, 0, .75), ('Price +10% and add-ons +10 points', .10, .10, None)]
AM = '(Inputs!$C$20:$C$24-Inputs!$D$20:$D$24)'; BUY = '(Inputs!$E$20:$E$24+$C{r})'
for i, (n, pc_, ad, oc) in enumerate(sc):
    r = 6 + i; b2.inp(wi, r, 1, n); b2.inp(wi, r, 2, pc_, PCT); b2.inp(wi, r, 3, ad, PCT); b2.inp(wi, r, 4, oc, PCT)
    b2.calc(wi, r, 5, '=IF(D%d="",Inputs!$D$16,D%d)' % (r, r), PCT)
    addm = 'SUMPRODUCT(%s*((%s>1)+(%s<=1)*%s))' % (AM, BUY.format(r=r), BUY.format(r=r), BUY.format(r=r))
    addrev = 'SUMPRODUCT(Inputs!$C$20:$C$24*((%s>1)+(%s<=1)*%s))' % (BUY.format(r=r), BUY.format(r=r), BUY.format(r=r))
    b2.calc(wi, r, 6, "=Inputs!$C$9*Inputs!$C$17*E%d*(Inputs!$D$9*(1+B%d)+%s)" % (r, r, addrev), MONEY0)
    b2.calc(wi, r, 7, "=Inputs!$C$9*Inputs!$C$17*E%d*(Inputs!$D$9*(1+B%d)+%s)-'P&L'!$C$12-'P&L'!$C$13-'P&L'!$C$14" % (r, r, addm), MONEY0)
    b2.calc(wi, r, 8, '=G%d-$G$6' % r, MONEY0)
    b2.calc(wi, r, 9, "=('P&L'!$C$12+'P&L'!$C$13+'P&L'!$C$14)/(Inputs!$C$9*Inputs!$C$17*(Inputs!$D$9*(1+B%d)+%s))" % (r, addm), PCT)
b2.cf_neg(wi, 'G6:H13')
db = b2.sheet('Dashboard'); b2.banner(db, 'Dashboard', 'Your headline numbers.', 1); db.column_dimensions['A'].width = 3
for k in range(2, 9): db.column_dimensions[CL(k)].width = 15
for i, (lab, fx, fm) in enumerate([('Total revenue', "='P&L'!C10", MONEY0), ('Profit', "='P&L'!C16", MONEY0), ('Profit margin', "='P&L'!C17", PCT), ('Profit per run per year', "='P&L'!C18", MONEY0), ('Break-even occupancy', "='P&L'!C21", PCT), ('Your weighted occupancy', '=Inputs!D16', PCT)]): b2.kpi(db, 5 + 3 * (i // 3), 2 + 2 * (i % 3), lab, fx, fm, span=2)
b2.bar(db, 'B12', 'Profit by scenario', Reference(wi, min_col=1, min_row=6, max_row=13), Reference(wi, min_col=7, min_row=5, max_row=13), w=22, h=9, horizontal=True)
# expected values (python)
runs = [10, 12, 6]; rate = [42, 52, 65]; avgr = sum(a * b for a, b in zip(runs, rate)) / 28; occ = .1 * .92 + .25 * .75 + .4 * .55 + .25 * .4
am = [(30, 8, .25), (15, 5, .4), (8, 1, .12), (12, 2, .15), (6, .5, .3)]; ar = sum(a[0] * a[2] for a in am); ac = sum(a[1] * a[2] for a in am)
nights = 28 * 365; occn = nights * occ; rev = occn * (avgr + ar); staff = (24 * 16 + 8 * 18 + 6 * 16) * 365 * 1.12; owner = 5 * 24 * 300; fixed = (3800 + 900 + 450 + 150 + 600 + 250 + 300 + 200 + 150) * 12
profit = rev - occn * ac - staff - owner - fixed; be = (staff + owner + fixed) / (avgr + ar - ac) / nights
b2.check('P&L', 'C10', rev, 0.001, 'revenue'); b2.check('P&L', 'C16', profit, 0.001, 'profit'); b2.check('P&L', 'C21', be, 0.001, 'break-even occupancy')
b2.check('What-if', 'G6', profit, 0.001, 'base what-if equals P&L profit')
b2.check('What-if', 'G7', nights * occ * (avgr * 1.05 + sum((a[0] - a[1]) * a[2] for a in am)) - staff - owner - fixed, 0.001, 'price +5% profit')
b2.check('What-if', 'G10', nights * .60 * (avgr + sum((a[0] - a[1]) * a[2] for a in am)) - staff - owner - fixed, 0.001, 'occupancy 60% profit')
p = b2.save(OUT); meta.append(dict(id=b2.id, title=b2.title, file=p, checks=b2.checks, na_ok=[], slug='kennel-run-profit-and-add-on-mix-sheet', price=29)); print('built', p)
json.dump(meta, open('meta.json', 'w'), default=str, indent=1)
