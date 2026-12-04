"""Builds Course-Launch-Math-Sheet.xlsx with the shared sheets framework (tools/sheets/xl.py).  Run: python3 build_xlsx.py"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '../../../../../../tools/sheets')))
from xl import *

OUT = os.path.abspath(os.path.join(HERE, '..'))
FILE = os.path.join(OUT, 'Course-Launch-Math-Sheet.xlsx')
b = Book('course-launch-math', 'Course Launch Math Sheet', '#4338ca', 24,
         'Type your own list size and conversion guesses: see sales, profit and the break-even conversion in three scenarios')
b.start('A planner for a course or cohort launch. Enter your price (and an optional payment plan), your email list size, your own guesses for open rate, click rate and sales-page conversion, ad spend, affiliate commission, platform and payment fees, refunds and your costs. It shows the expected buyers, revenue, refunds, fees, costs and net profit in a worst, a likely and a best scenario side by side, the profit per buyer, how many buyers you need to break even and the sales-page conversion that gives, and when payment-plan cash arrives.',
        ['On the Inputs sheet enter your price, payment plan, list size, ad spend, fees, fixed launch costs and the time you will spend. Leave a cell blank if it does not apply.',
         'On the Scenarios sheet type three sets of funnel percentages: the share of your list that opens, the share of openers who click to the sales page, the share of visitors who buy, and the refund rate. Use your own history: nothing here is an industry benchmark.',
         'Read the Calc sheet: visits, buyers, gross revenue, refunds, fees, affiliate commissions, costs, net profit, profit per buyer, break-even buyers and break-even conversion for each scenario, and the payment-plan cash timing below.',
         'Change the yellow cells and watch the three columns move. Compare the break-even conversion with the conversion you expect.'],
        ['ILLUSTRATIVE SAMPLE NUMBERS: every percentage, price and cost in the yellow cells is a made-up example. No conversion, refund or fee number is an industry statistic: replace all of them with your own.',
         'Visits to the sales page = list size x open rate x click rate (of openers) + ad spend / cost per visit. Buyers = visits x purchase rate. Buyers can be fractional: they are expected values.',
         'Gross revenue counts the full value of every sale, including all instalments of a payment plan. Refunds = refund rate x gross revenue. Platform and payment fees are charged on gross revenue and are not returned on refunds. Affiliate commission = share of sales via affiliates x commission % x revenue after refunds.',
         'Break-even buyers = fixed launch costs (ads + tools + your time) / contribution per buyer (revenue after refunds minus platform, processing and affiliate costs, per buyer). Break-even conversion = break-even buyers / visits.',
         'The cash timing table is simplified: refunds are paid back in the month your refund window ends, on the cash received up to then. This is a planning tool, not financial advice.'])

# ---------------- Inputs
I = b.sheet('Inputs', '6B7280'); b.banner(I, 'Inputs', 'Yellow cells are yours. ALL SAMPLE NUMBERS ARE ILLUSTRATIVE', 2)
I.column_dimensions['A'].width = 3; I.column_dimensions['B'].width = 58; I.column_dimensions['C'].width = 16; I.column_dimensions['D'].width = 66
INP = [(5, 'Course price (paid in full)', 300, MONEY, ''), (6, 'Share of buyers who choose the payment plan', 0.30, PCT, '0% = nobody uses a payment plan'), (7, 'Payment plan: number of instalments', 3, '0', ''), (8, 'Payment plan: price of each instalment', 110, MONEY, 'Instalments x price can differ from the full price'),
       (9, 'Email list size', 4000, '#,##0', ''), (10, 'Ad spend for the launch', 500, MONEY, 'Enter 0 if you run no ads'), (11, 'Cost per visit to the sales page from ads (click or lead)', 5, MONEY, 'Leave blank if unknown: ad spend still counts as a cost but brings no visits'),
       (12, 'Share of sales that come through affiliates', 0.20, PCT, ''), (13, 'Affiliate commission', 0.25, PCT, ''), (14, 'Platform fee (% of gross revenue)', 0.05, PCT, ''), (15, 'Payment processing (% of gross revenue)', 0.029, PCT, ''),
       (16, 'Payment processing fixed fee per payment', 0.30, MONEY, ''), (17, 'Refund window (days)', 14, '0', 'Used for the cash timing table'), (18, 'Tools, design and other launch costs', 400, MONEY, ''),
       (19, 'Live call and support hours', 10, '0.0', ''), (20, 'Value of one hour of your time', 40, MONEY, ''), (21, 'Count your time as a cost? (Y or N)', 'Y', None, '')]
for r, lab, v, fmt, note in INP:
    b.label(I, r, 2, lab, bold=False); b.inp(I, r, 3, v, fmt); I.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
dv = DataValidation(type='list', formula1='"Y,N"', allow_blank=True); I.add_data_validation(dv); dv.add('C21')

# ---------------- Scenarios
SC = b.sheet('Scenarios'); b.banner(SC, 'Scenarios', 'Your own funnel guesses (the sample numbers are illustrative)', 1)
SC.column_dimensions['A'].width = 56
sc0, sc1 = b.table(SC, 5, 1, ['Funnel step', 'Worst', 'Likely', 'Best'], [['Open rate (share of the list that opens)', 0.25, 0.40, 0.50], ['Click rate (share of openers who reach the sales page)', 0.15, 0.25, 0.35], ['Purchase rate (share of visitors who buy)', 0.15, 0.25, 0.35], ['Refund rate (share of revenue refunded)', 0.15, 0.08, 0.05]],
                   [56, 14, 14, 14], {1: PCT, 2: PCT, 3: PCT}, None, extra=0, freeze=False)
assert (sc0, sc1) == (6, 9)

# ---------------- Calc
C = b.sheet('Calc'); b.banner(C, 'Calc', 'Expected results for each scenario', 1)
C.column_dimensions['A'].width = 68
b.head(C, 4, 1, ['', 'Worst', 'Likely', 'Best'], [68, 16, 16, 16])
rows = [
 (5, 'Visits to the sales page from your list', '=Inputs!$C$9*Scenarios!{X}6*Scenarios!{X}7', '#,##0.0'), (6, 'Visits from ads', '=IF(N(Inputs!$C$11)>0,N(Inputs!$C$10)/Inputs!$C$11,0)', '#,##0.0'), (7, 'Total visits', '={X}5+{X}6', '#,##0.0'),
 (8, 'Buyers (expected)', '={X}7*Scenarios!{X}8', '#,##0.0'), (9, 'Buyers on the payment plan', '={X}8*N(Inputs!$C$6)', '#,##0.0'), (10, 'Buyers paying in full', '={X}8-{X}9', '#,##0.0'),
 (11, 'Gross revenue (all instalments counted)', '={X}10*N(Inputs!$C$5)+{X}9*N(Inputs!$C$7)*N(Inputs!$C$8)', MONEY0), (12, 'Number of payments', '={X}10+{X}9*N(Inputs!$C$7)', '#,##0.0'),
 (13, 'Refunds', '=Scenarios!{X}9*{X}11', MONEY0), (14, 'Revenue after refunds', '={X}11-{X}13', MONEY0), (15, 'Platform fees', '=N(Inputs!$C$14)*{X}11', MONEY0), (16, 'Payment processing', '=N(Inputs!$C$15)*{X}11+N(Inputs!$C$16)*{X}12', MONEY0),
 (17, 'Affiliate commissions', '=N(Inputs!$C$12)*N(Inputs!$C$13)*{X}14', MONEY0), (18, 'Ad spend', '=N(Inputs!$C$10)', MONEY0), (19, 'Tools, design and other', '=N(Inputs!$C$18)', MONEY0),
 (20, 'Your time', '=IF(Inputs!$C$21="Y",N(Inputs!$C$19)*N(Inputs!$C$20),0)', MONEY0), (21, 'Total costs', '={X}15+{X}16+{X}17+{X}18+{X}19+{X}20', MONEY0), (22, 'NET PROFIT', '={X}14-{X}21', MONEY0),
 (23, 'Profit per buyer', '=IF({X}8>0,{X}22/{X}8,"")', MONEY), (24, 'Profit margin on revenue after refunds', '=IF({X}14>0,{X}22/{X}14,"")', PCT), (25, 'Fixed launch costs (ads + tools + your time)', '={X}18+{X}19+{X}20', MONEY0),
 (26, 'Contribution per buyer (after refunds, platform, processing, affiliates)', '=IF({X}8>0,({X}14-{X}15-{X}16-{X}17)/{X}8,"")', MONEY), (27, 'Break-even buyers', '=IF(ISNUMBER({X}26),IF({X}26>0,{X}25/{X}26,"Not reachable"),"")', '#,##0.0'),
 (28, 'Break-even purchase rate (break-even buyers / visits)', '=IF(AND(ISNUMBER({X}27),{X}7>0),{X}27/{X}7,"")', PCT), (29, 'Buyers above (+) or below (-) break-even', '=IF(ISNUMBER({X}27),{X}8-{X}27,"")', '#,##0.0;[Red]-#,##0.0')]
for r, lab, fm, fmt in rows:
    key = r in (8, 22, 27)
    b.label(C, r, 1, lab, bold=key)
    for j, X in enumerate('BCD'): b.calc(C, r, 2 + j, fm.replace('{X}', X), fmt, bold=key)
b.cf_neg(C, 'B22:D22'); b.cf_neg(C, 'B23:D23')
b.label(C, 31, 1, 'Payment-plan cash timing (simplified, gross cash received by month)', size=12, color=b.accent)
b.head(C, 32, 1, ['Month', 'Worst: cash in', 'Likely: cash in', 'Best: cash in', 'Likely: refunds paid back', 'Likely: cumulative cash after refunds'], [68, 16, 16, 16, 18, 20])
for m in range(1, 13):
    r = 32 + m; b.calc(C, r, 1, m, '0')
    for j, X in enumerate('BCD'):
        b.calc(C, r, 2 + j, '=Calc!%s$10*N(Inputs!$C$5)*(A%d=1)+Calc!%s$9*N(Inputs!$C$8)*(A%d<=N(Inputs!$C$7))' % (X, r, X, r), MONEY0)
    b.calc(C, r, 5, '=IF(A%d=MAX(1,ROUNDUP(N(Inputs!$C$17)/30,0)),Scenarios!$C$9*SUM(C$33:C%d),0)' % (r, r), MONEY0)
    b.calc(C, r, 6, '=SUM(C$33:C%d)-SUM(E$33:E%d)' % (r, r), MONEY0)

# ---------------- independent expected values
P = dict(price=300, plan_share=0.30, n_inst=3, inst=110, L=4000, ads=500, cpv=5, aff_share=0.20, aff=0.25, plat=0.05, proc=0.029, procfx=0.30, window=14, tools=400, hours=10, rate=40, time=True)
SCN = {'B': (0.25, 0.15, 0.15, 0.15), 'C': (0.40, 0.25, 0.25, 0.08), 'D': (0.50, 0.35, 0.35, 0.05)}
def model(p, o, k, c, ref):
    v_list = p['L'] * o * k; v_ads = p['ads'] / p['cpv'] if p['cpv'] else 0; visits = v_list + v_ads; buyers = visits * c; plan = buyers * p['plan_share']; full = buyers - plan
    gross = full * p['price'] + plan * p['n_inst'] * p['inst']; pays = full + plan * p['n_inst']; refunds = ref * gross; net = gross - refunds
    plat = p['plat'] * gross; proc = p['proc'] * gross + p['procfx'] * pays; aff = p['aff_share'] * p['aff'] * net; time = p['hours'] * p['rate'] if p['time'] else 0
    costs = plat + proc + aff + p['ads'] + p['tools'] + time; profit = net - costs; fixed = p['ads'] + p['tools'] + time
    contrib = (net - plat - proc - aff) / buyers if buyers else None; be = fixed / contrib if contrib and contrib > 0 else None
    return dict(v_list=v_list, v_ads=v_ads, visits=visits, buyers=buyers, plan=plan, full=full, gross=gross, pays=pays, refunds=refunds, net=net, plat=plat, proc=proc, aff=aff, time=time, costs=costs, profit=profit,
                ppb=profit / buyers if buyers else None, margin=profit / net if net else None, fixed=fixed, contrib=contrib, be=be, bec=be / visits if be is not None and visits else None, gap=buyers - be if be is not None else None)
checks = []
M = {}
for X, (o, k, c, ref) in SCN.items():
    m = model(P, o, k, c, ref); M[X] = m
    for r, key in [(5, 'v_list'), (6, 'v_ads'), (7, 'visits'), (8, 'buyers'), (9, 'plan'), (10, 'full'), (11, 'gross'), (12, 'pays'), (13, 'refunds'), (14, 'net'), (15, 'plat'), (16, 'proc'), (17, 'aff'), (19, None), (21, 'costs'), (22, 'profit'), (23, 'ppb'), (24, 'margin'), (25, 'fixed'), (26, 'contrib'), (27, 'be'), (28, 'bec'), (29, 'gap')]:
        if key: checks.append(('Calc', '%s%d' % (X, r), m[key], 1e-9, key))
    checks += [('Calc', '%s18' % X, P['ads'], 0, 'ads'), ('Calc', '%s19' % X, P['tools'], 0, 'tools'), ('Calc', '%s20' % X, m['time'], 0, 'time')]
# cash timing for the likely scenario
mL = M['C']; refm = max(1, math.ceil(P['window'] / 30)); cum = 0; cumr = 0
for mo in range(1, 13):
    r = 32 + mo
    for X in 'BCD':
        mm = M[X]; cash = mm['full'] * P['price'] * (mo == 1) + mm['plan'] * P['inst'] * (mo <= P['n_inst']); checks.append(('Calc', '%s%d' % (X, r), cash, 1e-9, 'cash'))
        if X == 'C': cum += cash
    refund = SCN['C'][3] * cum if mo == refm else 0; cumr += refund
    checks += [('Calc', 'E%d' % r, refund, 1e-9, 'refund out'), ('Calc', 'F%d' % r, cum - cumr, 1e-9, 'cum after refunds')]
for ws in b.wb.worksheets:
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
b.wb.active = 4
b.wb.save(FILE)
json.dump({'file': FILE, 'checks': checks, 'M': M}, open(os.path.join(HERE, 'checks.json'), 'w'), indent=1)
print('built', FILE, len(checks), 'checks; likely buyers %.1f profit %.2f break-even buyers %.2f' % (mL['buyers'], mL['profit'], mL['be']))
