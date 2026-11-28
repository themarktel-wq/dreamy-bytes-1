"""Builds Pest-Business-Cost-and-Margin-Sheet.xlsx with the shared sheets framework (tools/sheets/xl.py).  Run: python3 build_xlsx.py"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '../../../../../tools/sheets')))
from xl import *

OUT = os.path.abspath(os.path.join(HERE, '..'))
FILE = os.path.join(OUT, 'Pest-Business-Cost-and-Margin-Sheet.xlsx')
b = Book('pest-business-cost-margin', 'Pest Business Cost and Margin Sheet', '#166534', 24,
         'Cost per service, profit per technician-day and break-even customers per route')
b.start('A workbook for small pest control company owners. List your fixed costs (licences, insurance, vehicles, equipment, software, admin, marketing), your technicians with wages and working days, and your service types with price, minutes and chemical cost. It shows the fully loaded cost of a technician-day, cost and profit per service, profit and margin for a typical route day, the price each service needs for your target margin, and how many recurring customers one route needs to break even.',
        ['On the Overhead sheet list every fixed cost and choose Monthly or Annual for each (include vehicles, licences and insurance).',
         'On the Techs sheet list each technician: hourly wage and working days per year. Set payroll burden and paid hours per day on the Inputs sheet.',
         'On the Services sheet list each service type: price, minutes on site, drive minutes and chemical / material cost. Then enter how many of each a technician typically does in one day.',
         'Read the Results sheet: cost per technician-day, profit per technician-day, capacity used, annual figures and break-even customers per route.'],
        ['Fully loaded cost per technician-day = average loaded labor per day + overhead per technician-day. Cost per paid minute = that cost / paid minutes per day.',
         'Service cost = (minutes on site + drive minutes) x cost per paid minute + materials. Price needed = service cost / (1 - target margin).',
         'Annual figures assume every technician-day looks like your typical day: they are planning numbers, not forecasts.',
         'All starting numbers are fictional examples, not industry averages. This workbook is a planning tool, not tax, legal or accounting advice.'])

# ---------------- Inputs
I = b.sheet('Inputs', '6B7280'); b.banner(I, 'Inputs', 'Yellow cells are yours to change. Examples only: use your own numbers', 2)
I.column_dimensions['A'].width = 3; I.column_dimensions['B'].width = 50; I.column_dimensions['C'].width = 16; I.column_dimensions['D'].width = 60
for r, lab, v, fmt, note in [(5, 'Payroll burden on wages (%)', 0.20, PCT, 'Payroll taxes, workers comp, benefits as % of wages (example)'),
                             (6, 'Paid hours per technician-day', 8, '0.0', 'Includes driving and admin time'),
                             (7, 'Target margin on price (%)', 0.30, PCT, 'Profit you want on each service, as % of price (example)')]:
    b.label(I, r, 2, lab, bold=False); b.inp(I, r, 3, v, fmt); I.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
b.label(I, 9, 2, 'Recurring plan for the break-even calculation', size=12, color=b.accent)
for r, lab, v, fmt, note in [(10, 'Price per visit ($)', 95, MONEY, 'Recurring service price (example)'), (11, 'Visits per customer per year', 4, '0', 'Quarterly = 4'), (12, 'Materials per visit ($)', 11, MONEY, 'Chemical cost per visit (example)'),
                             (13, 'Minutes per visit including drive', 45, '0', 'On-site plus drive')]:
    b.label(I, r, 2, lab, bold=False); b.inp(I, r, 3, v, fmt); I.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')

# ---------------- Overhead
OV = b.sheet('Overhead'); b.banner(OV, 'Overhead', 'Fixed costs you pay whether or not a technician is on a job', 1)
OVR = [['State licences and certification', 1800, 'Annual'], ['Liability insurance', 7500, 'Annual'], ['Vehicles (2 trucks: payments, fuel, insurance)', 1700, 'Monthly'], ['Sprayers and equipment', 4200, 'Annual'],
       ['Software and phones', 380, 'Monthly'], ['Office and admin (part-time, loaded)', 18000, 'Annual'], ['Marketing', 500, 'Monthly']]
o0, o1 = b.table(OV, 5, 1, ['Overhead item', 'Amount', 'Monthly or Annual', 'Annual cost'], OVR, [46, 14, 18, 16], {1: MONEY, 3: MONEY0},
                 {3: '=IF(OR(A{r}="",B{r}=""),"",IF(C{r}="Monthly",B{r}*12,B{r}))'}, extra=13, validations={2: ['Monthly', 'Annual']})
assert (o0, o1) == (6, 25)

# ---------------- Techs
T = b.sheet('Techs'); b.banner(T, 'Technicians', 'One row per person who works routes (include yourself if you work a route)', 1)
TECH = [['Tech A', 22, 230], ['Tech B', 20, 230], ['Owner (tech)', 30, 200]]
t0, t1 = b.table(T, 5, 1, ['Name', 'Hourly wage', 'Working days per year', 'Loaded labor cost per year', 'Loaded labor cost per day'], TECH, [24, 13, 14, 18, 18], {1: MONEY, 2: '0', 3: MONEY0, 4: MONEY},
                 {3: '=IF(A{r}="","",B{r}*Inputs!$C$6*C{r}*(1+Inputs!$C$5))', 4: '=IF(A{r}="","",IF(C{r}>0,D{r}/C{r},""))'}, extra=5)
assert (t0, t1) == (6, 13)
T.row_dimensions[5].height = 40

# ---------------- Services
SV = b.sheet('Services'); b.banner(SV, 'Services', 'Service types and what a technician typically does in one day', 1)
SERV = [['Initial treatment', 185, 60, 20, 28, 1], ['Recurring quarterly visit', 95, 30, 15, 11, 4], ['Rodent exclusion check', 140, 45, 15, 22, 1], ['Mosquito treatment', 70, 25, 10, 9, 1]]
SH = ['Service', 'Price', 'Minutes on site', 'Drive minutes', 'Materials cost', 'Typical count per tech-day', 'Total minutes', 'Cost per service', 'Profit per service', 'Margin %', 'Status', 'Price needed for target margin', 'Typical day revenue', 'Typical day minutes']
sf = {6: '=IF(B{r}="","",C{r}+D{r})', 7: '=IF(B{r}="","",G{r}*Results!$B$12+E{r})', 8: '=IF(B{r}="","",B{r}-H{r})', 9: '=IF(B{r}="","",IF(B{r}=0,"",I{r}/B{r}))',
      10: '=IF(B{r}="","",IF(J{r}="","",IF(J{r}<0,"Losing money",IF(J{r}<Inputs!$C$7,"Below target","On target"))))', 11: '=IF(B{r}="","",IF(Inputs!$C$7<1,(G{r}*Results!$B$12+E{r})/(1-Inputs!$C$7),""))',
      12: '=IF(B{r}="","",F{r}*B{r})', 13: '=IF(B{r}="","",F{r}*G{r})'}
s0, s1 = b.table(SV, 5, 1, SH, SERV, [28, 11, 11, 11, 12, 13, 11, 13, 13, 10, 14, 15, 14, 13], {1: MONEY, 2: '0', 3: '0', 4: MONEY, 5: '0.0', 6: '0', 7: MONEY, 8: MONEY, 9: PCT, 11: MONEY, 12: MONEY0, 13: '0'}, sf, extra=8)
assert (s0, s1) == (6, 17)
SV.row_dimensions[5].height = 48; SV.freeze_panes = 'B6'
for txt, col, font in (('Losing money', 'FEE2E2', 'B91C1C'), ('Below target', 'FEF3C7', 'B45309'), ('On target', 'DCFCE7', '15803D')):
    SV.conditional_formatting.add('K6:K17', FormulaRule(formula=['$K6="%s"' % txt], fill=fill(col), font=Font(color=font, bold=True)))

# ---------------- Results
R = b.sheet('Results'); b.banner(R, 'Results', 'Everything updates from Overhead, Techs, Services and Inputs', 1)
R.column_dimensions['A'].width = 58; R.column_dimensions['B'].width = 18
rows = [
 (5, 'Total annual overhead', '=SUM(Overhead!D6:D25)', MONEY0), (6, 'Total technician-days per year', '=SUM(Techs!C6:C13)', '#,##0'), (7, 'Total loaded labor cost per year', '=SUM(Techs!D6:D13)', MONEY0),
 (8, 'Overhead per technician-day', '=IF(B6>0,B5/B6,"")', MONEY), (9, 'Average loaded labor per technician-day', '=IF(B6>0,B7/B6,"")', MONEY), (10, 'Fully loaded cost per technician-day', '=IF(B6>0,B8+B9,"")', MONEY),
 (11, 'Paid minutes per technician-day', '=Inputs!C6*60', '0'), (12, 'Cost per paid minute', '=IF(AND(ISNUMBER(B10),B11>0),B10/B11,0)', '$0.0000'),
 (14, 'Typical day: revenue per technician-day', '=SUM(Services!M6:M17)', MONEY), (15, 'Typical day: materials per technician-day', '=SUMPRODUCT(Services!E6:E17,Services!F6:F17)', MONEY),
 (16, 'Profit per technician-day', '=IF(ISNUMBER(B10),B14-B15-B10,"")', MONEY), (17, 'Margin on typical day', '=IF(AND(ISNUMBER(B16),B14>0),B16/B14,"")', '0.0%'),
 (18, 'Minutes used on a typical day', '=SUM(Services!N6:N17)', '0'), (19, 'Capacity used (of paid minutes)', '=IF(B11>0,B18/B11,"")', '0%'),
 (20, 'Break-even revenue per technician-day', '=IF(AND(ISNUMBER(B10),B14>0,B15<B14),B10/(1-B15/B14),"")', MONEY),
 (22, 'If every technician-day looks like the typical day:', None, None),
 (23, 'Annual revenue', '=IF(B6>0,B14*B6,"")', MONEY0), (24, 'Annual profit', '=IF(AND(ISNUMBER(B16),B6>0),B16*B6,"")', MONEY0),
 (26, 'Break-even customers per route (recurring plan on the Inputs sheet)', None, None),
 (27, 'Contribution per customer per year (visits x (price - materials))', '=Inputs!C11*(Inputs!C10-Inputs!C12)', MONEY),
 (28, 'Technicians with working days', '=COUNTIF(Techs!C6:C13,">0")', '0'), (29, 'Average working days per technician', '=IF(B28>0,B6/B28,"")', '0.0'),
 (30, 'Cost one route must cover per year (fully loaded technician-days)', '=IF(AND(ISNUMBER(B10),ISNUMBER(B29)),B10*B29,"")', MONEY0),
 (31, 'Break-even customers per route', '=IF(AND(ISNUMBER(B30),B27>0),B30/B27,"")', '0.0'),
 (32, 'Customers one route can serve (paid minutes / minutes per visit)', '=IF(AND(ISNUMBER(B29),Inputs!C11*Inputs!C13>0),B11*B29/(Inputs!C11*Inputs!C13),"")', '0.0'),
 (33, 'Break-even as % of route capacity', '=IF(AND(ISNUMBER(B31),ISNUMBER(B32),B32>0),B31/B32,"")', '0%'),
]
for r, lab, f, fmt in rows:
    if f is None: b.label(R, r, 1, lab, size=12, color=b.accent); continue
    key = r in (10, 16, 31)
    b.label(R, r, 1, lab, bold=key); b.calc(R, r, 2, f, fmt, bold=key)
b.cf_neg(R, 'B16:B16'); b.cf_neg(R, 'B24:B24')

# ---------------- independent expected values
ov = sum(a * (12 if p == 'Monthly' else 1) for _, a, p in OVR)
burden, hrs, tgt = 0.20, 8, 0.30
days = sum(d for _, _, d in TECH); labor = sum(w * hrs * d * (1 + burden) for _, w, d in TECH)
ovd, lbd = ov / days, labor / days; cpd = ovd + lbd; paid = hrs * 60; cpm = cpd / paid
checks = [('Results', 'B5', ov, 1e-9, 'overhead'), ('Results', 'B6', days, 0, 'tech-days'), ('Results', 'B7', labor, 1e-9, 'labor'), ('Results', 'B8', ovd, 1e-9, 'ovh/day'), ('Results', 'B9', lbd, 1e-9, 'labor/day'),
          ('Results', 'B10', cpd, 1e-9, 'cost/day'), ('Results', 'B11', paid, 0, 'paid min'), ('Results', 'B12', cpm, 1e-12, 'cost/min')]
for i, (n, w, d) in enumerate(TECH):
    r = 6 + i; checks += [('Techs', 'D%d' % r, w * hrs * d * 1.2, 1e-9, 'tech labor/yr'), ('Techs', 'E%d' % r, w * hrs * 1.2, 1e-9, 'tech labor/day')]
for i, (n, a, p) in enumerate(OVR): checks.append(('Overhead', 'D%d' % (6 + i), a * (12 if p == 'Monthly' else 1), 1e-9, 'annual'))
rev = mats = mins = 0
def status(m): return 'Losing money' if m < 0 else ('Below target' if m < tgt else 'On target')
for i, (n, price, on, dr, mat, cnt) in enumerate(SERV):
    r = 6 + i; tm = on + dr; cost = tm * cpm + mat; prof = price - cost
    checks += [('Services', 'G%d' % r, tm, 0, 'minutes'), ('Services', 'H%d' % r, cost, 1e-9, 'cost'), ('Services', 'I%d' % r, prof, 1e-9, 'profit'), ('Services', 'J%d' % r, prof / price, 1e-9, 'margin'), ('Services', 'K%d' % r, status(prof / price), 0, 'status'),
               ('Services', 'L%d' % r, (tm * cpm + mat) / (1 - tgt), 1e-9, 'price needed'), ('Services', 'M%d' % r, cnt * price, 1e-9, 'day rev'), ('Services', 'N%d' % r, cnt * tm, 0, 'day min')]
    rev += cnt * price; mats += cnt * mat; mins += cnt * tm
prof_day = rev - mats - cpd
checks += [('Results', 'B14', rev, 1e-9, 'day revenue'), ('Results', 'B15', mats, 1e-9, 'day materials'), ('Results', 'B16', prof_day, 1e-9, 'profit/day'), ('Results', 'B17', prof_day / rev, 1e-9, 'margin'), ('Results', 'B18', mins, 0, 'minutes'),
           ('Results', 'B19', mins / paid, 1e-9, 'capacity'), ('Results', 'B20', cpd / (1 - mats / rev), 1e-9, 'BE revenue/day'), ('Results', 'B23', rev * days, 1e-9, 'annual revenue'), ('Results', 'B24', prof_day * days, 1e-9, 'annual profit')]
contr = 4 * (95 - 11); avgd = days / 3; route_cost = cpd * avgd; be = route_cost / contr; cap = paid * avgd / (4 * 45)
checks += [('Results', 'B27', contr, 1e-9, 'contribution'), ('Results', 'B28', 3, 0, 'techs'), ('Results', 'B29', avgd, 1e-9, 'avg days'), ('Results', 'B30', route_cost, 1e-9, 'route cost'), ('Results', 'B31', be, 1e-9, 'BE customers'),
           ('Results', 'B32', cap, 1e-9, 'capacity customers'), ('Results', 'B33', be / cap, 1e-9, 'BE % capacity')]
for ws in b.wb.worksheets:
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
b.wb.active = 5
b.wb.save(FILE)
json.dump({'file': FILE, 'checks': checks, 'cpd': cpd, 'prof_day': prof_day, 'be': be}, open(os.path.join(HERE, 'checks.json'), 'w'), indent=1)
print('built', FILE, len(checks), 'checks; cost/day %.2f profit/day %.2f margin %.3f BE customers %.1f cap %.1f' % (cpd, prof_day, prof_day / rev, be, cap))
