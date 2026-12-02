"""Builds Fuel-Shock-Break-Even-Sheet.xlsx with the shared sheets framework (tools/sheets/xl.py).  Run: python3 build_xlsx.py"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '../../../../../../tools/sheets')))
from xl import *

OUT = os.path.abspath(os.path.join(HERE, '..'))
FILE = os.path.join(OUT, 'Fuel-Shock-Break-Even-Sheet.xlsx')
b = Book('fuel-shock-break-even', 'Fuel Shock Break-Even Sheet for Delivery Riders', '#c2410c', 19,
         'Type today\'s petrol price: see break-even deliveries, the payout you need, and what a further rise does to your day')
b.start('A workbook for motorbike delivery riders and small rider-fleet owners. Enter the petrol price, how far your bike goes per litre, the distance of a typical delivery (including the ride back), your payout per delivery, bonus, maintenance, phone data and other daily costs. It shows what each delivery really costs, your take-home for a day and a month, how many deliveries you need per day just to break even, and the payout per delivery you would need. A scenario sheet shows what happens if petrol rises by a further 10, 20 or 30 percent, and a grid shows your daily result for 10 to 40 deliveries.',
        ['On the Inputs sheet enter your own numbers in the yellow cells. Amounts are in whatever currency you use (PKR, USD, GBP...): the workbook never converts currencies.',
         'Read the Calc sheet: cost per delivery, daily and monthly take-home at your target number of deliveries, break-even deliveries per day and the payout you would need.',
         'On the Scenarios sheet change the yellow percentages (0, 10, 20, 30 by default) to test other petrol price rises. The grid shows daily take-home for different numbers of deliveries (also yellow, change them freely).',
         'Use the result when you talk to a platform or your riders: for example, "at this petrol price I need X per delivery to break even."'],
        ['ILLUSTRATIVE SAMPLE NUMBERS: every value in the yellow cells is a made-up example, not market data and not a typical rider\'s income. Replace all of them with your own.',
         'Fuel per delivery = distance per delivery / km per litre x petrol price. Maintenance per delivery = maintenance cost per km x distance per delivery. Fixed daily costs = phone data + other daily costs.',
         'The daily bonus is counted only on days when you reach the target number of deliveries.',
         'Break-even deliveries per day = fixed daily costs / (payout - fuel and maintenance per delivery), without any bonus. If the payout does not even cover fuel and maintenance, no number of deliveries can break even and the sheet says so.',
         'This is a planning tool. It does not include tax, the cost of buying the bike, insurance unless you add it to other daily costs, or time spent waiting for orders.'])

# ---------------- Inputs
I = b.sheet('Inputs', '6B7280'); b.banner(I, 'Inputs', 'Yellow cells are yours. The sample numbers are ILLUSTRATIVE examples, not market data', 2)
I.column_dimensions['A'].width = 3; I.column_dimensions['B'].width = 56; I.column_dimensions['C'].width = 16; I.column_dimensions['D'].width = 64
INP = [(5, 'Petrol price per litre', 300, NUM, 'Today\'s price at the pump'), (6, 'Bike distance per litre (km per litre)', 40, '0.0', ''), (7, 'Distance per delivery including the ride back (km)', 8, '0.0', 'Average over a normal day'),
       (8, 'Target deliveries per day', 25, '0', ''), (9, 'Payout per delivery', 150, NUM, 'What the platform or client pays you per delivery'), (10, 'Bonus per day (paid only if you reach the target deliveries)', 300, NUM, 'Enter 0 if none'),
       (11, 'Maintenance and wear cost per km', 2.5, NUM, 'Oil, tyres, chain, repairs spread over distance'), (12, 'Phone data cost per day', 60, NUM, ''), (13, 'Other daily costs', 100, NUM, 'Parking, food, insurance share, rent of bike, etc.'),
       (14, 'Days worked per month', 26, '0', ''), (15, 'Target daily take-home', 2000, NUM, 'What you want to keep per day after costs')]
for r, lab, v, fmt, note in INP:
    b.label(I, r, 2, lab, bold=False); b.inp(I, r, 3, v, fmt); I.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')

# ---------------- Calc
C = b.sheet('Calc'); b.banner(C, 'Calc', 'What a delivery costs and what a day leaves you', 1)
C.column_dimensions['A'].width = 66; C.column_dimensions['B'].width = 20
rows = [
 (5, 'Fuel cost per delivery', '=IF(Inputs!C6>0,Inputs!C7/Inputs!C6*Inputs!C5,"")', NUM),
 (6, 'Maintenance and wear per delivery', '=Inputs!C11*Inputs!C7', NUM),
 (7, 'Fuel and maintenance per delivery (variable cost)', '=IF(ISNUMBER(B5),B5+B6,"")', NUM),
 (8, 'Fixed costs per day (phone data + other)', '=Inputs!C12+Inputs!C13', NUM),
 (9, 'Fixed costs per delivery at the target', '=IF(Inputs!C8>0,B8/Inputs!C8,"")', NUM),
 (10, 'Total cost per delivery at the target', '=IF(AND(ISNUMBER(B7),ISNUMBER(B9)),B7+B9,"")', NUM),
 (11, 'Net per delivery at the target', '=IF(ISNUMBER(B10),Inputs!C9-B10,"")', NUM),
 (12, 'Left from each delivery after fuel and maintenance', '=IF(ISNUMBER(B7),Inputs!C9-B7,"")', NUM),
 (13, 'Fuel as a share of the payout', '=IF(AND(ISNUMBER(B5),Inputs!C9>0),B5/Inputs!C9,"")', PCT),
 (15, 'Take-home per day at the target deliveries (incl. bonus)', '=IF(ISNUMBER(B12),Inputs!C8*B12-B8+Inputs!C10,"")', NUM),
 (16, 'Take-home per month at the target', '=IF(ISNUMBER(B15),B15*Inputs!C14,"")', NUM),
 (17, 'Break-even deliveries per day (no bonus)', '=IF(ISNUMBER(B12),IF(B12>0,B8/B12,"Not reachable: payout is below fuel and maintenance"),"")', '0.00'),
 (18, 'Break-even deliveries per day, rounded up', '=IF(ISNUMBER(B17),ROUNDUP(B17,0),"")', '0'),
 (19, 'Payout per delivery needed to break even at the target (incl. bonus)', '=IF(AND(ISNUMBER(B7),Inputs!C8>0),(B8-Inputs!C10)/Inputs!C8+B7,"")', NUM),
 (20, 'Payout per delivery needed for your target take-home', '=IF(AND(ISNUMBER(B7),Inputs!C8>0),(Inputs!C15+B8-Inputs!C10)/Inputs!C8+B7,"")', NUM),
 (21, 'Extra payout per delivery needed (positive = you need more than you get)', '=IF(ISNUMBER(B20),B20-Inputs!C9,"")', NUM),
]
for r, lab, fm, fmt in rows:
    key = r in (15, 17, 20)
    b.label(C, r, 1, lab, bold=key); b.calc(C, r, 2, fm, fmt, bold=key)
b.cf_neg(C, 'B11:B11'); b.cf_neg(C, 'B15:B16')

# ---------------- Scenarios
S = b.sheet('Scenarios'); b.banner(S, 'Fuel shock scenarios', 'Change the yellow cells to test other petrol rises and delivery counts', 1)
PCTS = [0.0, 0.10, 0.20, 0.30]
hd = ['Petrol price change', 'Petrol price per litre', 'Fuel per delivery', 'Fuel and maintenance per delivery', 'Take-home per day at target', 'Change in daily take-home vs now', 'Break-even deliveries per day', 'Payout needed to break even at target', 'Payout needed for target take-home']
f = {1: '=Inputs!$C$5*(1+A{r})', 2: '=IF(Inputs!$C$6>0,Inputs!$C$7/Inputs!$C$6*B{r},"")', 3: '=IF(ISNUMBER(C{r}),C{r}+Calc!$B$6,"")',
     4: '=IF(ISNUMBER(D{r}),Inputs!$C$8*(Inputs!$C$9-D{r})-Calc!$B$8+Inputs!$C$10,"")', 5: '=IF(AND(ISNUMBER(E{r}),ISNUMBER($E$6)),E{r}-$E$6,"")',
     6: '=IF(ISNUMBER(D{r}),IF(Inputs!$C$9>D{r},Calc!$B$8/(Inputs!$C$9-D{r}),"Not reachable"),"")', 7: '=IF(AND(ISNUMBER(D{r}),Inputs!$C$8>0),(Calc!$B$8-Inputs!$C$10)/Inputs!$C$8+D{r},"")',
     8: '=IF(AND(ISNUMBER(D{r}),Inputs!$C$8>0),(Inputs!$C$15+Calc!$B$8-Inputs!$C$10)/Inputs!$C$8+D{r},"")'}
s0, s1 = b.table(S, 5, 1, hd, [[p] for p in PCTS], [14, 14, 14, 16, 16, 16, 15, 17, 17], {0: '+0%;-0%;0%', 1: NUM, 2: NUM, 3: NUM, 4: NUM, 5: NUM, 6: '0.00', 7: NUM, 8: NUM}, f, extra=0, freeze=False)
assert (s0, s1) == (6, 9)
S.row_dimensions[5].height = 62
b.cf_neg(S, 'E6:F9')
b.label(S, 12, 1, 'Take-home per day for different numbers of deliveries (bonus counted when the target is reached)', size=12, color=b.accent)
DEL = [10, 15, 20, 25, 30, 35, 40]
b.head(S, 13, 1, ['Deliveries per day', '', '', '', ''], None)
for j in range(4):
    x = S.cell(13, 2 + j, '=A%d' % (6 + j)); x.number_format = '"Petrol "+0%;"Petrol "-0%;"Petrol now"'
for i, dd in enumerate(DEL):
    r = 14 + i; b.inp(S, r, 1, dd, '0')
    for j in range(4):
        sr = 6 + j
        b.calc(S, r, 2 + j, '=IF(OR(A%d="",NOT(ISNUMBER($D$%d))),"",A%d*(Inputs!$C$9-$D$%d)-Calc!$B$8+IF(A%d>=Inputs!$C$8,Inputs!$C$10,0))' % (r, sr, r, sr, r), NUM)
for i in range(2):
    r = 21 + i; b.inp(S, r, 1, None, '0')
    for j in range(4):
        b.calc(S, r, 2 + j, '=IF(OR(A%d="",NOT(ISNUMBER($D$%d))),"",A%d*(Inputs!$C$9-$D$%d)-Calc!$B$8+IF(A%d>=Inputs!$C$8,Inputs!$C$10,0))' % (r, 6 + j, r, 6 + j, r), NUM)
S.conditional_formatting.add('B14:E22', CellIsRule(operator='lessThan', formula=['0'], fill=fill('FEE2E2'), font=Font(color='B91C1C', bold=True)))
S.conditional_formatting.add('B14:E22', CellIsRule(operator='greaterThanOrEqual', formula=['Inputs!$C$15'], fill=fill('DCFCE7'), font=Font(color='15803D', bold=True)))
S['A24'] = 'Red = you lose money that day. Green = you reach your target daily take-home (Inputs sheet).'; S['A24'].font = Font(name=FONT, size=9, italic=True, color='6B7280')

# ---------------- independent expected values (plain Python)
petrol, kpl, km, target, payout, bonus, maint, data, other, days, take = 300, 40, 8, 25, 150, 300, 2.5, 60, 100, 26, 2000
def model(petrol):
    fuel = km / kpl * petrol; mnt = maint * km; var = fuel + mnt; fixed = data + other; m = payout - var
    return dict(fuel=fuel, mnt=mnt, var=var, fixed=fixed, m=m, daily=target * m - fixed + bonus, be=fixed / m, beP=(fixed - bonus) / target + var, takeP=(take + fixed - bonus) / target + var)
M0 = model(petrol)
checks = [('Calc', 'B5', M0['fuel'], 1e-12, 'fuel/delivery'), ('Calc', 'B6', M0['mnt'], 1e-12, 'maint/delivery'), ('Calc', 'B7', M0['var'], 1e-12, 'variable'), ('Calc', 'B8', M0['fixed'], 1e-12, 'fixed'), ('Calc', 'B9', M0['fixed'] / target, 1e-12, 'fixed/delivery'),
          ('Calc', 'B10', M0['var'] + M0['fixed'] / target, 1e-12, 'total cost/delivery'), ('Calc', 'B11', payout - M0['var'] - M0['fixed'] / target, 1e-12, 'net/delivery'), ('Calc', 'B12', M0['m'], 1e-12, 'margin'),
          ('Calc', 'B13', M0['fuel'] / payout, 1e-12, 'fuel share'), ('Calc', 'B15', M0['daily'], 1e-12, 'daily'), ('Calc', 'B16', M0['daily'] * days, 1e-12, 'monthly'), ('Calc', 'B17', M0['be'], 1e-12, 'break-even'),
          ('Calc', 'B18', -(-M0['be'] // 1), 0, 'break-even up'), ('Calc', 'B19', M0['beP'], 1e-12, 'payout BE'), ('Calc', 'B20', M0['takeP'], 1e-12, 'payout take'), ('Calc', 'B21', M0['takeP'] - payout, 1e-12, 'payout gap')]
for j, pc in enumerate(PCTS):
    r = 6 + j; M = model(petrol * (1 + pc))
    checks += [('Scenarios', 'B%d' % r, petrol * (1 + pc), 1e-12, 'petrol'), ('Scenarios', 'C%d' % r, M['fuel'], 1e-12, 'fuel'), ('Scenarios', 'D%d' % r, M['var'], 1e-12, 'var'), ('Scenarios', 'E%d' % r, M['daily'], 1e-12, 'daily'),
               ('Scenarios', 'F%d' % r, M['daily'] - M0['daily'], 1e-12, 'change'), ('Scenarios', 'G%d' % r, M['be'], 1e-12, 'BE'), ('Scenarios', 'H%d' % r, M['beP'], 1e-12, 'BE payout'), ('Scenarios', 'I%d' % r, M['takeP'], 1e-12, 'take payout')]
    for i, dd in enumerate(DEL):
        checks.append(('Scenarios', '%s%d' % ('BCDE'[j], 14 + i), dd * M['m'] - M['fixed'] + (bonus if dd >= target else 0), 1e-12, 'grid'))
for ws in b.wb.worksheets:
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
b.wb.active = 2
b.wb.save(FILE)
json.dump({'file': FILE, 'checks': checks, 'M0': M0}, open(os.path.join(HERE, 'checks.json'), 'w'), indent=1)
print('built', FILE, len(checks), 'checks; fuel/delivery %.2f variable %.2f daily %.2f break-even %.3f payout BE %.2f payout take-home %.2f' % (M0['fuel'], M0['var'], M0['daily'], M0['be'], M0['beP'], M0['takeP']))
