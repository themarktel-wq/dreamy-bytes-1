"""Builds Fuel-Burn-and-Surcharge-Sheet.xlsx with the shared sheets framework (tools/sheets/xl.py).  Run: python3 build_xlsx.py"""
import os, sys, json, datetime as dtm
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '../../../../../../tools/sheets')))
from xl import *
OUT = os.path.abspath(os.path.join(HERE, '..')); FILE = os.path.join(OUT, 'Fuel-Burn-and-Surcharge-Sheet.xlsx')
b = Book('fuel-burn-surcharge', 'Fuel Burn and Surcharge Sheet', '#0369a1', 19, 'Fuel cost per rental hour, margin against fuel price, and the surcharge that holds your target margin')
b.start('A planning sheet for operators who rent powered boats, jet skis or other engine craft by the hour. Enter how much fuel each craft burns per engine hour (measured by you), today\'s fuel price and the price when you set your rates. The sheet shows the fuel cost in every rental hour, your margin now against then, the hourly price you would need to keep your target margin, the surcharge that closes the gap, and the fuel price at which each craft stops making money.',
        ['On the Inputs sheet enter today\'s fuel price per unit (litre or gallon: your choice) and the price per unit when your current rental prices were set.',
         'List each craft type: fuel burn per engine hour, hourly rental price, other variable cost per hour (cleaning, wear, consumables) and your target margin.',
         'Read the Calc sheet: fuel cost per rental hour, margin now and at the baseline price, the price needed for your target, the surcharge per hour and the break-even fuel price.',
         'Use the Scenarios sheet to see margin for fuel prices from -20% to +40%. Use the Log sheet to record fuel purchases with engine hours and check your real burn per hour against your input.'],
        ['Sample craft, prices and fuel purchases are fictional (marked SAMPLE): replace them with your own. Fuel burn varies with load, speed, sea state and engine condition: use your own measured figures.',
         'Fuel cost per hour = burn per hour x fuel price. Margin per hour = hourly price - fuel cost - other variable cost per hour. Price needed for target margin = (fuel cost + other variable cost) / (1 - target margin). Surcharge per hour = price needed - current price, shown as zero when you are already at or above target. Break-even fuel price = (hourly price - other variable cost) / burn per hour.',
         'Logged burn per hour = total fuel bought / total engine hours entered for that craft. It is only as good as the engine hours you record between fill-ups; fill the tank each time for the best result.',
         'The sheet does not model fuel taxes, bulk discounts, trip length, minimum rental charges, staff cost or demand changes when you raise prices. A surcharge is a business decision: check local rules on how surcharges must be shown to customers. This is a planning tool, not financial advice.'])
NC, NL = 8, 60
# ---------------- Inputs
IN = b.sheet('Inputs'); b.banner(IN, 'Inputs', 'Yellow cells are yours. Sample values are examples', 1)
IN.column_dimensions['A'].width = 34; IN.column_dimensions['B'].width = 16; IN.column_dimensions['C'].width = 16; IN.column_dimensions['D'].width = 18; IN.column_dimensions['E'].width = 14; IN.column_dimensions['F'].width = 50
b.label(IN, 5, 1, 'Fuel unit (litre, gallon...)', bold=False); b.inp(IN, 5, 3, 'litre')
b.label(IN, 6, 1, 'Fuel price now (per unit)', bold=False); b.inp(IN, 6, 3, 1.50, MONEY)
b.label(IN, 7, 1, 'Fuel price when rates were set (per unit)', bold=False); b.inp(IN, 7, 3, 1.20, MONEY)
b.label(IN, 8, 1, 'Craft types (up to %d)' % NC, size=12, color=b.accent)
CR = [['Jet ski (SAMPLE)', 15, 70, 12, 0.55], ['Pontoon boat (SAMPLE)', 12, 85, 10, 0.60], ['Skiff (SAMPLE)', 8, 45, 8, 0.60]]
b.table(IN, 10, 1, ['Craft', 'Fuel burn per engine hour (units)', 'Hourly rental price', 'Other variable cost per hour', 'Target margin'], CR, None, {1: '0.0#', 2: MONEY, 3: MONEY, 4: '0%'}, {}, extra=NC - len(CR), freeze=False)
IN.row_dimensions[10].height = 46
I0 = 11
# ---------------- Log
LG = b.sheet('Log'); b.banner(LG, 'Fuel purchase log', 'One line per fill-up. Engine hours = hours run since the previous fill-up of that craft', 1)
d = lambda m, dd: dtm.date(2026, m, dd)
LOG = [[d(5, 3), 'Jet ski (SAMPLE)', 30, 1.45, 2.0], [d(5, 9), 'Jet ski (SAMPLE)', 45, 1.45, 3.0], [d(5, 20), 'Jet ski (SAMPLE)', 60, 1.5, 3.5], [d(5, 4), 'Pontoon boat (SAMPLE)', 40, 1.45, 3.5], [d(5, 18), 'Pontoon boat (SAMPLE)', 60, 1.5, 5.0],
       [d(5, 6), 'Skiff (SAMPLE)', 24, 1.45, 3.0], [d(5, 15), 'Skiff (SAMPLE)', 16, 1.5, 2.2], [d(5, 28), 'Skiff (SAMPLE)', 20, 1.55, 2.4]]
LH = ['Date', 'Craft', 'Fuel bought (units)', 'Price per unit', 'Engine hours run', 'Cost', 'Burn per hour']
lf = {5: '=IF(OR(C{r}="",D{r}=""),"",C{r}*D{r})', 6: '=IF(AND(C{r}<>"",N(E{r})>0),C{r}/E{r},"")'}
l0, l1 = b.table(LG, 5, 1, LH, LOG, [13, 26, 14, 13, 14, 12, 12], {0: DATE, 2: '0.##', 3: MONEY, 4: '0.0#', 5: MONEY, 6: '0.0#'}, lf, extra=NL - len(LOG), validations={1: '=Inputs!$A$11:$A$18'})
LG.row_dimensions[5].height = 40; assert (l0, l1) == (6, 5 + NL)
def LR(c): return 'Log!$%s$%d:$%s$%d' % (c, l0, c, l1)
# ---------------- Calc
CA = b.sheet('Calc'); b.banner(CA, 'Calc', 'Per craft: fuel cost per rental hour, margin now vs baseline, surcharge and break-even fuel price', 1)
CH = ['Craft', 'Fuel cost per hour now', 'Fuel cost per hour at baseline', 'Margin per hour now', 'Margin % now', 'Margin per hour at baseline', 'Margin % at baseline', 'Change in margin (points)', 'Target margin', 'Status', 'Hourly price needed for target', 'Surcharge per hour', 'Break-even fuel price', 'Highest fuel price that holds target', 'Logged burn per hour', 'Logged vs input burn', 'Logged avg price per unit']
b.head(CA, 5, 1, CH, [26, 12, 13, 12, 10, 13, 11, 12, 9, 13, 14, 12, 12, 15, 11, 11, 12])
CA.row_dimensions[5].height = 62
for k in range(NC):
    r = 6 + k; i = I0 + k; A = 'Inputs!A%d' % i; B_ = 'Inputs!B%d' % i; P_ = 'Inputs!C%d' % i; O_ = 'N(Inputs!D%d)' % i
    b.calc(CA, r, 1, '=IF(%s="","",%s)' % (A, A))
    b.calc(CA, r, 2, '=IF(AND(A%d<>"",ISNUMBER(%s)),%s*Inputs!$C$6,"")' % (r, B_, B_), MONEY)
    b.calc(CA, r, 3, '=IF(AND(A%d<>"",ISNUMBER(%s)),%s*Inputs!$C$7,"")' % (r, B_, B_), MONEY)
    b.calc(CA, r, 4, '=IF(AND(ISNUMBER(B%d),ISNUMBER(%s)),%s-B%d-%s,"")' % (r, P_, P_, r, O_), MONEY)
    b.calc(CA, r, 5, '=IF(AND(ISNUMBER(D%d),N(%s)>0),D%d/%s,"")' % (r, P_, r, P_), PCT)
    b.calc(CA, r, 6, '=IF(AND(ISNUMBER(C%d),ISNUMBER(%s)),%s-C%d-%s,"")' % (r, P_, P_, r, O_), MONEY)
    b.calc(CA, r, 7, '=IF(AND(ISNUMBER(F%d),N(%s)>0),F%d/%s,"")' % (r, P_, r, P_), PCT)
    b.calc(CA, r, 8, '=IF(AND(ISNUMBER(E%d),ISNUMBER(G%d)),E%d-G%d,"")' % (r, r, r, r), PCT)
    b.calc(CA, r, 9, '=IF(OR(A%d="",Inputs!E%d=""),"",Inputs!E%d)' % (r, i, i), '0%')
    b.calc(CA, r, 10, '=IF(OR(E%d="",I%d=""),"",IF(E%d<I%d,"Below target","OK"))' % (r, r, r, r))
    b.calc(CA, r, 11, '=IF(AND(ISNUMBER(B%d),ISNUMBER(I%d)),IF(I%d<1,(B%d+%s)/(1-I%d),""),"")' % (r, r, r, r, O_, r), MONEY)
    b.calc(CA, r, 12, '=IF(AND(ISNUMBER(K%d),ISNUMBER(%s)),MAX(0,K%d-%s),"")' % (r, P_, r, P_), MONEY)
    b.calc(CA, r, 13, '=IF(AND(ISNUMBER(%s),N(%s)>0,ISNUMBER(%s)),(%s-%s)/%s,"")' % (B_, B_, P_, P_, O_, B_), MONEY)
    b.calc(CA, r, 14, '=IF(AND(ISNUMBER(%s),N(%s)>0,ISNUMBER(%s),ISNUMBER(I%d)),(%s*(1-I%d)-%s)/%s,"")' % (B_, B_, P_, r, P_, r, O_, B_), MONEY)
    b.calc(CA, r, 15, '=IF(A%d="","",IF(SUMIFS(%s,%s,A%d)>0,SUMIFS(%s,%s,A%d)/SUMIFS(%s,%s,A%d),""))' % (r, LR('E'), LR('B'), r, LR('C'), LR('B'), r, LR('E'), LR('B'), r), '0.00')
    b.calc(CA, r, 16, '=IF(AND(ISNUMBER(O%d),N(%s)>0),O%d/%s-1,"")' % (r, B_, r, B_), '+0.0%;-0.0%;0.0%')
    b.calc(CA, r, 17, '=IF(A%d="","",IF(SUMIFS(%s,%s,A%d)>0,SUMIFS(%s,%s,A%d)/SUMIFS(%s,%s,A%d),""))' % (r, LR('C'), LR('B'), r, LR('F'), LR('B'), r, LR('C'), LR('B'), r), MONEY)
b.cf_formula(CA, 'J6:J13', '$J6="Below target"'); b.cf_formula(CA, 'J6:J13', '$J6="OK"', 'DCFCE7', '15803D'); b.cf_neg(CA, 'H6:H13')
b.label(CA, 15, 1, 'Status compares margin now with your target. A surcharge of zero means you are already at or above target.', bold=False)
CA.freeze_panes = 'B6'
# ---------------- Scenarios
SC = b.sheet('Scenarios'); b.banner(SC, 'Scenarios', 'What a fuel price swing does to margin. Pick a craft; the fuel price change steps (yellow) can be edited', 1)
SC.column_dimensions['A'].width = 30
b.label(SC, 4, 1, 'Craft', bold=False); b.inp(SC, 4, 3, 'Jet ski (SAMPLE)'); dv = DataValidation(type='list', formula1='=Inputs!$A$11:$A$18', allow_blank=True); SC.add_data_validation(dv); dv.add('C4')
for rr, lab, src, fmt in [(5, 'Fuel burn per hour', 'B', '0.0#'), (6, 'Hourly rental price', 'C', MONEY), (7, 'Other variable cost per hour', 'D', MONEY), (8, 'Target margin', 'E', '0%')]:
    b.label(SC, rr, 1, lab, bold=False); b.calc(SC, rr, 3, '=IFERROR(INDEX(Inputs!$%s$11:$%s$18,MATCH($C$4,Inputs!$A$11:$A$18,0)),"")' % (src, src), fmt)
b.head(SC, 10, 1, ['Fuel price change', 'Fuel price', 'Fuel cost per hour', 'Margin per hour', 'Margin %', 'Versus target (points)', 'Surcharge to hold target'], [30, 12, 14, 13, 11, 14, 16])
SC.row_dimensions[10].height = 40
CH_ = [-0.2, -0.1, 0, 0.1, 0.2, 0.3, 0.4]
for k, ch in enumerate(CH_):
    r = 11 + k; b.inp(SC, r, 1, ch, '+0%;-0%;0%')
    b.calc(SC, r, 2, '=IF($C$5="","",Inputs!$C$6*(1+A%d))' % r, MONEY); b.calc(SC, r, 3, '=IF(ISNUMBER(B%d),$C$5*B%d,"")' % (r, r), MONEY)
    b.calc(SC, r, 4, '=IF(AND(ISNUMBER(C%d),ISNUMBER($C$6)),$C$6-C%d-N($C$7),"")' % (r, r), MONEY); b.calc(SC, r, 5, '=IF(AND(ISNUMBER(D%d),N($C$6)>0),D%d/$C$6,"")' % (r, r), PCT)
    b.calc(SC, r, 6, '=IF(AND(ISNUMBER(E%d),ISNUMBER($C$8)),E%d-$C$8,"")' % (r, r), '+0.0%;-0.0%;0.0%')
    b.calc(SC, r, 7, '=IF(AND(ISNUMBER(C%d),ISNUMBER($C$8)),IF($C$8<1,MAX(0,(C%d+N($C$7))/(1-$C$8)-$C$6),""),"")' % (r, r), MONEY)
SC.column_dimensions['C'].width = 20
b.cf_neg(SC, 'F11:F17')
b.label(SC, 20, 1, 'Margin % for every craft at each fuel price change', size=12, color=b.accent)
b.head(SC, 21, 1, ['Craft'] + [''] * 7, None)
for k in range(7):
    c = SC.cell(21, 2 + k, '=A%d' % (11 + k)); c.number_format = '+0%;-0%;0%'; SC.column_dimensions[CL(2 + k)].width = max(SC.column_dimensions[CL(2 + k)].width or 0, 12)
for k in range(NC):
    r = 22 + k; i = I0 + k; b.calc(SC, r, 1, '=IF(Inputs!A%d="","",Inputs!A%d)' % (i, i))
    for j in range(7):
        col = CL(2 + j)
        b.calc(SC, r, 2 + j, '=IF(OR($A%d="",NOT(ISNUMBER(Inputs!B%d)),NOT(ISNUMBER(Inputs!C%d))),"",IF(Inputs!C%d>0,(Inputs!C%d-Inputs!B%d*Inputs!$C$6*(1+%s$21)-N(Inputs!D%d))/Inputs!C%d,""))' % (r, i, i, i, i, i, col, i, i), PCT)
b.cf_formula(SC, 'B22:H29', 'AND(ISNUMBER(B22),B22<0)')
# ---------------- expected values
checks = []; NOW, BASE = 1.50, 1.20
def expc(c):
    nm, burn, price, oth, tg = c; fn = burn * NOW; fb = burn * BASE; mn = price - fn - oth; mb = price - fb - oth; need = (fn + oth) / (1 - tg)
    return dict(nm=nm, fn=fn, fb=fb, mn=mn, pn=mn / price, mb=mb, pb=mb / price, need=need, sur=max(0, need - price), be=(price - oth) / burn, hi=(price * (1 - tg) - oth) / burn, tg=tg, burn=burn, price=price, oth=oth)
E = [expc(c) for c in CR]
for k, e in enumerate(E):
    r = 6 + k
    checks += [('Calc', 'B%d' % r, e['fn'], 1e-12, 'fuel now'), ('Calc', 'C%d' % r, e['fb'], 1e-12, 'fuel base'), ('Calc', 'D%d' % r, e['mn'], 1e-12, 'margin now'), ('Calc', 'E%d' % r, e['pn'], 1e-12, 'margin % now'), ('Calc', 'F%d' % r, e['mb'], 1e-12, 'margin base'), ('Calc', 'G%d' % r, e['pb'], 1e-12, 'margin % base'),
               ('Calc', 'H%d' % r, e['pn'] - e['pb'], 1e-12, 'change'), ('Calc', 'J%d' % r, 'Below target' if e['pn'] < e['tg'] else 'OK', 0, 'status'), ('Calc', 'K%d' % r, e['need'], 1e-12, 'price needed'), ('Calc', 'L%d' % r, e['sur'], 1e-12, 'surcharge'), ('Calc', 'M%d' % r, e['be'], 1e-12, 'break-even fuel'), ('Calc', 'N%d' % r, e['hi'], 1e-12, 'highest fuel')]
for k, nm in enumerate([c[0] for c in CR]):
    mine = [l for l in LOG if l[1] == nm]; u = sum(l[2] for l in mine); h = sum(l[4] for l in mine); cost = sum(l[2] * l[3] for l in mine); r = 6 + k
    checks += [('Calc', 'O%d' % r, u / h, 1e-12, 'logged burn'), ('Calc', 'P%d' % r, u / h / CR[k][1] - 1, 1e-12, 'logged vs input'), ('Calc', 'Q%d' % r, cost / u, 1e-12, 'logged price')]
for k, l in enumerate(LOG): checks += [('Log', 'F%d' % (6 + k), l[2] * l[3], 1e-12, 'log cost'), ('Log', 'G%d' % (6 + k), l[2] / l[4], 1e-12, 'log burn')]
e = E[0]
for k, ch in enumerate(CH_):
    r = 11 + k; fuel = e['burn'] * NOW * (1 + ch); m = e['price'] - fuel - e['oth']
    checks += [('Scenarios', 'B%d' % r, NOW * (1 + ch), 1e-12, 'scn price'), ('Scenarios', 'C%d' % r, fuel, 1e-12, 'scn fuel'), ('Scenarios', 'D%d' % r, m, 1e-12, 'scn margin'), ('Scenarios', 'E%d' % r, m / e['price'], 1e-12, 'scn %'), ('Scenarios', 'F%d' % r, m / e['price'] - e['tg'], 1e-12, 'scn vs tgt'), ('Scenarios', 'G%d' % r, max(0, (fuel + e['oth']) / (1 - e['tg']) - e['price']), 1e-12, 'scn surcharge')]
for k, x in enumerate(E):
    for j, ch in enumerate(CH_):
        checks.append(('Scenarios', '%s%d' % (CL(2 + j), 22 + k), (x['price'] - x['burn'] * NOW * (1 + ch) - x['oth']) / x['price'], 1e-12, 'matrix'))
for ws in b.wb.worksheets:
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
b.wb.active = 1; b.wb.save(FILE)
json.dump({'file': FILE, 'checks': checks}, open(os.path.join(HERE, 'checks.json'), 'w'), indent=1)
print('built', FILE, len(checks), 'checks'); [print(x['nm'], round(x['pn'], 4), round(x['pb'], 4), round(x['need'], 3), round(x['sur'], 3), round(x['be'], 3)) for x in E]
