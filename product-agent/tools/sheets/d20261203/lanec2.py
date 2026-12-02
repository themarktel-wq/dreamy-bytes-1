# Lane C 2026-12-03 build2: C07 Stall Break-Even Planner and C09 Hoof/Vet/Dental Recall Tracker. usage: python3 lanec2.py <outdir>  (run from tools/sheets/d20261203)
import sys, os, json, datetime, math
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date
META = []
YEL = 'FFF4C2'

# ================= C07 Stall Break-Even and Occupancy Planner =================
def c07():
    bk = Book('StallBreakEven', 'Stall Break-Even Planner', '#8a4b08', 24, 'How many stalls must be full before the barn makes money.')
    bk.start('A planning workbook for horse boarding barns. It works out the contribution of one occupied stall (board price minus what that horse costs you, plus extras), subtracts your fixed costs, and tells you the break-even number of stalls and the occupancy % you need. A scenario grid shows monthly profit at every occupancy level and board price.',
      ['Inputs tab: enter your stalls, how many are occupied now, your fixed monthly costs (mortgage or rent, insurance, utilities, fixed labor, repairs reserve) and a profit target.',
       'Revenue tab: list your board types (full, partial, pasture, self-care), the monthly price, the share of boarders on each and what each type costs you per horse per month (feed, bedding, labor share, supplies).',
       'Break-even tab: read break-even stalls, occupancy %, stalls needed for your profit target, current monthly profit and the cost per occupied stall.',
       'Scenarios tab: change the yellow occupancy and price-change values to test a price rise or an empty-stall month.',
       'Delete the sample numbers and type your own. Every default is a placeholder, not a market figure.'],
      ['Break-even here uses contribution per occupied stall (price minus variable cost), not "expenses divided by board price". Fixed costs do not shrink when a stall is empty, so empty stalls push the real cost per horse up. The Break-even tab shows both views side by side.',
       'Lessons and training: enter their monthly revenue and direct cost on Inputs. Their contribution reduces the fixed costs the boarders have to cover. Set both to 0 if you do not run them.',
       'Defaults (24 stalls, prices, costs) are made-up illustrations. Replace them with your own numbers before you decide anything.'])
    ws = bk.sheet('Inputs'); ws.column_dimensions['A'].width = 3; ws.column_dimensions['B'].width = 50; ws.column_dimensions['C'].width = 16; ws.column_dimensions['D'].width = 62
    bk.banner(ws, 'Inputs', 'Yellow = you type. Everything is per month.', 2)
    def row(r, lab, v, fmt, note=''):
        bk.label(ws, r, 2, lab, bold=False); bk.inp(ws, r, 3, v, fmt)
        if note: ws.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
    row(6, 'Total stalls you can fill', 24, '0'); row(7, 'Stalls occupied right now', 19, '0'); row(8, 'Target profit per month', 1500, MONEY0, 'What you want left after all costs (0 for plain break-even).')
    bk.label(ws, 10, 2, 'FIXED COSTS (do not change with occupancy)', color=bk.accent, size=12)
    fixed = [('Mortgage or rent', 3800), ('Property tax and insurance', 900), ('Utilities (barn, arena lights, water)', 550), ('Fixed labor (manager, set shifts)', 2600), ('Repairs and maintenance reserve', 400), ('Other fixed (software, accounting, ads)', 300)]
    for i, (a, b) in enumerate(fixed): row(11 + i, a, b, MONEY0)
    bk.label(ws, 17, 2, 'Total fixed costs', bold=True); bk.calc(ws, 17, 3, '=SUM(C11:C16)', MONEY0, bold=True)
    bk.label(ws, 19, 2, 'LESSONS AND TRAINING (optional)', color=bk.accent, size=12)
    row(20, 'Lessons and training revenue per month', 2200, MONEY0); row(21, 'Direct cost of lessons and training (coach pay, supplies)', 1300, MONEY0)
    bk.label(ws, 22, 2, 'Lessons and training contribution', bold=True); bk.calc(ws, 22, 3, '=C20-C21', MONEY0, bold=True)
    bk.label(ws, 24, 2, 'EXTRAS', color=bk.accent, size=12)
    row(25, 'Extras margin per boarded horse (blanketing, turnout fee, tack storage), after cost', 30, MONEY0)
    rv = bk.sheet('Revenue'); bk.banner(rv, 'Revenue by board type', 'Prices and costs per horse per month. Shares of boarders should add to 100%.', 2)
    rows = [['Full board', 750, 0.55, 270], ['Partial board', 520, 0.25, 160], ['Pasture or self-care', 330, 0.20, 55]]
    rv.column_dimensions['A'].width = 3
    bk.table(rv, 6, 2, ['Board type', 'Monthly price', 'Share of boarders', 'Variable cost per horse', 'Contribution per horse'], rows, widths=[30, 16, 16, 18, 18],
             fmts={1: MONEY0, 2: '0%', 3: MONEY0, 4: MONEY0}, formulas={4: '=IF(B{r}="","",C{r}-E{r})'}, extra=2, freeze=False)
    bk.label(rv, 13, 2, 'Weighted average', bold=True)
    bk.calc(rv, 13, 3, '=IFERROR(SUMPRODUCT(C7:C11,D7:D11)/SUM(D7:D11),0)', MONEY, bold=True); bk.calc(rv, 13, 4, '=SUM(D7:D11)', '0%', bold=True)
    bk.calc(rv, 13, 5, '=IFERROR(SUMPRODUCT(E7:E11,D7:D11)/SUM(D7:D11),0)', MONEY, bold=True); bk.calc(rv, 13, 6, '=C13-E13', MONEY, bold=True)
    rv.cell(14, 4, '=IF(ROUND(D13,4)=1,"shares add to 100%","CHECK: shares do not add to 100%")').font = Font(name=FONT, size=9, italic=True, color='B91C1C')
    be = bk.sheet('Break-even'); bk.banner(be, 'Break-even', 'Contribution per occupied stall against the fixed costs the barn has to carry.', 2)
    be.column_dimensions['A'].width = 3; be.column_dimensions['B'].width = 58; be.column_dimensions['C'].width = 16
    for c in 'DEFGH': be.column_dimensions[c].width = 15
    L = [(5, 'Average board price per boarded horse', '=Revenue!C13', MONEY), (6, 'Average variable cost per boarded horse', '=Revenue!E13', MONEY), (7, 'Extras margin per boarded horse', '=Inputs!C25', MONEY),
         (8, 'CONTRIBUTION per occupied stall', '=C5-C6+C7', MONEY), (9, 'Total fixed costs', '=Inputs!C17', MONEY0), (10, 'Less: lessons and training contribution', '=Inputs!C22', MONEY0),
         (11, 'Net fixed costs the boarders must cover', '=C9-C10', MONEY0),
         (12, 'BREAK-EVEN occupied stalls (rounded up)', '=IF(C8<=0,"n/a",ROUNDUP(C11/C8,0))', '0'), (13, 'BREAK-EVEN occupancy %', '=IF(ISNUMBER(C12),C12/Inputs!C6,"n/a")', '0.0%'),
         (14, 'Stalls needed for your profit target', '=IF(C8<=0,"n/a",ROUNDUP((C11+Inputs!C8)/C8,0))', '0'), (15, 'Occupancy % needed for your profit target', '=IF(ISNUMBER(C14),C14/Inputs!C6,"n/a")', '0.0%'),
         (16, 'Target reachable?', '=IF(NOT(ISNUMBER(C14)),"No: contribution is zero or negative",IF(C14>Inputs!C6,"No: needs more stalls than you have","Yes"))', None),
         (18, 'Stalls occupied now', '=Inputs!C7', '0'), (19, 'Occupancy now', '=C18/Inputs!C6', '0.0%'), (20, 'Monthly profit now', '=C18*C8-C11', MONEY0),
         (21, 'Stalls above (+) or below (-) break-even', '=IF(ISNUMBER(C12),C18-C12,"n/a")', '+0;-0;0'),
         (22, 'All-in cost per occupied stall now', '=IF(C18=0,"n/a",C11/C18+C6-C7)', MONEY), (23, 'All-in cost per occupied stall if the barn were full', '=C11/Inputs!C6+C6-C7', MONEY),
         (24, 'Monthly profit lost per empty stall', '=C8', MONEY),
         (26, 'Simple method: (fixed costs + variable costs of a full barn) / average price, in stalls', '=ROUNDUP((C9+Inputs!C6*C6)/C5,0)', '0')]
    for r, lab, fx, fmt in L:
        bold = lab.startswith(('CONTRIBUTION', 'BREAK-EVEN'))
        bk.label(be, r, 2, lab, bold=bold, size=11); bk.calc(be, r, 3, fx, fmt, bold=bold)
    be.cell(27, 2, 'The simple method counts feed and bedding for stalls that are empty and does not subtract extras or lessons, so it overstates the stalls you need. Compare it with the break-even row above.').font = Font(name=FONT, size=9, italic=True, color='6B7280')
    be.cell(27, 2).alignment = Alignment(wrap_text=True, vertical='top'); be.row_dimensions[27].height = 40
    bk.kpi(be, 5, 5, 'Break-even stalls', '=C12', '0'); bk.kpi(be, 5, 7, 'Break-even occupancy', '=C13', '0.0%'); bk.kpi(be, 8, 5, 'Profit now (month)', '=C20', MONEY0); bk.kpi(be, 8, 7, 'Contribution per stall', '=C8', MONEY0)
    be.conditional_formatting.add('C20', CellIsRule(operator='lessThan', formula=['0'], font=Font(color='DC2626', bold=True)))
    sc = bk.sheet('Scenarios'); bk.banner(sc, 'Scenarios', 'Monthly profit by occupancy and board price change. Change the yellow headings to test your own cases.', 2)
    sc.column_dimensions['A'].width = 3; sc.column_dimensions['B'].width = 30
    for c in 'CDEFGH': sc.column_dimensions[c].width = 16
    bk.label(sc, 6, 2, 'Occupancy (rows) / board price change (columns)', bold=True, size=10)
    chg = [-0.10, -0.05, 0, 0.05, 0.10, 0.15]
    for j, v in enumerate(chg): bk.inp(sc, 7, 3 + j, v, '+0%;-0%;0%')
    sc.cell(7, 2, 'Occupancy').font = Font(name=FONT, bold=True)
    occ = [0.50 + 0.05 * i for i in range(11)]
    for i, o in enumerate(occ):
        r = 8 + i; bk.inp(sc, r, 2, o, '0%')
        for j in range(6):
            cl = CL(3 + j)
            bk.calc(sc, r, 3 + j, "=ROUND(Inputs!$C$6*$B%d,0)*('Break-even'!$C$5*(1+%s$7)-'Break-even'!$C$6+'Break-even'!$C$7)-'Break-even'!$C$11" % (r, cl), MONEY0)
    bk.cf_neg(sc, 'C8:H18')
    bk.label(sc, 20, 2, 'Break-even occupancy at each price', bold=True, size=10)
    for j in range(6):
        cl = CL(3 + j)
        bk.calc(sc, 20, 3 + j, "=IF('Break-even'!$C$5*(1+%s$7)-'Break-even'!$C$6+'Break-even'!$C$7<=0,\"n/a\",ROUNDUP('Break-even'!$C$11/('Break-even'!$C$5*(1+%s$7)-'Break-even'!$C$6+'Break-even'!$C$7),0)/Inputs!$C$6)" % (cl, cl), '0%')
    sc.cell(22, 2, 'Occupancy').font = Font(name=FONT, bold=True, color='6B7280')
    bk.calc(sc, 22, 3, '="Profit at "&TEXT(E7,"+0%;-0%;0%")&" price"'); bk.calc(sc, 22, 4, '="Profit at "&TEXT(G7,"+0%;-0%;0%")&" price"')
    for i in range(11):
        r = 23 + i; bk.calc(sc, r, 2, '=B%d' % (8 + i), '0%'); bk.calc(sc, r, 3, '=E%d' % (8 + i), MONEY0); bk.calc(sc, r, 4, '=G%d' % (8 + i), MONEY0)
    bk.line(sc, 'F22', 'Monthly profit by occupancy', Reference(sc, min_col=2, min_row=23, max_row=33), [Reference(sc, min_col=3, min_row=22, max_row=33), Reference(sc, min_col=4, min_row=22, max_row=33)], w=17, h=8.5)
    # ---- checks (independent Python)
    price = 750 * .55 + 520 * .25 + 330 * .20; var = 270 * .55 + 160 * .25 + 55 * .20; ext = 30; contrib = price - var + ext
    fx = 3800 + 900 + 550 + 2600 + 400 + 300; les = 2200 - 1300; net = fx - les; st = 24; occd = 19
    be_st = math.ceil(net / contrib); tgt = math.ceil((net + 1500) / contrib)
    bk.check('Revenue', 'C13', price); bk.check('Revenue', 'E13', var); bk.check('Break-even', 'C8', contrib); bk.check('Break-even', 'C11', net); bk.check('Break-even', 'C12', be_st); bk.check('Break-even', 'C13', be_st / st)
    bk.check('Break-even', 'C14', tgt); bk.check('Break-even', 'C15', tgt / st); bk.check('Break-even', 'C16', 'Yes'); bk.check('Break-even', 'C20', occd * contrib - net); bk.check('Break-even', 'C21', occd - be_st)
    bk.check('Break-even', 'C22', net / occd + var - ext); bk.check('Break-even', 'C23', net / st + var - ext); bk.check('Break-even', 'C26', math.ceil((fx + st * var) / price))
    # scenario: 70% occupancy, +5% price -> row 12 (0.50+0.05*4=0.70), column F
    o70 = round(st * 0.70); bk.check('Scenarios', 'F12', o70 * (price * 1.05 - var + ext) - net)
    o50 = round(st * 0.50); bk.check('Scenarios', 'C8', o50 * (price * 0.90 - var + ext) - net)
    bk.check('Scenarios', 'E20', math.ceil(net / contrib) / st)
    p = bk.save(OUT); META.append(dict(id='StallBreakEven', file=p, checks=bk.checks, na_ok=[]))

# ================= C09 Hoof, Vet and Dental Recall Tracker =================
ASOF = D(2026, 12, 3)
SERV = [('Farrier: trim', 42, 55), ('Farrier: shoes reset', 49, 140), ('Dental float', 365, 120), ('Annual vet exam', 365, 90), ('Core vaccines', 365, 85), ('Deworming (fecal-based)', 182, 35), ('Coggins test', 365, 40), ('Body work', 90, 90)]
HORSES = [('Biscuit', 'Dana Reyes', 'dana@example.com', '1', 'shoes', {1: 40, 2: 200, 3: 200, 4: 200, 5: 190, 6: 200}),
          ('Atlas', 'Dana Reyes', 'dana@example.com', '2', 'trim', {0: 20, 2: 400, 3: 150, 4: 150, 5: 100, 6: 150, 7: 70}),
          ('Juniper', 'Sam Patel', '555-0142', '3', 'shoes', {1: 55, 2: 300, 3: 300, 4: 300, 5: 175, 6: 300}),
          ('Moose', 'Lee Ortiz', 'lee@example.com', '4', 'trim', {0: 10, 2: 120, 3: 120, 4: 120, 5: 60}),
          ('Willow', 'Lee Ortiz', 'lee@example.com', '5', 'trim', {0: 44, 2: None, 3: 90, 4: 90, 5: 30}),
          ('Duke', 'Barn (school horse)', '', '6', 'shoes', {1: 25, 2: 340, 3: 340, 4: 340, 5: 150})]
def c09(fixed_date, bid):
    bk = Book(bid, 'Hoof, Vet and Dental Recall Tracker', '#0f766e', 19, 'Never miss a farrier, vet, dental or worming due date.')
    bk.start('One workbook for every horse in the barn. Mark which services each horse uses, log each visit with its cost, and the sheet works out the next due date, days left and an OVERDUE or DUE SOON flag. It also builds a recall list per owner with a ready-to-send message, and shows what each horse really costs over 12 months next to a smoothed monthly set-aside.',
      ['Services tab: edit the service names, the interval in days (for example farrier 42 to 56 days) and the typical cost per visit. Up to 8 services.',
       'Horses tab: one row per horse (up to 40) with owner and contact. Type Y in each service column that horse uses. A horse with a Y and no logged visit shows NO RECORD so nothing slips through.',
       'Log tab: one row per visit: date, horse, service, cost. Pick the horse and service from the drop-down lists.',
       'Summary and Due tabs show what is overdue or due soon. Recall tab: pick an owner to get their list with a message you can copy. Barn Recall lists everything that needs action.',
       'Cost tab shows the last 12 calendar months per horse and the planned monthly set-aside you could charge or save.'],
      ['Settings tab: the As-of date is =TODAY() so the sheet follows the calendar. The sample log is dated up to 2026-12-03; to see the sample as designed, type 2026-12-03 in the As-of cell. Delete the sample rows before using your own data.',
       'Next due = last logged visit + the service interval. The Due soon window (days) is on Settings.',
       'The planned yearly cost per horse = typical cost x (365 / interval) for each service marked Y. The costs are placeholders: replace them with your own prices.',
       'Capacity: 40 horses, 8 services, 600 log rows.'])
    st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 36; st.column_dimensions['C'].width = 18; st.column_dimensions['D'].width = 60
    bk.banner(st, 'Settings', 'Yellow = your inputs.', 2)
    bk.label(st, 6, 2, 'As-of date', bold=False); bk.inp(st, 6, 3, fixed_date if fixed_date else '=TODAY()', DATE)
    st.cell(6, 4, 'Type a date to freeze the report, or leave =TODAY().').font = Font(name=FONT, size=9, italic=True, color='6B7280')
    bk.label(st, 7, 2, 'Due soon window (days)', bold=False); bk.inp(st, 7, 3, 14, '0')
    sv = bk.sheet('Services'); bk.banner(sv, 'Services', 'Names, interval in days and typical cost. Up to 8.', 2); sv.column_dimensions['A'].width = 3
    bk.table(sv, 6, 2, ['Service', 'Interval (days)', 'Typical cost per visit'], [list(s) for s in SERV], widths=[34, 16, 20], fmts={1: '0', 2: MONEY0}, freeze=False)
    # Horses
    hs = bk.sheet('Horses'); bk.banner(hs, 'Horses', 'One row per horse. Type Y under each service the horse uses.', 1)
    hs.cell(4, 5, 'Yearly cost per service if used:').font = Font(name=FONT, size=9, italic=True, color='6B7280')
    for i in range(8):
        bk.calc(hs, 4, 6 + i, '=IFERROR(IF(Services!C%d>0,Services!D%d*365/Services!C%d,0),0)' % ((7 + i,) * 3), MONEY0)
    hdr = ['Horse', 'Owner', 'Contact', 'Stall', 'Notes'] + ['=IF(Services!B%d="","",Services!B%d)' % (7 + i, 7 + i) for i in range(8)] + ['Planned cost per year', 'Planned set-aside per month']
    rows = []
    for (n, o, c, s, shoe, last) in HORSES:
        marks = []
        for i in range(8):
            uses = (i in last) or (i == 0 and shoe == 'trim') or (i == 1 and shoe == 'shoes')
            marks.append('Y' if uses else None)
        rows.append([n, o, c, s, None] + marks)
    bk.table(hs, 5, 1, hdr, rows, widths=[16, 20, 22, 7, 16] + [13] * 8 + [14, 14], fmts={13: MONEY0, 14: MONEY0},
             formulas={13: '=IF(A{r}="","",SUMPRODUCT((F{r}:M{r}="Y")*F$4:M$4))', 14: '=IF(A{r}="","",N{r}/12)'}, extra=34, validations={i: ['Y'] for i in range(5, 13)})
    # Log
    lg = bk.sheet('Log'); bk.banner(lg, 'Visit log', 'One row per visit.', 1)
    log = []
    for hi, (n, o, c, s, shoe, last) in enumerate(HORSES):
        for si, ago in last.items():
            if ago is None: continue
            iv = SERV[si][1]; k = 0; a = ago
            while a <= 400:
                cost = SERV[si][2] + ((hi + k) % 3) * 5
                log.append([ASOF - datetime.timedelta(days=a), n, SERV[si][0], cost, None]); a += iv; k += 1
    log.sort(key=lambda x: (x[0], x[1]))
    bk.table(lg, 5, 1, ['Date', 'Horse', 'Service', 'Cost', 'Notes'], log, widths=[14, 18, 28, 12, 34], fmts={0: DATE, 3: MONEY}, extra=600 - len(log), validations={1: 'Horses!$A$6:$A$45', 2: 'Services!$B$7:$B$14'})
    # Items (long calc table)
    it = bk.sheet('Due List'); bk.banner(it, 'Due list (calculated)', 'One row for every horse and service. Do not type here.', 1)
    bk.head(it, 5, 1, ['#', 'Horse', 'Owner', 'Service', 'Uses?', 'Last done', 'Interval', 'Next due', 'Days left', 'Status', 'Barn item #', 'Owner item #', 'Typical cost'], [6, 16, 20, 26, 8, 14, 10, 14, 10, 14, 11, 11, 12])
    ASOFC = 'Settings!$C$6'
    for k in range(320):
        r = 6 + k; hi = 'INT((A%d-1)/8)+1' % r; si = 'MOD(A%d-1,8)+1' % r
        F = ['=ROW()-5', '=INDEX(Horses!$A$6:$A$45,%s)&""' % hi, '=IF(B{r}="","",INDEX(Horses!$B$6:$B$45,%s)&"")' % hi, '=INDEX(Services!$B$7:$B$14,%s)&""' % si,
             '=IF(OR(B{r}="",D{r}=""),"",IF(INDEX(Horses!$F$6:$M$45,%s,%s)="Y","Y",""))' % (hi, si),
             '=IF(E{r}="","",SUMPRODUCT(MAX((Log!$B$6:$B$605=B{r})*(Log!$C$6:$C$605=D{r})*Log!$A$6:$A$605)))', '=IF(E{r}="","",INDEX(Services!$C$7:$C$14,%s))' % si,
             '=IF(E{r}="","",IF(F{r}=0,%s,F{r}+G{r}))' % ASOFC, '=IF(E{r}="","",H{r}-%s)' % ASOFC,
             '=IF(E{r}="","",IF(F{r}=0,"NO RECORD",IF(I{r}<0,"OVERDUE",IF(I{r}<=Settings!$C$7,"DUE SOON","OK"))))',
             '=IF(OR(J{r}="NO RECORD",J{r}="OVERDUE",J{r}="DUE SOON"),MAX(K$5:K%d)+1,"")' % (r - 1),
             '=IF(AND(K{r}<>"",C{r}=Recall!$C$5),MAX(L$5:L%d)+1,"")' % (r - 1), '=IF(E{r}="","",INDEX(Services!$D$7:$D$14,%s))' % si]
        fm = [None, None, None, None, None, DATE, '0', DATE, '0', None, '0', '0', MONEY0]
        for j, f in enumerate(F):
            c = bk.calc(it, r, 1 + j, f.replace('{r}', str(r)), fm[j])
    it.freeze_panes = 'A6'
    it.conditional_formatting.add('J6:J325', FormulaRule(formula=['OR(J6="OVERDUE",J6="NO RECORD")'], fill=fill('FEE2E2'), font=Font(color='B91C1C', bold=True)))
    it.conditional_formatting.add('J6:J325', FormulaRule(formula=['J6="DUE SOON"'], fill=fill('FEF3C7'), font=Font(color='92400E', bold=True)))
    # Due matrix
    du = bk.sheet('Due'); bk.banner(du, 'Next due by horse', 'Red = overdue or no record, amber = due soon.', 1)
    labs = ['Horse', 'Owner'] + ['=IF(Services!B%d="","",Services!B%d)' % (7 + i, 7 + i) for i in range(8)] + ['=IF(Services!B%d="","","days: "&Services!B%d)' % (7 + i, 7 + i) for i in range(8)] + ['Overdue / no record', 'Due soon']
    bk.head(du, 5, 1, labs, [16, 20] + [14] * 8 + [11] * 8 + [12, 10])
    for h in range(40):
        r = 6 + h
        bk.calc(du, r, 1, '=IF(Horses!A%d="","",Horses!A%d)' % (r, r)); bk.calc(du, r, 2, '=IF(A%d="","",Horses!B%d&"")' % (r, r))
        for s in range(8):
            idx = h * 8 + s + 1
            bk.calc(du, r, 3 + s, '=IF(OR($A%d="",INDEX(\'Due List\'!$E$6:$E$325,%d)<>"Y"),"",INDEX(\'Due List\'!$H$6:$H$325,%d))' % (r, idx, idx), DATE)
            bk.calc(du, r, 11 + s, '=IF(%s%d="","",INDEX(\'Due List\'!$I$6:$I$325,%d))' % (CL(3 + s), r, idx), '0')
        bk.calc(du, r, 19, '=IF(A%d="","",COUNTIFS(\'Due List\'!$B$6:$B$325,A%d,\'Due List\'!$J$6:$J$325,"OVERDUE")+COUNTIFS(\'Due List\'!$B$6:$B$325,A%d,\'Due List\'!$J$6:$J$325,"NO RECORD"))' % (r, r, r), '0')
        bk.calc(du, r, 20, '=IF(A%d="","",COUNTIFS(\'Due List\'!$B$6:$B$325,A%d,\'Due List\'!$J$6:$J$325,"DUE SOON"))' % (r, r), '0')
    du.freeze_panes = 'C6'
    du.conditional_formatting.add('C6:J45', FormulaRule(formula=['AND(ISNUMBER(K6),K6<0)'], fill=fill('FEE2E2'), font=Font(color='B91C1C', bold=True)))
    du.conditional_formatting.add('C6:J45', FormulaRule(formula=['AND(ISNUMBER(K6),K6>=0,K6<=Settings!$C$7)'], fill=fill('FEF3C7'), font=Font(color='92400E', bold=True)))
    # Recall (per owner)
    rc = bk.sheet('Recall'); bk.banner(rc, 'Recall list for one owner', 'Pick the owner. Copy the messages into text or WhatsApp.', 2)
    rc.column_dimensions['A'].width = 3
    bk.label(rc, 5, 2, 'Owner', bold=True); bk.inp(rc, 5, 3, 'Dana Reyes'); rc.column_dimensions['C'].width = 20
    dv = DataValidation(type='list', formula1='Horses!$B$6:$B$45', allow_blank=True); rc.add_data_validation(dv); dv.add('C5')
    bk.head(rc, 8, 2, ['#', 'Horse', 'Service', 'Next due', 'Days left', 'Status', 'Message to send'], [6, 20, 26, 14, 10, 14, 100])
    def pick(col, key, n): return "IFERROR(INDEX('Due List'!$%s$6:$%s$325,MATCH(%s,'Due List'!$%s$6:$%s$325,0)),\"\")" % (col, col, n, key, key)
    for n in range(1, 21):
        r = 8 + n; rc.cell(r, 2, n)
        for j, (col, fm) in enumerate([('B', None), ('D', None), ('H', DATE), ('I', '0'), ('J', None)]):
            bk.calc(rc, r, 3 + j, '=' + pick(col, 'L', '$B%d' % r), fm)
        bk.calc(rc, r, 8, '=IF(C%d="","","Hi "&$C$5&", "&C%d&IF(G%d="NO RECORD"," has no "&D%d&" on file. Please send the date or let us book it.",IF(F%d<0," is overdue for "&D%d&" ("&-F%d&" days). Can we book it?"," is due for "&D%d&" in "&F%d&" days ("&TEXT(E%d,"mmm d")&"). Shall we book it?")))' % (r, r, r, r, r, r, r, r, r, r))
        rc.cell(r, 2).font = Font(name=FONT, size=10)
    rc.cell(29, 2, 'Shows up to 20 items for the chosen owner. Items are overdue, due soon or have no record.').font = Font(name=FONT, size=9, italic=True, color='6B7280')
    # Barn recall
    br = bk.sheet('Barn Recall'); bk.banner(br, 'Everything that needs action', 'All horses, in barn order. Up to 60 items.', 2); br.column_dimensions['A'].width = 3
    bk.head(br, 6, 2, ['#', 'Horse', 'Owner', 'Service', 'Next due', 'Days left', 'Status', 'Typical cost'], [6, 16, 20, 26, 14, 10, 14, 12])
    for n in range(1, 61):
        r = 6 + n; br.cell(r, 2, n).font = Font(name=FONT, size=10)
        for j, (col, fm) in enumerate([('B', None), ('C', None), ('D', None), ('H', DATE), ('I', '0'), ('J', None), ('M', MONEY0)]):
            bk.calc(br, r, 3 + j, '=' + pick(col, 'K', '$B%d' % r), fm)
    br.conditional_formatting.add('H7:H66', FormulaRule(formula=['OR(H7="OVERDUE",H7="NO RECORD")'], fill=fill('FEE2E2'), font=Font(color='B91C1C', bold=True)))
    br.conditional_formatting.add('H7:H66', FormulaRule(formula=['H7="DUE SOON"'], fill=fill('FEF3C7'), font=Font(color='92400E', bold=True)))
    # Cost
    co = bk.sheet('Cost'); bk.banner(co, 'Cost per horse: last 12 calendar months and smoothed set-aside', 'Actual bills are lumpy; the set-aside column is the same cost spread evenly.', 1)
    hd = ['Horse', 'Owner'] + ['=EDATE(DATE(YEAR(Settings!$C$6),MONTH(Settings!$C$6),1),%d)' % (-11 + k) for k in range(12)] + ['Actual 12 months', 'Actual monthly average', 'Planned per year', 'Planned set-aside per month', 'Actual minus planned']
    bk.head(co, 6, 1, hd, [16, 20] + [10] * 12 + [14, 14, 14, 16, 14])
    for k in range(12): co.cell(6, 3 + k).number_format = 'mmm yy'
    for h in range(40):
        r = 7 + h; hr = 6 + h
        bk.calc(co, r, 1, '=IF(Horses!A%d="","",Horses!A%d)' % (hr, hr)); bk.calc(co, r, 2, '=IF(A%d="","",Horses!B%d&"")' % (r, hr))
        for k in range(12):
            c = CL(3 + k)
            bk.calc(co, r, 3 + k, '=IF($A%d="","",SUMIFS(Log!$D$6:$D$605,Log!$B$6:$B$605,$A%d,Log!$A$6:$A$605,">="&%s$6,Log!$A$6:$A$605,"<"&EDATE(%s$6,1)))' % (r, r, c, c), MONEY0)
        bk.calc(co, r, 15, '=IF($A%d="","",SUM(C%d:N%d))' % (r, r, r), MONEY0, bold=True); bk.calc(co, r, 16, '=IF($A%d="","",O%d/12)' % (r, r), MONEY0)
        bk.calc(co, r, 17, '=IF($A%d="","",Horses!N%d)' % (r, hr), MONEY0); bk.calc(co, r, 18, '=IF($A%d="","",Horses!O%d)' % (r, hr), MONEY0); bk.calc(co, r, 19, '=IF($A%d="","",O%d-Q%d)' % (r, r, r), MONEY0)
    bk.label(co, 47, 1, 'TOTAL', bold=True)
    for k in range(3, 20):
        if k == 16 and False: continue
        bk.calc(co, 47, k, '=SUM(%s7:%s46)' % (CL(k), CL(k)), MONEY0, bold=True)
    co.freeze_panes = 'C7'; bk.cf_neg(co, 'S7:S46')
    # Summary
    sm = bk.sheet('Summary'); bk.banner(sm, 'Barn summary', 'What needs attention today.', 2); sm.column_dimensions['A'].width = 3
    kp = [('Horses on file', '=COUNTIF(Horses!A6:A45,"?*")', '0'), ('OVERDUE items', "=COUNTIF('Due List'!J6:J325,\"OVERDUE\")", '0'), ('NO RECORD items', "=COUNTIF('Due List'!J6:J325,\"NO RECORD\")", '0'),
          ('DUE SOON items', "=COUNTIF('Due List'!J6:J325,\"DUE SOON\")", '0'), ('Spent, last 12 months', '=Cost!O47', MONEY0), ('Planned set-aside per month (barn)', '=Cost!R47', MONEY0)]
    for i, (lab, fx, fmt) in enumerate(kp): bk.kpi(sm, 5 + 3 * (i // 3), 2 + 2 * (i % 3), lab, fx, fmt, span=2)
    for c in 'BCDEFG': sm.column_dimensions[c].width = 16
    bk.head(sm, 12, 2, ['Service', 'Overdue + no record', 'Due soon', 'OK'], None)
    for i in range(8):
        r = 13 + i; bk.calc(sm, r, 2, '=Services!B%d&""' % (7 + i))
        bk.calc(sm, r, 3, "=COUNTIFS('Due List'!$D$6:$D$325,B%d,'Due List'!$J$6:$J$325,\"OVERDUE\")+COUNTIFS('Due List'!$D$6:$D$325,B%d,'Due List'!$J$6:$J$325,\"NO RECORD\")" % (r, r), '0')
        bk.calc(sm, r, 4, "=COUNTIFS('Due List'!$D$6:$D$325,B%d,'Due List'!$J$6:$J$325,\"DUE SOON\")" % r, '0'); bk.calc(sm, r, 5, "=COUNTIFS('Due List'!$D$6:$D$325,B%d,'Due List'!$J$6:$J$325,\"OK\")" % r, '0')
    bk.bar(sm, 'H4', 'Items by service', Reference(sm, min_col=2, min_row=13, max_row=20), [Reference(sm, min_col=3, min_row=12, max_row=20), Reference(sm, min_col=4, min_row=12, max_row=20)], w=15, h=8, horizontal=True, stacked=True, colors=['EF4444', 'F59E0B'])
    bk.head(sm, 23, 2, ['Month', 'Barn spend'], None)
    for k in range(12):
        r = 24 + k; bk.calc(sm, r, 2, '=Cost!%s6' % CL(3 + k), 'mmm yy'); bk.calc(sm, r, 3, '=Cost!%s47' % CL(3 + k), MONEY0)
    bk.bar(sm, 'H22', 'Barn spend per month (actual)', Reference(sm, min_col=2, min_row=24, max_row=35), Reference(sm, min_col=3, min_row=23, max_row=35), w=15, h=8)
    # ---- checks (only for the fixed-date build)
    if fixed_date:
        status = {}; per = {}
        for hi, (n, o, c, s, shoe, last) in enumerate(HORSES):
            for si in range(8):
                uses = (si in last) or (si == 0 and shoe == 'trim') or (si == 1 and shoe == 'shoes')
                if not uses: continue
                ago = last.get(si, 'x'); iv = SERV[si][1]
                if ago is None or (ago == 'x'): stt = 'NO RECORD'; dl = 0
                else: dl = iv - ago; stt = 'OVERDUE' if dl < 0 else ('DUE SOON' if dl <= 14 else 'OK')
                status[(n, si)] = (stt, dl)
        cnt = lambda s: sum(1 for v in status.values() if v[0] == s)
        bk.check('Summary', 'B6', len(HORSES)); bk.check('Summary', 'D6', cnt('OVERDUE')); bk.check('Summary', 'F6', cnt('NO RECORD')); bk.check('Summary', 'B9', cnt('DUE SOON'))
        # Biscuit, Farrier shoes (service 1): 40 days ago, 49 interval -> 9 days left, due soon. Due List row = (horse0*8 + 1) + 5
        r = 6 + 0 * 8 + 1; bk.check('Due List', 'I%d' % r, status[('Biscuit', 1)][1]); bk.check('Due List', 'J%d' % r, status[('Biscuit', 1)][0])
        r = 6 + 4 * 8 + 2; bk.check('Due List', 'J%d' % r, 'NO RECORD')   # Willow dental
        r = 6 + 1 * 8 + 2; bk.check('Due List', 'J%d' % r, status[('Atlas', 2)][0]); bk.check('Due List', 'I%d' % r, status[('Atlas', 2)][1])
        # Planned per year Biscuit
        def planned(n):
            h = [x for x in HORSES if x[0] == n][0]; t = 0
            for si in range(8):
                if (n, si) in status: t += SERV[si][2] * 365 / SERV[si][1]
            return t
        bk.check('Horses', 'N6', planned('Biscuit')); bk.check('Horses', 'O6', planned('Biscuit') / 12)
        # actual 12 months (Jan 1 2026 .. Dec 31 2026) for Biscuit and the barn
        lo, hi_ = D(2026, 1, 1), D(2027, 1, 1)
        act = lambda n=None: sum(x[3] for x in log if lo <= x[0] < hi_ and (n is None or x[1] == n))
        bk.check('Cost', 'O7', act('Biscuit')); bk.check('Cost', 'O47', act()); bk.check('Cost', 'N7', sum(x[3] for x in log if x[1] == 'Biscuit' and D(2026, 12, 1) <= x[0] < D(2027, 1, 1)))
        # recall list for Dana Reyes: Biscuit + Atlas attention items in barn order
        dana = [(n, SERV[si][0]) for (n, si), v in status.items() if v[0] != 'OK' and [x for x in HORSES if x[0] == n][0][1] == 'Dana Reyes']
        bk.check('Recall', 'C9', dana[0][0]); bk.check('Recall', 'D9', dana[0][1]); bk.check('Recall', 'C%d' % (8 + len(dana)), dana[-1][0]); bk.check('Recall', 'C%d' % (9 + len(dana)), None)
        allitems = [(n, SERV[si][0]) for (n, si), v in status.items() if v[0] != 'OK']
        bk.check('Barn Recall', 'C%d' % (6 + len(allitems)), allitems[-1][0]); bk.check('Barn Recall', 'D%d' % (6 + len(allitems)), [x for x in HORSES if x[0] == allitems[-1][0]][0][1]); bk.check('Barn Recall', 'C%d' % (7 + len(allitems)), None)
        bk.check('Due', 'S10', sum(1 for (n, si), v in status.items() if n == 'Willow' and v[0] in ('OVERDUE', 'NO RECORD'))); bk.check('Due', 'T6', sum(1 for (n, si), v in status.items() if n == 'Biscuit' and v[0] == 'DUE SOON'))
    p = bk.save(OUT); META.append(dict(id=bid, file=p, checks=bk.checks, na_ok=[])); return bk
c07(); c09(ASOF, 'HoofVetRecall_test'); c09(None, 'HoofVetRecall')
json.dump(META, open('meta_lanec2.json', 'w'))
print('built', [m['id'] for m in META])
