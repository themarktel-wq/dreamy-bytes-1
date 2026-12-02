# Lane B 2026-12-02 backfill: spec-driven formula workbooks. usage: python3 laneb.py <outdir>
import sys, os, random, datetime, json
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date; R0, R1 = 6, 205
rnd = random.Random(1202)
def dts(n, start=D(2026, 9, 5), step=7): return [start + datetime.timedelta(days=step * i) for i in range(n)]
def build(sp):
    bk = Book(sp['id'], sp['title'], sp['accent'], sp['price'], sp['tagline'])
    bk.start(sp['what'], sp['steps'], sp['tips'])
    st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 46; st.column_dimensions['C'].width = 18
    bk.banner(st, 'Settings', 'Yellow = your inputs. Change these to match your own numbers.', 2)
    S = {}
    for i, (lab, val, fmt) in enumerate(sp['settings']):
        bk.label(st, 6 + i, 2, lab, bold=False); bk.inp(st, 6 + i, 3, val, fmt); S['S%d' % i] = 'Settings!$C$%d' % (6 + i)
    lists = sp.get('lists', {}); lr = 6 + len(sp['settings']) + 2
    LR = {}
    for name, items in lists.items():
        bk.label(st, lr, 2, name.upper(), color=bk.accent, size=12)
        for k, it in enumerate(items): bk.inp(st, lr + 1 + k, 2, it)
        LR[name] = 'Settings!$B$%d:$B$%d' % (lr + 1, lr + len(items)); lr += len(items) + 3
    lg = bk.sheet(sp['logname']); bk.banner(lg, sp['logname'], sp['logsub'], 1)
    hd = [h for h, _, _ in sp['cols']]; nin = sp['nin']
    def sub(t): 
        for k, v in S.items(): t = t.replace('{%s}' % k, v)
        return t
    fm = {i: sub(sp['cols'][i][1]) for i in range(len(sp['cols'])) if sp['cols'][i][1]}
    fmts = {i: c[2] for i, c in enumerate(sp['cols']) if c[2]}
    vals = {}
    for col, lname in sp.get('valid', {}).items(): vals[col] = LR[lname]
    bk.table(lg, 5, 1, hd, sp['rows'], [max(11, min(26, len(h) + 4)) for h in hd], fmts, fm, extra=200 - len(sp['rows']), validations=vals)
    lg.row_dimensions[5].height = 40
    for rng, f in sp.get('cf', []): bk.cf_formula(lg, rng, sub(f))
    L = sp['logname']
    def colrng(c): return "'%s'!$%s$%d:$%s$%d" % (L, c, R0, c, R1)
    sm = bk.sheet('Summary'); bk.banner(sm, 'Summary', sp['sumsub'], 1); sm.column_dimensions['A'].width = 3
    for k in range(8): sm.column_dimensions[CL(2 + k)].width = 15
    import re
    def sx(t):
        t = sub(t); return re.sub(r'\[([A-Z]{1,2})\]', lambda m: colrng(m.group(1)), t)
    for i, (lab, fx, fmt) in enumerate(sp['kpis']):
        bk.kpi(sm, 5 + 3 * (i // 3), 2 + 3 * (i % 3) , lab, '=' + sx(fx), fmt, span=3 if False else 2)
    if 'by' in sp:  # breakdown table by a list
        b = sp['by']; r0 = 5 + 3 * ((len(sp['kpis']) + 2) // 3) + 1
        bk.head(sm, r0, 2, [b['title']] + [h for h, _, _ in b['cols']], None)
        sm.column_dimensions['B'].width = 24
        items = lists[b['list']]
        for k in range(len(items)):
            r = r0 + 1 + k; c = sm.cell(r, 2, '=Settings!$B$%d' % (int(LR[b['list']].split('$')[2].rstrip(':')) + k)); c.font = Font(name=FONT, bold=True, size=10); c.border = BOX; c.fill = fill('F3F4F6')
            for j, (h, fx, fmt) in enumerate(b['cols']):
                x = sm.cell(r, 3 + j, '=' + sx(fx.replace('{key}', '$B%d' % r))); x.number_format = fmt; x.font = Font(name=FONT, size=10); x.border = BOX; x.fill = fill('F3F4F6')
    for sh, cell, exp, tol, note in sp.get('checks', []): bk.check(sh, cell, exp, tol, note)
    return bk
MKT = ['Saturday Main St', 'Sunday Park', 'Wednesday Evening', 'Holiday Fair']
SPECS = []
# ---------- FARMERS-MARKET SELLERS ----------
rows = []
for i, d in enumerate(dts(14, step=3)):
    mk = MKT[i % 3]; cash = round(rnd.uniform(180, 520), 2); card = round(rnd.uniform(120, 480), 2); fee = [35, 30, 25][i % 3]; cogs = round((cash + card) * rnd.uniform(.28, .4), 2); hrs = rnd.choice([6, 7, 8]); rows.append([d, mk, fee, cash, card, cogs, hrs, rnd.choice([0, 0, 60, 80]), rnd.choice([12, 18, 26, 34])])
SPECS.append(dict(id='d20261202-B01', slug='market-day-cash-up-and-profit-log', title='Market Day Cash-Up and Profit Log', accent='#2f9e44', price=18, tagline='What did each market day really earn you per hour?',
  what='Log every market day: booth fee, cash and card sales, cost of goods, helper pay and miles driven. The sheet takes off card fees and mileage, shows profit and profit per hour for each day, and ranks your markets.',
  steps=['Settings: enter your card fee % and mileage rate, and list your markets.', 'Market Days tab: one row per market day (yellow cells).', 'Read profit and profit per hour on each row, then the Summary tab for totals and a table per market.', 'The starting rows are a made-up EXAMPLE, not real results.'],
  tips=['Profit = sales - booth fee - card fees - cost of goods - helper pay - mileage cost. Your hours include setup, selling and pack-down.', 'Not accounting or tax advice.'],
  settings=[('Card processing fee (% of card sales)', 0.029, PCT), ('Mileage cost per mile ($)', 0.67, MONEY), ('Your target profit per hour ($)', 20, MONEY)], lists={'markets': MKT},
  logname='Market Days', logsub='Yellow = you type. Grey = calculated.', nin=9,
  cols=[('Date', None, 'yyyy-mm-dd'), ('Market', None, None), ('Booth fee', None, MONEY), ('Cash sales', None, MONEY), ('Card sales', None, MONEY), ('Cost of goods', None, MONEY), ('Hours worked', None, NUM), ('Helper pay', None, MONEY), ('Miles driven', None, NUM),
        ('Total sales', '=IF(A{r}="","",D{r}+E{r})', MONEY), ('Card fees', '=IF(A{r}="","",E{r}*{S0})', MONEY), ('Mileage cost', '=IF(A{r}="","",I{r}*{S1})', MONEY), ('Profit', '=IF(A{r}="","",J{r}-C{r}-K{r}-F{r}-H{r}-L{r})', MONEY), ('Profit per hour', '=IF(OR(A{r}="",G{r}<=0),"",M{r}/G{r})', MONEY), ('vs target', '=IF(N{r}="","",IF(N{r}>={S2},"On target","Below target"))', None)],
  rows=rows, valid={1: 'markets'}, cf=[('O6:O205', 'AND($O6<>"",$O6="Below target")')], sumsub='Totals for all logged market days.',
  kpis=[('Total sales', 'SUM([J])', MONEY0), ('Total profit', 'SUM([M])', MONEY0), ('Market days logged', 'COUNT([A])', INT), ('Average profit per day', 'IFERROR(AVERAGE([M]),0)', MONEY0), ('Profit per hour overall', 'IFERROR(SUM([M])/SUM([G]),0)', MONEY), ('Days below target', 'COUNTIF([O],"Below target")', INT)],
  by=dict(title='Market', list='markets', cols=[('Days', 'COUNTIF([B],{key})', INT), ('Sales', 'SUMIFS([J],[B],{key})', MONEY0), ('Profit', 'SUMIFS([M],[B],{key})', MONEY0), ('Profit per hour', 'IFERROR(SUMIFS([M],[B],{key})/SUMIFS([G],[B],{key}),0)', MONEY)]),
  checks=[('Summary', 'B6', sum(r[3] + r[4] for r in rows), 0.01, 'total sales')]))
prods = [('Strawberry jam 8oz', 1.9, .45, 12, 20, 25, 6.5), ('Sourdough loaf', 0.95, .30, 8, 12, 30, 7.5), ('Honey 12oz', 3.1, .50, 1, 0, 40, 9.0), ('Salsa jar', 1.35, .35, 15, 25, 36, 6.0), ('Granola bag', 1.6, .40, 10, 15, 30, 7.0)]
SPECS.append(dict(id='d20261202-B02', slug='home-food-product-price-calculator', title='Market Product Price and Margin Calculator', accent='#e8590c', price=15, tagline='Price every jar, loaf and bunch so it pays you for your time',
  what='Enter ingredients, packaging and the minutes of your own labor per batch. The sheet works out the true cost per item, the price needed for your target margin, and flags products you are underpricing against your current price.',
  steps=['Settings: your hourly wage for yourself and your target margin.', 'Products tab: one row per product with ingredient cost per batch, packaging per item, items per batch, minutes of labor per batch and the price you charge now.', 'Read cost per item, suggested price and the margin you make today.', 'Starting rows are made-up examples; use your own costs.'],
  tips=['Margin = (price - cost) / price. Suggested price = cost / (1 - target margin). Costs here include your own labor at the wage you set.', 'Check local cottage-food or licensing rules yourself; this sheet does not give legal advice.'],
  settings=[('Your hourly wage for your own labor ($)', 18, MONEY), ('Target margin on price', 0.5, PCT), ('Booth cost spread per item ($)', 0.15, MONEY)], logname='Products', logsub='Yellow = you type. Grey = calculated.', nin=6, lists={'x': ['-']},
  cols=[('Product', None, None), ('Ingredient cost per batch', None, MONEY), ('Packaging per item', None, MONEY), ('Items per batch', None, INT), ('Labor minutes per batch', None, INT), ('Current price', None, MONEY),
        ('Labor cost per item', '=IF(OR(A{r}="",D{r}<=0),"",E{r}/60*{S0}/D{r})', MONEY), ('Total cost per item', '=IF(OR(A{r}="",D{r}<=0),"",B{r}/D{r}+C{r}+G{r}+{S2})', MONEY), ('Suggested price', '=IF(H{r}="","",H{r}/(1-{S1}))', MONEY), ('Your margin today', '=IF(OR(H{r}="",F{r}<=0),"",(F{r}-H{r})/F{r})', PCT), ('Verdict', '=IF(J{r}="","",IF(J{r}<0,"Losing money",IF(J{r}<{S1},"Underpriced","OK")))', None)],
  rows=[[p[0], round(p[1] * p[3], 2), p[2], p[3], p[4], p[6]] for p in [(a, b, c, d, e, f, g) for a, b, c, d, e, f, g in [('Strawberry jam 8oz', 1.9, .45, 12, 60, 0, 6.5), ('Sourdough loaf', .95, .30, 8, 90, 0, 7.5), ('Honey 12oz', 3.1, .50, 10, 25, 0, 9.0), ('Salsa jar', 1.35, .35, 15, 75, 0, 6.0), ('Granola bag', 1.6, .40, 10, 40, 0, 7.0)]]],
  cf=[('K6:K205', 'AND($K6<>"",$K6<>"OK")')], sumsub='Your product line at a glance.',
  kpis=[('Products listed', 'COUNTA([A])', INT), ('Underpriced or losing', 'COUNTIF([K],"Underpriced")+COUNTIF([K],"Losing money")', INT), ('Average margin today', 'IFERROR(AVERAGE([J]),0)', PCT), ('Target margin', '{S1}', PCT)], checks=[]))
SPECS[-1]['rows'] = [['Strawberry jam 8oz', 22.8, .45, 12, 60, 6.5], ['Sourdough loaf', 7.6, .30, 8, 90, 7.5], ['Honey 12oz', 31, .50, 10, 25, 9.0], ['Salsa jar', 20.25, .35, 15, 75, 6.0], ['Granola bag', 16, .40, 10, 40, 7.0]]
mk_rows = [['Saturday Main St', 480, 24, 520, 160, 8, 12, 1], ['Sunday Park', 300, 20, 380, 125, 7, 18, 1], ['Wednesday Evening', 180, 16, 240, 80, 5, 10, 1], ['Holiday Fair', 250, 4, 700, 230, 9, 26, 1], ['Town Square Fri', 400, 22, 210, 75, 6, 14, 0]]
SPECS.append(dict(id='d20261202-B03', slug='which-market-pays-scorecard', title='Which Market Pays: Booth Scorecard', accent='#1971c2', price=15, tagline='Rank markets by profit per hour before you pay the next season fee',
  what='For each market you sell at (or are thinking of applying to) enter the season fee, the days you would attend, your sales and costs per day and hours per day. The sheet ranks markets by profit per hour and shows whether a market clears your minimum.',
  steps=['Settings: your minimum acceptable profit per hour.', 'Markets tab: one row per market (yellow cells).', 'Read season profit, profit per hour, break-even sales per day and the rank.', 'Starting rows are made-up examples.'],
  tips=['Season profit = days x (avg sales - avg cost of goods - travel) - season fee. Use averages from your own logs, not hopes.', 'Break-even sales per day is the sales needed to cover the season fee and your cost of goods ratio.'],
  settings=[('Minimum acceptable profit per hour ($)', 18, MONEY)], logname='Markets', logsub='One row per market.', nin=8, lists={'x': ['-']},
  cols=[('Market', None, None), ('Season fee', None, MONEY), ('Days attended', None, INT), ('Avg sales per day', None, MONEY), ('Avg cost of goods per day', None, MONEY), ('Hours per day (incl. travel)', None, NUM), ('Travel cost per day', None, MONEY), ('Applying / active (1=yes)', None, INT),
        ('Season profit', '=IF(A{r}="","",C{r}*(D{r}-E{r}-G{r})-B{r})', MONEY), ('Profit per hour', '=IF(OR(A{r}="",C{r}*F{r}<=0),"",I{r}/(C{r}*F{r}))', MONEY), ('Break-even sales per day', '=IF(OR(A{r}="",C{r}<=0,D{r}<=0),"",(B{r}/C{r}+G{r})/(1-E{r}/D{r}))', MONEY), ('Rank', '=IF(J{r}="","",RANK(J{r},$J$6:$J$205))', INT), ('Verdict', '=IF(J{r}="","",IF(J{r}>={S0},"Worth it","Below your minimum"))', None)],
  rows=mk_rows, cf=[('M6:M205', 'AND($M6<>"",$M6<>"Worth it")')], sumsub='All markets together.',
  kpis=[('Markets compared', 'COUNTA([A])', INT), ('Best profit per hour', 'IFERROR(MAX([J]),0)', MONEY), ('Markets below minimum', 'COUNTIF([M],"Below your minimum")', INT), ('Total season profit', 'SUM([I])', MONEY0)], checks=[]))
bat = [('Tomatoes (flat)', 40, 31, 22, 4, 14), ('Sweet corn (dozen)', 60, 52, 6, 2.5, 7), ('Basil bunch', 50, 38, 12, 1, 4), ('Cut flowers bunch', 35, 33, 2, 3.5, 12), ('Eggs (dozen)', 30, 30, 0, 3, 7), ('Peppers (lb)', 45, 28, 17, 1.8, 5)]
SPECS.append(dict(id='d20261202-B04', slug='stall-sell-through-and-leftover-planner', title='Stall Sell-Through and Leftover Planner', accent='#7048e8', price=15, tagline='Bring the right amount and stop throwing money in the compost',
  what='Log what you brought and what came home for each item on each market day. The sheet shows sell-through %, the cost of leftovers, and a suggested quantity to bring next time based on your recent average.',
  steps=['Settings: how much buffer you want above your average sales (e.g. 10%).', 'Sell-Through Log: one row per item per market day.', 'Read sell-through, leftover cost and the next-time quantity per item on the Summary tab.', 'Starting rows are made-up examples.'],
  tips=['Suggested quantity = average sold per day x (1 + buffer). It is a planning aid based on your own history, not a forecast.', 'Weather and holidays change sales; use judgement.'],
  settings=[('Buffer above average sold', 0.10, PCT)], lists={'items': [b[0] for b in bat]}, logname='Sell-Through Log', logsub='One row per item per market day.', nin=6,
  cols=[('Date', None, 'yyyy-mm-dd'), ('Item', None, None), ('Brought', None, INT), ('Came home', None, INT), ('Cost per unit', None, MONEY), ('Price per unit', None, MONEY),
        ('Sold', '=IF(A{r}="","",C{r}-D{r})', INT), ('Sell-through %', '=IF(OR(A{r}="",C{r}<=0),"",G{r}/C{r})', PCT), ('Leftover cost', '=IF(A{r}="","",D{r}*E{r})', MONEY), ('Revenue', '=IF(A{r}="","",G{r}*F{r})', MONEY)],
  rows=[[d, b[0], b[1], b[1] - max(0, b[2] + rnd.randint(-4, 4)), b[4], b[5]] for d in dts(4, step=7) for b in bat], valid={1: 'items'}, cf=[('H6:H205', 'AND($H6<>"",$H6<0.6)')], sumsub='Totals and a table per item.',
  kpis=[('Total leftover cost', 'SUM([I])', MONEY0), ('Overall sell-through', 'IFERROR(SUM([G])/SUM([C]),0)', PCT), ('Total revenue', 'SUM([J])', MONEY0)],
  by=dict(title='Item', list='items', cols=[('Days logged', 'COUNTIF([B],{key})', INT), ('Avg sold per day', 'IFERROR(SUMIFS([G],[B],{key})/COUNTIF([B],{key}),0)', NUM), ('Sell-through', 'IFERROR(SUMIFS([G],[B],{key})/SUMIFS([C],[B],{key}),0)', PCT), ('Suggested bring', 'ROUNDUP(IFERROR(SUMIFS([G],[B],{key})/COUNTIF([B],{key}),0)*(1+{S0}),0)', INT), ('Leftover cost', 'SUMIFS([I],[B],{key})', MONEY0)]), checks=[]))
ap = [('Downtown Saturday', 25, D(2027, 1, 15), 'Applied', 80), ('Riverside Sunday', 15, D(2027, 2, 1), 'Not started', 45), ('Harvest Fair', 20, D(2027, 3, 10), 'Accepted', 120), ('Wednesday Night Market', 10, D(2026, 12, 20), 'Applied', 60), ('Holiday Craft Market', 30, D(2026, 12, 10), 'Waitlisted', 150)]
SPECS.append(dict(id='d20261202-B05', slug='market-application-and-deadline-tracker', title='Market Application and Deadline Tracker', accent='#c2255c', price=12, tagline='Never miss a vendor application deadline or an insurance renewal',
  what='Track every market application: fee, deadline, status, insurance and permit requirements, and the fees you will owe. The sheet counts days until each deadline and flags what is due soon or overdue.',
  steps=['Settings: today is set by the sheet; choose how many days ahead counts as "due soon".', 'Applications tab: one row per market or event.', 'Read days left and the flag; Summary shows fees committed and counts per status.', 'Starting rows are made-up examples.'],
  tips=['Dates are only as good as what you type: check each market\'s own rules and dates.', 'Permit or insurance rules differ by place; this sheet only tracks your own notes.'],
  settings=[('"Due soon" window (days)', 14, INT)], lists={'status': ['Not started', 'Applied', 'Accepted', 'Waitlisted', 'Declined']}, logname='Applications', logsub='One row per market or event.', nin=6,
  cols=[('Market or event', None, None), ('Application fee', None, MONEY), ('Deadline', None, 'yyyy-mm-dd'), ('Status', None, None), ('Season fee if accepted', None, MONEY), ('Notes (insurance, permit)', None, None),
        ('Days left', '=IF(OR(A{r}="",C{r}=""),"",C{r}-TODAY())', INT), ('Flag', '=IF(G{r}="","",IF(OR(D{r}="Accepted",D{r}="Declined"),"Done",IF(G{r}<0,"OVERDUE",IF(G{r}<={S0},"Due soon","Later"))))', None)],
  rows=[[a[0], a[1], a[2], a[3], a[4], 'Certificate of insurance'] for a in ap], valid={3: 'status'}, cf=[('H6:H205', 'AND($H6<>"",OR($H6="OVERDUE",$H6="Due soon"))')], sumsub='Fees and status counts.',
  kpis=[('Applications tracked', 'COUNTA([A])', INT), ('Application fees', 'SUM([B])', MONEY0), ('Season fees if all accepted', 'SUM([E])', MONEY0), ('Overdue', 'COUNTIF([H],"OVERDUE")', INT), ('Due soon', 'COUNTIF([H],"Due soon")', INT), ('Accepted', 'COUNTIF([D],"Accepted")', INT)],
  by=dict(title='Status', list='status', cols=[('Count', 'COUNTIF([D],{key})', INT), ('Application fees', 'SUMIFS([B],[D],{key})', MONEY0)]), checks=[('Summary', 'B6', 5, 0.01, 'count')]))
# ---------- CAR DETAILERS ----------
SZ = ['Compact', 'Sedan', 'SUV', 'Truck / Van']; PK = ['Express wash', 'Interior detail', 'Full detail', 'Paint correction']
SPECS.append(dict(id='d20261202-B06', slug='detail-job-price-quote-calculator', title='Car Detail Job Price Quote Calculator', accent='#1c7ed6', price=20, tagline='Quote every detail by hours, supplies and the condition of the car',
  what='Pick the vehicle size, package and condition and the sheet builds a quote from hours, your hourly rate, supplies, travel and a profit margin. Log each quote to see your average quote and compare to what you charged.',
  steps=['Settings: your hourly rate, margin, supplies cost per package and hours per size and package (all yours, change them).', 'Quotes tab: one row per quote with size, package, condition and travel miles.', 'Read the quote price and the profit you expect.', 'Starting numbers are examples, not market prices.'],
  tips=['Condition surcharge adds hours: Light 0%, Normal 15%, Heavy 40% (editable on Settings).', 'Prices are your own formula. Check local competitors before you publish a price.'],
  settings=[('Your hourly rate ($)', 45, MONEY), ('Profit margin to add', 0.15, PCT), ('Travel cost per mile ($)', 0.67, MONEY), ('Heavy condition extra hours %', 0.40, PCT), ('Normal condition extra hours %', 0.15, PCT), ('Supplies cost per package ($)', 12, MONEY)],
  lists={'size': SZ, 'package': PK, 'condition': ['Light', 'Normal', 'Heavy']}, logname='Quotes', logsub='One row per quote.', nin=5,
  cols=[('Customer / car', None, None), ('Size', None, None), ('Package', None, None), ('Condition', None, None), ('Travel miles', None, NUM), ('Base hours', '=IF(A{r}="","",INDEX({{H}},MATCH(B{r},Settings!$B$15:$B$18,0))*INDEX({{P}},MATCH(C{r},Settings!$B$22:$B$25,0)))', NUM), ('Condition hours', '=IF(A{r}="","",F{r}*(1+IF(D{r}="Heavy",{S3},IF(D{r}="Normal",{S4},0))))', NUM), ('Labor', '=IF(A{r}="","",G{r}*{S0})', MONEY), ('Supplies', '=IF(A{r}="","",{S5}*INDEX({{Q}},MATCH(C{r},Settings!$B$22:$B$25,0)))', MONEY), ('Travel', '=IF(A{r}="","",E{r}*{S2}*2)', MONEY), ('Quote price', '=IF(A{r}="","",ROUND((H{r}+I{r}+J{r})*(1+{S1}),0))', MONEY0)],
  rows=[['Alex - Honda Civic', 'Compact', 'Interior detail', 'Normal', 8], ['Priya - Camry', 'Sedan', 'Full detail', 'Heavy', 12], ['Sam - Ford F-150', 'Truck / Van', 'Full detail', 'Normal', 15], ['Dana - RAV4', 'SUV', 'Express wash', 'Light', 6], ['Lee - BMW 3', 'Sedan', 'Paint correction', 'Normal', 10]],
  valid={1: 'size', 2: 'package', 3: 'condition'}, cf=[], sumsub='Quotes at a glance.', kpis=[('Quotes made', 'COUNTA([A])', INT), ('Average quote', 'IFERROR(AVERAGE([K]),0)', MONEY0), ('Total quoted', 'SUM([K])', MONEY0)], checks=[]))
sp6 = SPECS[-1]
# the base-hour tables need fixed cells on Settings: append extra settings blocks via lists (hours as parallel settings)
sp6['special'] = True
rows = []
for i, d in enumerate(dts(16, start=D(2026, 10, 3), step=3)):
    pk = PK[i % 4]; price = [60, 130, 240, 420][i % 4] + rnd.choice([0, 20, 40]); hrs = [1, 2.5, 4.5, 8][i % 4] * rnd.uniform(.9, 1.2); rows.append([d, 'Customer %d' % (i + 1), pk, price, round(hrs, 1), round([6, 12, 20, 35][i % 4] * rnd.uniform(.8, 1.3), 2), rnd.choice([0, 0, 10, 14, 22]), rnd.choice([0, 10, 15, 25])])
SPECS.append(dict(id='d20261202-B07', slug='detail-job-profit-per-hour-log', title='Detail Job Profit-per-Hour Log', accent='#0b7285', price=18, tagline='Find which detailing packages actually pay and which just keep you busy',
  what='Log every job with package, price, hours worked, supplies, travel cost and tip. The sheet calculates profit and profit per hour for each job and for each package, so you know which service to push and which to reprice.',
  steps=['Settings: your target profit per hour.', 'Jobs tab: one row per job (yellow cells).', 'Read profit per hour per job and per package on Summary.', 'Starting rows are made-up examples.'],
  tips=['Profit = price + tip - supplies - travel. It does not include tax or overhead like insurance and tools; add your own overhead per hour in Settings if you want it deducted.'],
  settings=[('Your target profit per hour ($)', 40, MONEY), ('Overhead per hour worked ($)', 3, MONEY)], lists={'package': PK}, logname='Jobs', logsub='One row per job.', nin=8,
  cols=[('Date', None, 'yyyy-mm-dd'), ('Customer', None, None), ('Package', None, None), ('Price charged', None, MONEY), ('Hours worked', None, NUM), ('Supplies cost', None, MONEY), ('Travel cost', None, MONEY), ('Tip', None, MONEY), ('Profit', '=IF(A{r}="","",D{r}+H{r}-F{r}-G{r}-E{r}*{S1})', MONEY), ('Profit per hour', '=IF(OR(A{r}="",E{r}<=0),"",I{r}/E{r})', MONEY), ('vs target', '=IF(J{r}="","",IF(J{r}>={S0},"On target","Below target"))', None)],
  rows=rows, valid={2: 'package'}, cf=[('K6:K205', 'AND($K6<>"",$K6="Below target")')], sumsub='All jobs and a table per package.',
  kpis=[('Total revenue incl. tips', 'SUM([D])+SUM([H])', MONEY0), ('Total profit', 'SUM([I])', MONEY0), ('Jobs logged', 'COUNT([A])', INT), ('Profit per hour overall', 'IFERROR(SUM([I])/SUM([E]),0)', MONEY), ('Jobs below target', 'COUNTIF([K],"Below target")', INT)],
  by=dict(title='Package', list='package', cols=[('Jobs', 'COUNTIF([C],{key})', INT), ('Profit', 'SUMIFS([I],[C],{key})', MONEY0), ('Profit per hour', 'IFERROR(SUMIFS([I],[C],{key})/SUMIFS([E],[C],{key}),0)', MONEY)]), checks=[('Summary', 'B6', sum(r[3] + r[7] for r in rows), 0.01, 'revenue')]))
plans = [('Maria - Tesla Y', 'Monthly', 30, 90), ('Ken - Silverado', 'Quarterly', 90, 180), ('Ayesha - Corolla', 'Monthly', 30, 70), ('Tom - Mazda 3', 'Twice a year', 182, 220), ('Luis - Odyssey', 'Quarterly', 90, 190)]
SPECS.append(dict(id='d20261202-B08', slug='recurring-detail-plan-due-tracker', title='Recurring Detail Plan and Rebook Tracker', accent='#5f3dc4', price=18, tagline='Know exactly who is due for a maintenance detail this week',
  what='Keep every recurring customer with their plan, interval and last visit. The sheet computes the next due date, flags overdue and due-this-week customers and totals your monthly recurring revenue.',
  steps=['Settings: how many days ahead counts as "due soon".', 'Plans tab: one row per customer with plan interval in days, last visit and price.', 'Read next due date and flag; the Summary shows monthly recurring revenue.', 'Starting rows are made-up examples.'],
  tips=['Monthly recurring revenue = price x (30 / interval days). Today\'s date comes from your computer.'],
  settings=[('"Due soon" window (days)', 7, INT)], lists={'plan': ['Monthly', 'Quarterly', 'Twice a year']}, logname='Plans', logsub='One row per recurring customer.', nin=5,
  cols=[('Customer / car', None, None), ('Plan', None, None), ('Interval (days)', None, INT), ('Last visit', None, 'yyyy-mm-dd'), ('Price per visit', None, MONEY), ('Next due', '=IF(OR(A{r}="",D{r}=""),"",D{r}+C{r})', 'yyyy-mm-dd'), ('Days until due', '=IF(F{r}="","",F{r}-TODAY())', INT), ('Flag', '=IF(G{r}="","",IF(G{r}<0,"OVERDUE",IF(G{r}<={S0},"Due soon","OK")))', None), ('Monthly value', '=IF(OR(A{r}="",C{r}<=0),"",E{r}*30/C{r})', MONEY)],
  rows=[[p[0], p[1], p[2], D(2026, 11, 20) - datetime.timedelta(days=i * 9), p[3]] for i, p in enumerate(plans)], valid={1: 'plan'}, cf=[('H6:H205', 'AND($H6<>"",$H6<>"OK")')], sumsub='Recurring base.',
  kpis=[('Recurring customers', 'COUNTA([A])', INT), ('Monthly recurring revenue', 'SUM([I])', MONEY0), ('Overdue', 'COUNTIF([H],"OVERDUE")', INT), ('Due soon', 'COUNTIF([H],"Due soon")', INT)],
  by=dict(title='Plan', list='plan', cols=[('Customers', 'COUNTIF([B],{key})', INT), ('Monthly value', 'SUMIFS([I],[B],{key})', MONEY0)]), checks=[('Summary', 'B6', 5, 0.01, 'count')]))
pr = [('Foam wash soap 1 gal', 32, 3785, 30, 'ml'), ('Wheel cleaner 1 gal', 38, 3785, 25, 'ml'), ('Interior cleaner 1 gal', 28, 3785, 35, 'ml'), ('Compound / polish 32oz', 45, 946, 20, 'ml'), ('Wax / sealant 16oz', 36, 473, 12, 'ml'), ('Microfiber towels (pack of 12)', 24, 12, 0.25, 'towel')]
SPECS.append(dict(id='d20261202-B09', slug='detailing-supplies-cost-per-job-tracker', title='Detailing Supplies Cost-per-Job Tracker', accent='#e67700', price=15, tagline='Turn bottle prices into the real supplies cost of each package',
  what='Enter what you paid for each chemical, how much is in the container and how much you use per job. The sheet gives the cost per job for each product and for each package, and flags when a supplier raises the price.',
  steps=['Settings: the usual price change that should trigger a flag.', 'Products tab: one row per product (price paid, container size, amount used per job).', 'Read cost per job per product; Summary totals the supplies cost for a package.', 'Starting rows are made-up examples.'],
  tips=['Cost per job = price / (container size / amount per job). Waste and dilution differ; measure your own use.'],
  settings=[('Flag if price rose by more than', 0.10, PCT)], lists={'x': ['-']}, logname='Products', logsub='One row per supply.', nin=6,
  cols=[('Product', None, None), ('Price paid ($)', None, MONEY), ('Container size', None, NUM), ('Unit', None, None), ('Amount used per job', None, NUM), ('Previous price ($)', None, MONEY), ('Jobs per container', '=IF(OR(A{r}="",E{r}<=0),"",C{r}/E{r})', NUM), ('Cost per job', '=IF(OR(G{r}="",G{r}<=0),"",B{r}/G{r})', MONEY), ('Price change', '=IF(OR(A{r}="",F{r}<=0),"",B{r}/F{r}-1)', PCT), ('Flag', '=IF(I{r}="","",IF(I{r}>{S0},"Price rose","OK"))', None)],
  rows=[[p[0], p[1], p[2], p[4], p[3], round(p[1] * rnd.choice([.85, .95, 1, 1])), ] for p in pr], cf=[('J6:J205', 'AND($J6<>"",$J6<>"OK")')], sumsub='Supplies cost for a typical job.',
  kpis=[('Products tracked', 'COUNTA([A])', INT), ('Supplies cost per full job (all products)', 'SUM([H])', MONEY), ('Products with price rise', 'COUNTIF([J],"Price rose")', INT)], checks=[]))
qt = [('Jordan - SUV full detail', D(2026, 11, 18), 260, 'Sent'), ('Mia - Sedan interior', D(2026, 11, 25), 130, 'Won'), ('Omar - Truck correction', D(2026, 11, 22), 480, 'Sent'), ('Chloe - Coupe wash', D(2026, 11, 28), 70, 'Lost'), ('Ravi - Van full', D(2026, 11, 30), 320, 'Sent')]
SPECS.append(dict(id='d20261202-B10', slug='detail-quote-follow-up-tracker', title='Detail Quote Follow-Up Tracker', accent='#862e9c', price=15, tagline='Follow up every quote on day 2 and day 7 and win the jobs you were ignoring',
  what='Track quotes with date, amount and status. The sheet schedules a first follow-up and a second follow-up, flags quotes that are due for a nudge, and reports your win rate and the value still open.',
  steps=['Settings: days until first and second follow-up.', 'Quotes tab: one row per quote; set status to Won or Lost when decided.', 'Read the Next action column; Summary shows win rate and open value.', 'Starting rows are made-up examples.'],
  tips=['A follow-up is a polite message from you; keep your own wording. The sheet only reminds you when.'],
  settings=[('First follow-up after (days)', 2, INT), ('Second follow-up after (days)', 7, INT)], lists={'status': ['Sent', 'Won', 'Lost']}, logname='Quotes', logsub='One row per quote.', nin=4,
  cols=[('Customer / job', None, None), ('Quote date', None, 'yyyy-mm-dd'), ('Amount', None, MONEY), ('Status', None, None), ('First follow-up on', '=IF(B{r}="","",B{r}+{S0})', 'yyyy-mm-dd'), ('Second follow-up on', '=IF(B{r}="","",B{r}+{S1})', 'yyyy-mm-dd'), ('Next action', '=IF(B{r}="","",IF(D{r}<>"Sent","Closed",IF(TODAY()>=F{r},"Second follow-up due",IF(TODAY()>=E{r},"First follow-up due","Wait"))))', None)],
  rows=[list(q) for q in qt], valid={3: 'status'}, cf=[('G6:G205', 'AND($G6<>"",$G6<>"Closed",$G6<>"Wait")')], sumsub='Win rate and open value.',
  kpis=[('Quotes sent', 'COUNTA([A])', INT), ('Win rate (of decided)', 'IFERROR(COUNTIF([D],"Won")/(COUNTIF([D],"Won")+COUNTIF([D],"Lost")),0)', PCT), ('Open value', 'SUMIFS([C],[D],"Sent")', MONEY0), ('Won value', 'SUMIFS([C],[D],"Won")', MONEY0)],
  by=dict(title='Status', list='status', cols=[('Count', 'COUNTIF([D],{key})', INT), ('Value', 'SUMIFS([C],[D],{key})', MONEY0)]), checks=[('Summary', 'B6', 5, 0.01, 'count')]))
cc = [('Ana - Model 3', 'Ceramic 5-year', D(2026, 4, 12), 5, 900), ('Greg - Tahoe', 'Ceramic 3-year', D(2026, 6, 2), 3, 650), ('Hina - Civic', 'Ceramic 2-year', D(2026, 9, 14), 2, 450), ('Pete - GT-R', 'Ceramic 5-year', D(2025, 12, 5), 5, 1200)]
SPECS.append(dict(id='d20261202-B11', slug='coating-warranty-and-annual-check-tracker', title='Coating Warranty and Annual Check Tracker', accent='#087f5b', price=18, tagline='Track each coating job, its warranty end and the yearly check-up visit',
  what='Record every coating or protection job with product, installed date, warranty years and price. The sheet gives the warranty end date, the next yearly check, flags checks due, and totals warranty-related revenue.',
  steps=['Settings: window for "check due soon".', 'Coatings tab: one row per job.', 'Read warranty end, next annual check and the flag.', 'Starting rows are made-up examples.'],
  tips=['Warranty terms come from the coating maker and your own contract: the sheet only calculates dates from the years you enter. Not legal advice.'],
  settings=[('"Check due soon" window (days)', 30, INT)], lists={'x': ['-']}, logname='Coatings', logsub='One row per coating job.', nin=5,
  cols=[('Customer / car', None, None), ('Product', None, None), ('Installed on', None, 'yyyy-mm-dd'), ('Warranty (years)', None, INT), ('Price', None, MONEY), ('Warranty ends', '=IF(C{r}="","",EDATE(C{r},12*D{r}))', 'yyyy-mm-dd'), ('Next annual check', '=IF(C{r}="","",EDATE(C{r},12*(INT((TODAY()-C{r})/365.25)+1)))', 'yyyy-mm-dd'), ('Days to check', '=IF(G{r}="","",G{r}-TODAY())', INT), ('Flag', '=IF(H{r}="","",IF(TODAY()>F{r},"Warranty ended",IF(H{r}<={S0},"Check due soon","OK")))', None)],
  rows=[[c[0], c[1], c[2], c[3], c[4]] for c in cc], cf=[('I6:I205', 'AND($I6<>"",$I6<>"OK")')], sumsub='Coating jobs overview.',
  kpis=[('Coating jobs', 'COUNTA([A])', INT), ('Coating revenue', 'SUM([E])', MONEY0), ('Checks due soon', 'COUNTIF([I],"Check due soon")', INT), ('Warranties ended', 'COUNTIF([I],"Warranty ended")', INT)], checks=[('Summary', 'B6', 4, 0.01, 'count')]))
cb = [(D(2026, 11, 3), 'RO-1042', 'Brake squeal', 'Rear pads', 1.2, 38, 'Parts quality'), (D(2026, 11, 9), 'RO-1077', 'A/C weak', 'Recharge', 1.0, 22, 'Missed leak'), (D(2026, 11, 15), 'RO-1101', 'Check engine back', 'O2 sensor', 1.5, 64, 'Wrong diagnosis'), (D(2026, 11, 22), 'RO-1130', 'Vibration', 'Wheel balance', 0.7, 0, 'Rushed job')]
SPECS.append(dict(id='d20261202-B12', slug='comeback-and-warranty-cost-log', title='Comeback and Warranty Cost Log', accent='#c92a2a', price=20, tagline='See what comebacks really cost your shop and the cause behind each one',
  what='Log every comeback or warranty repair with the original RO, the cause, hours spent and parts cost. The sheet prices the hours at your shop rate, totals the cost, shows the most common cause and the comeback rate against the repair orders you did.',
  steps=['Settings: your shop labor cost per hour and how many ROs you did in the period.', 'Comebacks tab: one row per comeback.', 'Read cost per comeback and the cost by cause on Summary.', 'Starting rows are made-up examples.'],
  tips=['Comeback rate = comebacks / ROs completed in the same period. Enter your own RO count in Settings.', 'Labor cost per hour is what the hour costs you, not what you charge.'],
  settings=[('Shop labor cost per hour ($)', 55, MONEY), ('Repair orders completed in the period', 120, INT)], lists={'cause': ['Parts quality', 'Wrong diagnosis', 'Missed leak', 'Rushed job', 'Customer misuse', 'Other']}, logname='Comebacks', logsub='One row per comeback or warranty repair.', nin=7,
  cols=[('Date', None, 'yyyy-mm-dd'), ('Original RO #', None, None), ('Complaint', None, None), ('Fix', None, None), ('Hours spent', None, NUM), ('Parts cost', None, MONEY), ('Cause', None, None), ('Labor cost', '=IF(A{r}="","",E{r}*{S0})', MONEY), ('Total cost', '=IF(A{r}="","",H{r}+F{r})', MONEY)],
  rows=[list(c) for c in cb], valid={6: 'cause'}, cf=[], sumsub='Cost and rate.',
  kpis=[('Comebacks logged', 'COUNT([A])', INT), ('Total comeback cost', 'SUM([I])', MONEY0), ('Comeback rate', 'IFERROR(COUNT([A])/{S1},0)', PCT), ('Average cost per comeback', 'IFERROR(AVERAGE([I]),0)', MONEY)],
  by=dict(title='Cause', list='cause', cols=[('Count', 'COUNTIF([G],{key})', INT), ('Total cost', 'SUMIFS([I],[G],{key})', MONEY0)]), checks=[('Summary', 'B6', 4, 0.01, 'count')]))
# special: product 6 needs fixed lookup tables
def patch6(bk):
    st = bk.sheets['Settings']
    bk.label(st, 14, 3, 'Base hours', color=bk.accent, size=11); bk.label(st, 21, 3, 'Hours factor', color=bk.accent, size=11); bk.label(st, 21, 4, 'Supplies x', color=bk.accent, size=11)
    for i, h in enumerate([0.6, 0.7, 0.9, 1.1]): bk.inp(st, 15 + i, 3, h, NUM)
    for i, (f, q) in enumerate(zip([1, 3, 5, 9], [0.5, 1, 1.5, 2.5])): bk.inp(st, 22 + i, 3, f, NUM); bk.inp(st, 22 + i, 4, q, NUM)
    st.column_dimensions['D'].width = 14
meta = []
for sp in SPECS:
    if sp.get('special'):
        sp['cols'] = [(h, (f.replace('{{H}}', 'Settings!$C$15:$C$18').replace('{{P}}', 'Settings!$C$22:$C$25').replace('{{Q}}', 'Settings!$D$22:$D$25') if f else f), m) for h, f, m in sp['cols']]
    bk = build(sp)
    if sp.get('special'): patch6(bk)
    p = bk.save(OUT); meta.append({'id': sp['id'], 'slug': sp['slug'], 'title': sp['title'], 'price': sp['price'], 'tagline': sp['tagline'], 'file': p, 'checks': bk.checks, 'na_ok': []}); print('built', p)
json.dump(meta, open('meta.json', 'w'), default=str, indent=1)
