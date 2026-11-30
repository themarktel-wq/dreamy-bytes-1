"""Builds Tech-Pay-and-Productivity-Calculator.xlsx with the shared sheets framework (tools/sheets/xl.py).  Run: python3 build_xlsx.py"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '../../../../../tools/sheets')))
from xl import *

OUT = os.path.abspath(os.path.join(HERE, '..'))
FILE = os.path.join(OUT, 'Tech-Pay-and-Productivity-Calculator.xlsx')
b = Book('tech-pay-productivity', 'Tech Pay and Productivity Calculator', '#b91c1c', 24,
         'Test hourly, flat-rate and hybrid technician pay on your own numbers before you change anything')
b.start('A workbook for auto repair shop owners and managers who are thinking about how to pay technicians. Enter your labor rate, clocked hours and the terms of up to four pay plans, and it shows for each plan what the technician earns, what the shop keeps and what share of labor revenue goes to pay, at your usual efficiency and at a range of efficiency levels. A scenario block shows the effect of raising your labor rate or pay by a percentage.',
        ['On the Inputs sheet enter your labor rate, the clocked hours per technician per week, your usual efficiency (hours billed / hours clocked), payroll burden and weeks worked per year.',
         'Still on Inputs, enter the terms of each pay plan: an hourly wage, a flat-rate amount per billed hour, a hybrid (hourly base plus a bonus for each billed hour above clocked hours) and a flat rate with an hourly guarantee.',
         'On the Compare sheet read tech pay, shop cost, shop margin and pay as a share of revenue for each plan, plus the efficiency levels where the plans cross over.',
         'On the Efficiency sheet change the efficiency levels (yellow) to see how pay and shop margin move for each plan. On the Compare sheet enter a percentage rise in labor rate and in pay to see the scenario.'],
        ['There are no market wage figures in this workbook. Every number in the sample (rate, wages, bonus, burden, efficiency) is a fictional example: enter your own. Nothing here is a recommendation of any pay level or plan.',
         'Efficiency = hours billed / hours clocked. Billed hours = clocked hours x efficiency. Labor revenue = billed hours x labor rate. Parts, tax and other shop costs are not included.',
         'Shop margin here = labor revenue - tech pay x (1 + payroll burden). It is the margin on that technician\'s labor only, not the shop\'s profit.',
         'Overtime rules, minimum wage rules and what a flat-rate plan must guarantee differ by location: check your local rules before changing a pay plan. This is a planning tool, not legal, tax or accounting advice.'])

# ---------------- Inputs
I = b.sheet('Inputs', '6B7280'); b.banner(I, 'Inputs', 'Yellow cells are yours to change. Sample numbers are fictional examples', 2)
I.column_dimensions['A'].width = 3; I.column_dimensions['B'].width = 58; I.column_dimensions['C'].width = 16; I.column_dimensions['D'].width = 62
def row(r, lab, v, fmt, note='', inp=True):
    b.label(I, r, 2, lab, bold=False)
    (b.inp if inp else b.calc)(I, r, 3, v, fmt); I.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
b.label(I, 4, 2, 'The shop', size=12, color=b.accent)
row(5, 'Labor rate charged to customers ($ per billed hour)', 150, MONEY, 'Your own rate')
row(6, 'Clocked (paid) hours per technician per week', 40, '0.0', '')
row(7, 'Usual efficiency (hours billed / hours clocked)', 0.95, PCT, 'For example 100% means billed hours equal clocked hours')
row(8, 'Payroll burden on pay (%)', 0.12, PCT, 'Employer taxes and benefits as a % of pay')
row(9, 'Weeks worked per year', 50, '0', 'Used for annual figures')
b.label(I, 10, 2, 'Pay plans', size=12, color=b.accent)
row(11, 'Plan 1 Hourly: wage per clocked hour ($)', 28, MONEY, 'Pay = wage x clocked hours')
row(12, 'Plan 2 Flat rate: pay per billed hour ($)', 25, MONEY, 'Pay = rate x billed hours')
row(13, 'Plan 3 Hybrid: hourly base per clocked hour ($)', 20, MONEY, 'Pay = base x clocked hours + bonus x billed hours above clocked hours')
row(14, 'Plan 3 Hybrid: bonus per billed hour above clocked hours ($)', 22, MONEY, 'Paid only when billed hours exceed clocked hours')
row(15, 'Plan 4 Flat rate with guarantee: guaranteed hourly ($)', 18, MONEY, 'Pay = the higher of flat-rate pay and guarantee x clocked hours')
row(16, 'Plan 4 Flat rate with guarantee: pay per billed hour ($)', 26, MONEY, '')
b.label(I, 17, 2, 'Scenario', size=12, color=b.accent)
row(18, 'Scenario: raise labor rate by (%)', 0.05, PCT, 'Example only')
row(19, 'Scenario: raise pay (all plans) by (%)', 0.08, PCT, 'Example only')
b.label(I, 20, 2, 'Worked out from the above', size=12, color=b.accent)
row(21, 'Billed hours per technician per week', '=C6*C7', '0.00', '', inp=False)
row(22, 'Labor revenue per technician per week', '=C21*C5', MONEY, '', inp=False)

# ---------------- Compare
PLANS = ['Plan 1: Hourly', 'Plan 2: Flat rate', 'Plan 3: Hybrid (base + bonus)', 'Plan 4: Flat rate with guarantee']
C = b.sheet('Compare'); b.banner(C, 'Compare pay plans', 'Per technician, per week, at your usual efficiency (Inputs sheet)', 1)
pay = ['=Inputs!$C$11*Inputs!$C$6', '=Inputs!$C$12*Inputs!$C$21', '=Inputs!$C$13*Inputs!$C$6+Inputs!$C$14*MAX(0,Inputs!$C$21-Inputs!$C$6)', '=MAX(Inputs!$C$16*Inputs!$C$21,Inputs!$C$15*Inputs!$C$6)']
cf = {1: None, 2: '=IF(Inputs!$C$6>0,B{r}/Inputs!$C$6,"")', 3: '=IF(Inputs!$C$21>0,B{r}/Inputs!$C$21,"")', 4: '=B{r}*(1+Inputs!$C$8)', 5: '=Inputs!$C$22', 6: '=F{r}-E{r}',
      7: '=IF(F{r}>0,G{r}/F{r},"")', 8: '=IF(F{r}>0,B{r}/F{r},"")', 9: '=B{r}*Inputs!$C$9', 10: '=G{r}*Inputs!$C$9'}
# pay formulas differ per row, so write the table with placeholders then set column B per row
c0, c1 = b.table(C, 5, 1, ['Pay plan', 'Tech pay per week', 'Pay per clocked hour', 'Pay per billed hour', 'Shop cost per week (pay + burden)', 'Labor revenue per week', 'Shop margin per week', 'Shop margin %', 'Pay as % of revenue', 'Tech pay per year', 'Shop margin per year'],
                 [[p] for p in PLANS], [34, 14, 14, 14, 17, 15, 15, 12, 13, 15, 16], {1: MONEY, 2: MONEY, 3: MONEY, 4: MONEY, 5: MONEY, 6: MONEY, 7: PCT, 8: PCT, 9: MONEY0, 10: MONEY0},
                 {k: v for k, v in cf.items() if v}, extra=0)
assert (c0, c1) == (6, 9)
for k, fm in enumerate(pay):
    x = C.cell(6 + k, 2, fm); x.fill = fill('F3F4F6'); x.number_format = MONEY; x.font = Font(name=FONT, size=10); x.border = BOX
C.row_dimensions[5].height = 48
b.label(C, 11, 1, 'Where the plans cross over', size=12, color=b.accent)
kp = [(12, 'Efficiency where flat rate (Plan 2) pays the same as hourly (Plan 1)', '=IF(Inputs!C12>0,Inputs!C11/Inputs!C12,"")', PCT),
      (13, 'Efficiency below which the Plan 4 guarantee applies', '=IF(Inputs!C16>0,Inputs!C15/Inputs!C16,"")', PCT),
      (14, 'Efficiency above which hybrid (Plan 3) beats hourly (Plan 1)', '=IF(Inputs!C14<=0,"",IF(Inputs!C13>=Inputs!C11,"Hybrid base is at least the hourly wage: pays more at every efficiency",1+(Inputs!C11-Inputs!C13)/Inputs!C14))', PCT)]
for r, lab, fm, fmt in kp:
    b.label(C, r, 1, lab, bold=False); C.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3); b.calc(C, r, 4, fm, fmt, bold=True)
b.label(C, 16, 1, 'Scenario: raise labor rate and pay', size=12, color=b.accent)
s0, s1 = b.table(C, 17, 1, ['Pay plan', 'Tech pay per week in scenario', 'Labor revenue per week in scenario', 'Shop margin per week in scenario', 'Shop margin % in scenario', 'Change in margin vs now'], [[p] for p in PLANS],
                 None, {1: MONEY, 2: MONEY, 3: MONEY, 4: PCT, 5: MONEY}, {}, extra=0, freeze=False)
assert (s0, s1) == (18, 21)
for k in range(4):
    r = 18 + k; ra = 6 + k
    for col, fm, fmt in [(2, '=B%d*(1+Inputs!$C$19)' % ra, MONEY), (3, '=F%d*(1+Inputs!$C$18)' % ra, MONEY), (4, '=C%d-B%d*(1+Inputs!$C$8)' % (r, r), MONEY), (5, '=IF(C%d>0,D%d/C%d,"")' % (r, r, r), PCT), (6, '=D%d-G%d' % (r, ra), MONEY)]:
        x = C.cell(r, col, fm); x.fill = fill('F3F4F6'); x.number_format = fmt; x.font = Font(name=FONT, size=10); x.border = BOX
C.row_dimensions[17].height = 48; C.freeze_panes = None
b.cf_neg(C, 'G6:G9'); b.cf_neg(C, 'D18:D21'); b.cf_neg(C, 'F18:F21')

# ---------------- Efficiency
EFF = [0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3]
E = b.sheet('Efficiency'); b.banner(E, 'Efficiency levels', 'Change the yellow efficiency levels to test other cases', 1)
hd = ['Efficiency (billed / clocked)', 'Billed hours', 'Labor revenue'] + ['Tech pay: Plan %d' % i for i in (1, 2, 3, 4)] + ['Shop margin: Plan %d' % i for i in (1, 2, 3, 4)] + ['Margin %%: Plan %d' % i for i in (1, 2, 3, 4)]
ef = {1: '=IF(A{r}="","",Inputs!$C$6*A{r})', 2: '=IF(A{r}="","",B{r}*Inputs!$C$5)',
      3: '=IF(A{r}="","",Inputs!$C$11*Inputs!$C$6)', 4: '=IF(A{r}="","",Inputs!$C$12*Inputs!$C$6*A{r})', 5: '=IF(A{r}="","",Inputs!$C$13*Inputs!$C$6+Inputs!$C$14*MAX(0,Inputs!$C$6*A{r}-Inputs!$C$6))', 6: '=IF(A{r}="","",MAX(Inputs!$C$16*Inputs!$C$6*A{r},Inputs!$C$15*Inputs!$C$6))'}
for k in range(4):
    ef[7 + k] = '=IF($A{r}="","",$C{r}-%s{r}*(1+Inputs!$C$8))' % 'DEFG'[k]
    ef[11 + k] = '=IF(OR($A{r}="",$C{r}=0),"",%s{r}/$C{r})' % 'HIJK'[k]
e0, e1 = b.table(E, 5, 1, hd, [[x] for x in EFF], [16, 11, 13] + [13] * 12, {0: '0%', 1: '0.0', 2: MONEY0, **{i: MONEY0 for i in range(3, 11)}, **{i: PCT for i in range(11, 15)}}, ef, extra=2)
assert (e0, e1) == (6, 15)
E.row_dimensions[5].height = 48; E.freeze_panes = 'B6'
b.cf_neg(E, 'H6:K15')
ch = LineChart(); ch.title = 'Tech pay per week by efficiency level'; ch.style = 12; ch.width, ch.height = 24, 8
for k in range(4): ch.add_data(Reference(E, min_col=4 + k, min_row=5, max_row=13), titles_from_data=True)
ch.set_categories(Reference(E, min_col=1, min_row=6, max_row=13))
for i, s in enumerate(ch.series): s.graphicalProperties.line.solidFill = [b.accent, 'F59E0B', '10B981', '3B82F6'][i]; s.graphicalProperties.line.width = 28000; s.smooth = False
E.add_chart(ch, 'A18')

# ---------------- independent expected values (plain Python)
R, H, e0_, burden, weeks = 150, 40, 0.95, 0.12, 50
W, F, B, X, G, F4 = 28, 25, 20, 22, 18, 26
rr, rp = 0.05, 0.08
def pays(e): return [W * H, F * H * e, B * H + X * max(0, H * e - H), max(F4 * H * e, G * H)]
checks = [('Inputs', 'C21', H * e0_, 1e-12, 'billed'), ('Inputs', 'C22', H * e0_ * R, 1e-12, 'revenue')]
rev0 = H * e0_ * R; P0 = pays(e0_)
for k, p in enumerate(P0):
    r = 6 + k; cost = p * (1 + burden); mg = rev0 - cost
    checks += [('Compare', 'B%d' % r, p, 1e-12, 'pay'), ('Compare', 'C%d' % r, p / H, 1e-12, 'pay/clocked'), ('Compare', 'D%d' % r, p / (H * e0_), 1e-12, 'pay/billed'), ('Compare', 'E%d' % r, cost, 1e-12, 'cost'), ('Compare', 'F%d' % r, rev0, 1e-12, 'rev'),
               ('Compare', 'G%d' % r, mg, 1e-12, 'margin'), ('Compare', 'H%d' % r, mg / rev0, 1e-12, 'margin %'), ('Compare', 'I%d' % r, p / rev0, 1e-12, 'pay %'), ('Compare', 'J%d' % r, p * weeks, 1e-12, 'annual pay'), ('Compare', 'K%d' % r, mg * weeks, 1e-12, 'annual margin')]
    r2_ = 18 + k; sp = p * (1 + rp); srev = rev0 * (1 + rr); smg = srev - sp * (1 + burden)
    checks += [('Compare', 'B%d' % r2_, sp, 1e-12, 'scen pay'), ('Compare', 'C%d' % r2_, srev, 1e-12, 'scen rev'), ('Compare', 'D%d' % r2_, smg, 1e-12, 'scen margin'), ('Compare', 'E%d' % r2_, smg / srev, 1e-12, 'scen margin %'), ('Compare', 'F%d' % r2_, smg - mg, 1e-12, 'scen change')]
checks += [('Compare', 'D12', W / F, 1e-12, 'xover flat/hourly'), ('Compare', 'D13', G / F4, 1e-12, 'guarantee eff'), ('Compare', 'D14', 1 + (W - B) / X, 1e-12, 'xover hybrid')]
for i, e in enumerate(EFF):
    r = 6 + i; rev = H * e * R; ps = pays(e)
    checks += [('Efficiency', 'B%d' % r, H * e, 1e-12, 'billed'), ('Efficiency', 'C%d' % r, rev, 1e-12, 'rev')]
    for k, p in enumerate(ps):
        mg = rev - p * (1 + burden)
        checks += [('Efficiency', '%s%d' % ('DEFG'[k], r), p, 1e-12, 'pay'), ('Efficiency', '%s%d' % ('HIJK'[k], r), mg, 1e-12, 'margin'), ('Efficiency', '%s%d' % ('LMNO'[k], r), mg / rev, 1e-12, 'margin %')]
for ws in b.wb.worksheets:
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
b.wb.active = 2
b.wb.save(FILE)
json.dump({'file': FILE, 'checks': checks, 'P0': P0, 'rev0': rev0}, open(os.path.join(HERE, 'checks.json'), 'w'), indent=1)
print('built', FILE, len(checks), 'checks; pay/week', [round(x, 2) for x in P0], 'revenue', rev0, 'margins', [round(rev0 - p * (1 + burden), 2) for p in P0])
