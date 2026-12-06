# Lane D 2026-12-07 build1 spreadsheets: D07 Locksmith Price List and Annual Increase Planner, D10 Window Job Quote and Margin Calculator. usage: python3 laneD_b1.py <outdir>
import sys, os, json, math, datetime
sys.path.insert(0, '..')
from xl import *
from openpyxl.styles import Protection
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
def dv_num(ws, rng, lo=0, hi=None):
    d = DataValidation(type='decimal', operator='between' if hi is not None else 'greaterThanOrEqual', formula1=str(lo), formula2=str(hi) if hi is not None else None, allow_blank=True)
    d.error = 'Enter a number' + (' between %s and %s' % (lo, hi) if hi is not None else ' of %s or more' % lo); d.showErrorMessage = True; ws.add_data_validation(d); d.add(rng)
def lock(bk):
    for ws in bk.wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if c.fill and c.fill.fgColor and c.fill.fgColor.rgb in ('00FFF4C2', 'FFFFF4C2'): c.protection = Protection(locked=False)
        ws.protection.sheet = True; ws.protection.formatColumns = False; ws.protection.formatRows = False
def note(ws, r, c, t): ws.cell(r, c, t).font = Font(name=FONT, size=9, italic=True, color='6B7280')
def ceil_to(x, st): return math.ceil(round(x, 6) / st - 1e-9) * st
meta = []
# ===================== D07 LOCKSMITH PRICE LIST =====================
bk = Book('d20261207-D07', 'Locksmith Price List and Annual Increase Planner', '#334155', '$15', 'Price jobs from your real cost, then plan a yearly increase without losing margin.')
bk.start('Enter your vehicle cost per km, hourly cost, monthly fixed costs and the typical drive time and distance of a job. Add your job types with work minutes and parts, and the sheet builds a price list that reaches your target margin, compares it with your own current prices and local market prices, plans an annual increase and shows how many jobs a week you need to cover fixed costs.',
  ['Open Inputs: replace the example costs with your own (hourly cost, vehicle cost per km, insurance, tools, subscriptions, billable hours).', 'On Job Types, list your jobs: work minutes, parts cost, your current price, the share of your work and a local market price you have checked yourself (the sample prices are placeholders).', 'Read Price List: cost per job and the price that reaches your target margin, rounded up to the step you choose.', 'Open Increase to test a yearly price rise (3-5% is an example) against a rise in your costs, and to see break-even jobs per week.', 'Print the Print Sheet for a customer price list.'],
  ['Cost per job = (drive minutes + work minutes) / 60 x (hourly cost + overhead per billable hour) + distance x vehicle cost per km + parts. Price = cost / (1 - target margin), rounded up.', 'Market prices are whatever you enter. No consumer price ranges are included as facts; replace the sample numbers with ones you collect locally.', 'This workbook covers quoting and pricing only. It contains no technical or lock-entry content. Licensing, record-keeping and consumer rules differ by state and locality: check yours. It is not legal or tax advice.'])
st = bk.sheet('Inputs'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 56; st.column_dimensions['C'].width = 16; st.column_dimensions['D'].width = 56
bk.banner(st, 'Inputs', 'Yellow = yours. Example values shown.', 2)
INP = [('Your hourly labor cost ($)', 35, MONEY, 'What an hour of your time costs the business'), ('Vehicle cost per km ($)', 0.55, MONEY, 'Fuel, wear, insurance share: use your own figure'), ('Average drive time per job, total (minutes)', 35, '0', 'There and back, on average'), ('Average distance per job, total (km)', 25, '0.0', 'There and back, on average'),
       ('Insurance per month ($)', 120, MONEY, ''), ('Tools and equipment per month ($)', 60, MONEY, ''), ('Subscriptions and software per month ($)', 80, MONEY, ''), ('Billable hours per month', 100, '0', 'Hours you can realistically bill'), ('Target margin on price (%)', 0.40, '0%', ''), ('Round prices up to the nearest ($)', 5, MONEY, ''), ('Overhead per billable hour ($)', '=IF(C13>0,(C10+C11+C12)/C13,0)', MONEY, 'formula: fixed costs / billable hours'), ('Monthly fixed costs ($)', '=C10+C11+C12', MONEY, 'formula')]
for i, (lab, v, f, nt) in enumerate(INP):
    r = 6 + i; bk.label(st, r, 2, lab, bold=False)
    if isinstance(v, str) and v.startswith('='): bk.calc(st, r, 3, v, f)
    else: bk.inp(st, r, 3, v, f)
    note(st, r, 4, nt)
dv_num(st, 'C6:C13', 0); dv_num(st, 'C14', 0, 0.9); dv_num(st, 'C15', 0.01)
jt = bk.sheet('Job Types'); bk.banner(jt, 'Job types', 'One job per row. Grey = formulas. Sample market prices are placeholders.', 2)
JOBS = [('Lockout', 20, 0, 90, 0.40, 85), ('Cylinder rekey', 30, 12, 110, 0.20, 105), ('Lock installation', 45, 55, 180, 0.25, 170), ('Key programming', 40, 35, 150, 0.15, 140)]
FM = {6: '=IF(B{r}="","",(Inputs!$C$8+C{r})/60*(Inputs!$C$6+Inputs!$C$16))', 7: '=IF(B{r}="","",Inputs!$C$9*Inputs!$C$7)', 8: '=IF(B{r}="","",G{r}+H{r}+D{r})', 9: '=IF(B{r}="","",CEILING(ROUND(I{r}/(1-Inputs!$C$14),6),Inputs!$C$15))', 10: '=IF(OR(B{r}="",E{r}=""),"",(E{r}-I{r})/E{r})', 11: '=IF(OR(B{r}="",J{r}<=0),"",(J{r}-I{r})/J{r})', 12: '=IF(OR(B{r}="",E{r}="",L{r}=""),"",J{r}-L{r})'.replace('L{r}', 'F{r}') if False else '=IF(OR(B{r}="",F{r}=""),"",J{r}-F{r})'}
HD = ['Job', 'Work (minutes)', 'Parts cost ($)', 'Your current price ($)', 'Market price you checked ($)', 'Share of your jobs (%)', 'Labor + overhead cost', 'Vehicle cost', 'Total cost', 'Price at target margin', 'Margin at your current price', 'Margin at the new price', 'New price vs market']
rows = [[j[0], j[1], j[2], j[3], j[5], j[4]] for j in JOBS]
# columns: B job, C work min, D parts, E current price, F market, G share  (inputs idx0-5); formulas idx 6.. -> H..
FM = {6: '=IF(B{r}="","",(Inputs!$C$8+C{r})/60*(Inputs!$C$6+Inputs!$C$16))', 7: '=IF(B{r}="","",Inputs!$C$9*Inputs!$C$7)', 8: '=IF(B{r}="","",H{r}+I{r}+D{r})', 9: '=IF(B{r}="","",CEILING(ROUND(J{r}/(1-Inputs!$C$14),6),Inputs!$C$15))', 10: '=IF(OR(B{r}="",E{r}="",E{r}<=0),"",(E{r}-J{r})/E{r})', 11: '=IF(OR(B{r}="",K{r}<=0),"",(K{r}-J{r})/K{r})', 12: '=IF(OR(B{r}="",F{r}=""),"",K{r}-F{r})'}
FM = {k: v for k, v in FM.items()}
# sanity: HD indexes: 0 B,1 C,2 D,3 E,4 F,5 G,6 H,7 I,8 J,9 K,10 L,11 M,12 N
HD = ['Job', 'Work (minutes)', 'Parts cost ($)', 'Your current price ($)', 'Market price you checked ($)', 'Share of your jobs (%)', 'Labor + overhead cost', 'Vehicle cost', 'Total cost', 'Price at target margin', 'Margin at your current price', 'Margin at the new price', 'New price vs market']
bk.table(jt, 5, 2, HD, rows, [24, 11, 11, 13, 14, 12, 14, 12, 12, 14, 14, 14, 13], {1: '0', 2: MONEY, 3: MONEY, 4: MONEY, 5: '0%', 6: MONEY, 7: MONEY, 8: MONEY, 9: MONEY0, 10: PCT, 11: PCT, 12: MONEY}, FM, extra=8)
jt.row_dimensions[5].height = 46; bk.cf_neg(jt, 'L6:L17'); dv_num(jt, 'C6:G17', 0); dv_num(jt, 'G6:G17', 0, 1)
bk.label(jt, 19, 2, 'Share of jobs adds up to'); bk.calc(jt, 19, 3, '=SUM(G6:G17)', '0%'); bk.calc(jt, 19, 4, '=IF(ROUND(C19,4)=1,"OK","Should total 100%")')
note(jt, 20, 2, 'Market prices: enter prices you collected yourself. The sample numbers are placeholders, not market data.')
pl = bk.sheet('Price List'); pl.column_dimensions['A'].width = 3
for k, w in zip('BCDEF', [26, 16, 16, 16, 18]): pl.column_dimensions[k].width = w
bk.banner(pl, 'Price list', 'Prices that reach your target margin (rounded up).', 2)
bk.head(pl, 5, 2, ['Job', 'Total cost', 'New price', 'Your current price', 'Change'])
for k in range(12):
    r = 6 + k; s = 6 + k
    bk.calc(pl, r, 2, "=IF('Job Types'!B%d=\"\",\"\",'Job Types'!B%d)" % (s, s)); bk.calc(pl, r, 3, "=IF(B%d=\"\",\"\",'Job Types'!J%d)" % (r, s), MONEY); bk.calc(pl, r, 4, "=IF(B%d=\"\",\"\",'Job Types'!K%d)" % (r, s), MONEY0); bk.calc(pl, r, 5, "=IF(OR(B%d=\"\",'Job Types'!E%d=\"\"),\"\",'Job Types'!E%d)" % (r, s, s), MONEY0); bk.calc(pl, r, 6, '=IF(OR(B%d="",E%d=""),"",D%d-E%d)' % (r, r, r, r), MONEY0)
bk.cf_neg(pl, 'F6:F17')
inc = bk.sheet('Increase'); inc.column_dimensions['A'].width = 3; inc.column_dimensions['B'].width = 60; inc.column_dimensions['C'].width = 18; inc.column_dimensions['D'].width = 50
bk.banner(inc, 'Annual increase planner', 'Test a yearly price rise against a rise in your costs.', 2)
bk.label(inc, 6, 2, 'Price increase you are considering (%)', bold=False); bk.inp(inc, 6, 3, 0.04, '0.0%'); note(inc, 6, 4, 'Example 4% (3-5% is a common range to test). Your call.')
bk.label(inc, 7, 2, 'Expected rise in your costs this year (%)', bold=False); bk.inp(inc, 7, 3, 0.03, '0.0%'); note(inc, 7, 4, 'Your own estimate: fuel, parts, insurance')
bk.label(inc, 8, 2, 'Jobs you expect per month', bold=False); bk.inp(inc, 8, 3, 60, '0')
dv_num(inc, 'C6:C7', 0, 0.5); dv_num(inc, 'C8', 0)
JT = lambda c: "'Job Types'!$%s$6:$%s$17" % (c, c)
IR = [('Average price now (weighted by your job mix)', '=SUMPRODUCT(%s,%s)' % (JT('E'), JT('G')), MONEY, ''), ('Average cost now (weighted)', '=SUMPRODUCT(%s,%s)' % (JT('J'), JT('G')), MONEY, ''), ('Average margin now', '=IF(C10>0,(C10-C11)/C10,0)', PCT, ''), ('Average price after the increase', '=C10*(1+C6)', MONEY, ''), ('Average cost after cost rise', '=C11*(1+C7)', MONEY, ''), ('Average margin after', '=IF(C13>0,(C13-C14)/C13,0)', PCT, ''),
      ('Extra revenue per year from the price increase', '=(C13-C10)*C8*12', MONEY, 'assumes you keep the same number of jobs'), ('Extra cost per year from the cost rise', '=(C14-C11)*C8*12', MONEY, ''), ('NET effect per year', '=C16-C17', MONEY, ''), ('Price increase needed to keep today\'s margin', '=IF(C10>0,(C14/(1-C12))/C10-1,0)', PCT, 'cost after rise / (1 - margin now), vs price now'),
      ('Monthly fixed costs', '=Inputs!C17', MONEY, ''), ('Average variable cost per job now (labor, vehicle, parts)', '=C11-(C20/MAX(C8,1))', MONEY, 'average cost less fixed overhead per job at your volume'), ('Average contribution per job (price - variable cost)', '=C10-C21', MONEY, ''), ('Break-even jobs per month (cover fixed costs)', '=IF(C22>0,C20/C22,"n/a")', '0.0', ''), ('Break-even jobs per week', '=IF(ISNUMBER(C23),C23*12/52,"n/a")', '0.0', '52 weeks')]
for i, (lab, fx, f, nt) in enumerate(IR):
    r = 10 + i; bold = lab.isupper() or lab.startswith('NET') or lab.startswith('Break-even jobs per week'); bk.label(inc, r, 2, lab, bold=bold); bk.calc(inc, r, 3, fx, f, bold=bold); note(inc, r, 4, nt)
bk.cf_neg(inc, 'C18')
pr = bk.sheet('Print Sheet'); pr.column_dimensions['A'].width = 3; pr.column_dimensions['B'].width = 40; pr.column_dimensions['C'].width = 16
pr.cell(2, 2, 'Price list').font = Font(name=FONT, bold=True, size=22, color=bk.accent); pr.cell(3, 2, 'Prices are starting prices. Final price confirmed before work begins.').font = Font(name=FONT, size=10, italic=True, color='6B7280')
bk.head(pr, 5, 2, ['Service', 'Price'])
for k in range(12):
    r = 6 + k; bk.calc(pr, r, 2, "=IF('Price List'!B%d=\"\",\"\",'Price List'!B%d)" % (r, r)); bk.calc(pr, r, 3, "=IF(B%d=\"\",\"\",'Price List'!D%d)" % (r, r), MONEY0)
# expected
hour, vkm, dmin, dkm, ins, tools, subs, bh, tm, step = 35, .55, 35, 25, 120, 60, 80, 100, .40, 5; fixed = ins + tools + subs; oh = fixed / bh
exp = {('Inputs', 'C16'): oh, ('Inputs', 'C17'): fixed}; W = []
for k, (nm, wm, parts, cur, share, mkt) in enumerate(JOBS):
    r = 6 + k; lab = (dmin + wm) / 60 * (hour + oh); veh = dkm * vkm; cost = lab + veh + parts; price = ceil_to(cost / (1 - tm), step)
    exp.update({('Job Types', 'H%d' % r): lab, ('Job Types', 'I%d' % r): veh, ('Job Types', 'J%d' % r): cost, ('Job Types', 'K%d' % r): price, ('Job Types', 'L%d' % r): (cur - cost) / cur, ('Job Types', 'M%d' % r): (price - cost) / price, ('Job Types', 'N%d' % r): price - mkt, ('Price List', 'D%d' % r): price, ('Print Sheet', 'C%d' % r): price}); W.append((cur, cost, share, price))
ap = sum(c * s for c, _, s, _ in W); ac = sum(co * s for _, co, s, _ in W); ap2 = ap * 1.04; ac2 = ac * 1.03; jm = 60; var = ac - fixed / jm; contrib = ap - var
exp.update({('Increase', 'C10'): ap, ('Increase', 'C11'): ac, ('Increase', 'C12'): (ap - ac) / ap, ('Increase', 'C13'): ap2, ('Increase', 'C14'): ac2, ('Increase', 'C15'): (ap2 - ac2) / ap2, ('Increase', 'C16'): (ap2 - ap) * jm * 12, ('Increase', 'C17'): (ac2 - ac) * jm * 12, ('Increase', 'C18'): (ap2 - ap) * jm * 12 - (ac2 - ac) * jm * 12, ('Increase', 'C19'): (ac2 / (1 - (ap - ac) / ap)) / ap - 1, ('Increase', 'C21'): var, ('Increase', 'C22'): contrib, ('Increase', 'C23'): fixed / contrib, ('Increase', 'C24'): fixed / contrib * 12 / 52, ('Job Types', 'C19'): 1.0})
for (s, c), v in exp.items(): bk.check(s, c, round(v, 6), 0.001, 'hand-computed in Python: lockout = (35 + 20) min x (35 + overhead 2.6) + 25 km x 0.55')
lock(bk); p = bk.save(OUT); meta.append({'id': bk.id, 'file': p, 'checks': bk.checks, 'na_ok': []})
# ===================== D10 WINDOW JOB QUOTE AND MARGIN =====================
def build_window(book_id, title, openings, outdir, final=True):
    Book.REG.clear()
    bk = Book(book_id, 'Window Job Quote and Margin Calculator', '#0369A1', '$19', 'Price a window job per opening, see the job margin and stop small jobs from losing money.')
    bk.start('List each opening with its unit cost, install hours, wall-depth factor and trim. The sheet adds your setup, permit, disposal and overhead, shows the price that reaches your target margin, adds a small-job surcharge when the job has few openings, compares your actual bid, and builds a customer quote page. After the job, the Actuals sheet shows where the real cost differed.',
      ['Open Settings: type your labor cost per hour, overhead %, target margin, fixed job costs and the small-job rule.', 'On Openings, enter one row per window or door: label, size, type, unit cost, install hours, wall-depth factor (1.0 = standard) and trim cost.', 'Read the Job sheet: total cost, price at target margin, small-job surcharge, margin at your bid and a per-opening comparison with a reference figure.', 'Print the Quote sheet for the customer, then fill in Actuals after the job.'],
      ['Opening cost = unit cost + install hours x depth factor x labor rate + trim. Job cost = openings + setup/travel + permit + disposal, plus overhead %. Price = cost / (1 - target margin), plus the small-job surcharge if the opening count is below your threshold.', 'The $600 average cost per installed window used as a reference comes from a public research summary found through search (not re-verified). It is a labelled reference, not a target: your windows, labor and region differ.', 'Surcharge and margin settings are examples: set your own. Permit and code rules differ by locality and are not covered. This is not legal or tax advice.'])
    st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 54; st.column_dimensions['C'].width = 16; st.column_dimensions['D'].width = 54
    bk.banner(st, 'Settings', 'Yellow = yours. Example values shown.', 2)
    SET = [('Labor cost per hour ($)', 45, MONEY, ''), ('Overhead (% of job cost)', 0.15, '0%', ''), ('Target margin on price (%)', 0.35, '0%', ''), ('Setup and travel for the job ($)', 120, MONEY, 'Fixed cost per job'), ('Permit ($)', 85, MONEY, ''), ('Disposal ($)', 60, MONEY, ''), ('Small job: fewer openings than', 4, '0', 'Example rule'), ('Small-job surcharge (% of price)', 0.12, '0%', 'Example: set your own'), ('Reference: average installed cost per window ($)', 600, MONEY, 'REFERENCE ONLY (research summary), not a target'), ('Customer or job name (for the quote)', 'Sample job', None, '')]
    for i, (lab, v, f, nt) in enumerate(SET): r = 6 + i; bk.label(st, r, 2, lab, bold=False); bk.inp(st, r, 3, v, f); note(st, r, 4, nt)
    dv_num(st, 'C6:C13', 0); dv_num(st, 'C7:C8', 0, 0.9); dv_num(st, 'C13', 0, 1); dv_num(st, 'C14', 0)
    op = bk.sheet('Openings'); bk.banner(op, 'Openings', 'One row per opening. Grey = formulas.', 2)
    FM = {8: '=IF(B{r}="","",IF(AND(C{r}<>"",D{r}<>""),C{r}*D{r}/144,0))', 9: '=IF(B{r}="","",H{r}*I{r}*Settings!$C$6)', 10: '=IF(B{r}="","",G{r}+K{r}+J{r}+L{r}*0)'}
    # inputs idx0..7: B label, C width, D height, E type, F unit cost, G install hours, H depth factor, I trim ; formulas idx8.. -> J area, K labor, L opening cost
    FM = {8: '=IF(B{r}="","",IF(AND(C{r}<>"",D{r}<>""),C{r}*D{r}/144,0))', 9: '=IF(B{r}="","",G{r}*H{r}*Settings!$C$6)', 10: '=IF(B{r}="","",F{r}+K{r}+I{r})'}
    bk.table(op, 5, 2, ['Opening', 'Width (in)', 'Height (in)', 'Type', 'Unit / glass cost ($)', 'Install hours', 'Wall-depth factor', 'Trim cost ($)', 'Area (sq ft)', 'Labor cost', 'Opening cost'], openings, [18, 10, 10, 18, 14, 11, 12, 11, 11, 12, 13], {1: '0', 2: '0', 4: MONEY, 5: '0.00', 6: '0.00', 7: MONEY, 8: '0.0', 9: MONEY, 10: MONEY}, FM, extra=30 - len(openings))
    op.row_dimensions[5].height = 36; dv_num(op, 'C6:I35', 0)
    jb = bk.sheet('Job'); jb.column_dimensions['A'].width = 3; jb.column_dimensions['B'].width = 58; jb.column_dimensions['C'].width = 18; jb.column_dimensions['D'].width = 50
    bk.banner(jb, 'Job costs and price', 'All formulas, except your bid.', 2)
    OR = lambda c: 'Openings!$%s$6:$%s$35' % (c, c)
    JR = [('Number of openings', '=COUNTA(%s)' % OR('B'), '0', ''), ('Total glass / unit cost', '=SUM(%s)' % OR('F'), MONEY, ''), ('Total labor cost', '=SUM(%s)' % OR('K'), MONEY, ''), ('Total trim cost', '=SUM(%s)' % OR('I'), MONEY, ''), ('Setup, permit and disposal', '=Settings!C9+Settings!C10+Settings!C11', MONEY, ''), ('Job cost before overhead', '=C11+C12+C13+C14', MONEY, ''), ('Overhead', '=C15*Settings!C7', MONEY, ''), ('TOTAL COST', '=C15+C16', MONEY, ''), ('Price at target margin', '=IF(Settings!C8<1,C17/(1-Settings!C8),0)', MONEY, ''), ('Small job?', '=IF(C10<Settings!C12,"Yes: fewer than "&Settings!C12&" openings","No")', None, ''), ('Small-job surcharge', '=IF(C10<Settings!C12,C18*Settings!C13,0)', MONEY, ''), ('RECOMMENDED PRICE', '=C18+C20', MONEY, ''), ('Recommended price per opening', '=IF(C10>0,C21/C10,0)', MONEY, ''),
          ('Reference per window (research summary, not a target)', '=Settings!C14', MONEY, 'compare, do not copy'), ('Your bid or quote to the customer ($)', None, MONEY, 'type your bid'), ('Margin at your bid', '=IF(C24>0,(C24-C17)/C24,"")', PCT, ''), ('Bid vs recommended price', '=IF(C24>0,C24-C21,"")', MONEY, ''), ('Check', '=IF(C24="","Enter your bid",IF(C25<Settings!C8,"Below your target margin","Meets your target margin"))', None, '')]
    for i, (lab, fx, f, nt) in enumerate(JR):
        r = 10 + i; bold = lab.isupper() or lab.startswith('RECOMMENDED'); bk.label(jb, r, 2, lab, bold=bold)
        if fx is None: bk.inp(jb, r, 3, 2900 if final else 600, f)
        else: bk.calc(jb, r, 3, fx, f, bold=bold)
        note(jb, r, 4, nt)
    jb.column_dimensions['C'].width = 30; bk.cf_formula(jb, 'C27', 'LEFT($C$27,5)="Below"', 'FEE2E2', 'B91C1C'); bk.cf_neg(jb, 'C26')
    qt = bk.sheet('Quote'); qt.column_dimensions['A'].width = 3
    for k, w in zip('BCDE', [30, 14, 22, 16]): qt.column_dimensions[k].width = w
    qt.cell(2, 2, '="Window quote: "&Settings!C15').font = Font(name=FONT, bold=True, size=20, color=bk.accent); qt.cell(3, 2, 'Price per opening is the job price shared by opening cost.').font = Font(name=FONT, size=10, italic=True, color='6B7280')
    bk.head(qt, 5, 2, ['Opening', 'Size (in)', 'Type', 'Price'])
    for k in range(30):
        r = 6 + k; s = 6 + k
        bk.calc(qt, r, 2, '=IF(Openings!B%d="","",Openings!B%d)' % (s, s)); bk.calc(qt, r, 3, '=IF(Openings!B%d="","",Openings!C%d&" x "&Openings!D%d)' % (s, s, s)); bk.calc(qt, r, 4, '=IF(Openings!B%d="","",Openings!E%d)' % (s, s)); bk.calc(qt, r, 5, '=IF(OR(Openings!B%d="",SUM(Openings!$L$6:$L$35)=0),"",Job!$C$21*Openings!L%d/SUM(Openings!$L$6:$L$35))' % (s, s), MONEY)
    qt.cell(37, 2, 'TOTAL').font = Font(name=FONT, bold=True); bk.calc(qt, 37, 5, '=Job!C21', MONEY, bold=True)
    ac = bk.sheet('Actuals'); ac.column_dimensions['A'].width = 3; ac.column_dimensions['B'].width = 52; ac.column_dimensions['C'].width = 16; ac.column_dimensions['D'].width = 16; ac.column_dimensions['E'].width = 16
    bk.banner(ac, 'Actuals after the job', 'Type what really happened. The estimate comes from the Job sheet.', 2)
    bk.head(ac, 5, 2, ['', 'Estimate', 'Actual', 'Variance'])
    A = [('Glass / units', '=Job!C11', 2400 if final else 410), ('Labor (cost of hours worked)', '=Job!C12', 1300 if final else 150), ('Trim', '=Job!C13', 240 if final else 30), ('Setup, permit, disposal', '=Job!C14', 265 if final else 300), ('Overhead', '=Job!C16', None)]
    for i, (lab, est, act) in enumerate(A):
        r = 6 + i; bk.label(ac, r, 2, lab, bold=False); bk.calc(ac, r, 3, est, MONEY)
        if act is None: bk.calc(ac, r, 4, '=SUM(D6:D9)*Settings!C7', MONEY)
        else: bk.inp(ac, r, 4, act, MONEY)
        bk.calc(ac, r, 5, '=D%d-C%d' % (r, r), MONEY)
    bk.label(ac, 11, 2, 'TOTAL COST', bold=True); bk.calc(ac, 11, 3, '=SUM(C6:C10)', MONEY, bold=True); bk.calc(ac, 11, 4, '=SUM(D6:D10)', MONEY, bold=True); bk.calc(ac, 11, 5, '=D11-C11', MONEY, bold=True)
    bk.label(ac, 12, 2, 'Price charged ($)', bold=False); bk.inp(ac, 12, 4, 2900 if final else 600, MONEY); bk.label(ac, 13, 2, 'Margin on the job', bold=True); bk.calc(ac, 13, 3, '=IF(Job!C24>0,(Job!C24-C11)/Job!C24,"")', PCT); bk.calc(ac, 13, 4, '=IF(D12>0,(D12-D11)/D12,"")', PCT, bold=True); bk.calc(ac, 13, 5, '=IF(AND(ISNUMBER(C13),ISNUMBER(D13)),D13-C13,"")', PCT)
    bk.cf_neg(ac, 'E6:E11')
    # expected
    ue = 0; n = len(openings); tg = sum(o[4] for o in openings); lb = sum(o[5] * o[6] * 45 for o in openings); tr = sum(o[7] for o in openings); fixed = 120 + 85 + 60; pre = tg + lb + tr + fixed; ovh = pre * .15; tc = pre + ovh; price = tc / (1 - .35); small = n < 4; sur = price * .12 if small else 0; rec = price + sur
    bidamt = 2900 if final else 600
    exp = {('Job', 'C10'): n, ('Job', 'C11'): tg, ('Job', 'C12'): lb, ('Job', 'C13'): tr, ('Job', 'C14'): fixed, ('Job', 'C15'): pre, ('Job', 'C16'): ovh, ('Job', 'C17'): tc, ('Job', 'C18'): price, ('Job', 'C20'): sur, ('Job', 'C21'): rec, ('Job', 'C22'): rec / n, ('Job', 'C25'): (bidamt - tc) / bidamt, ('Job', 'C26'): bidamt - rec, ('Job', 'C27'): ('Below your target margin' if (bidamt - tc) / bidamt < .35 else 'Meets your target margin'), ('Job', 'C19'): ('Yes: fewer than 4 openings' if small else 'No')}
    r0 = openings[0]; exp[('Openings', 'J6')] = r0[1] * r0[2] / 144; exp[('Openings', 'K6')] = r0[5] * r0[6] * 45; exp[('Openings', 'L6')] = r0[4] + r0[5] * r0[6] * 45 + r0[7]
    exp[('Quote', 'E6')] = rec * (r0[4] + r0[5] * r0[6] * 45 + r0[7]) / (tg + lb + tr); exp[('Quote', 'E37')] = rec
    if final: exp.update({('Actuals', 'C11'): tc, ('Actuals', 'D10'): (2400 + 1300 + 240 + 265) * .15, ('Actuals', 'D11'): (2400 + 1300 + 240 + 265) * 1.15, ('Actuals', 'E11'): (2400 + 1300 + 240 + 265) * 1.15 - tc, ('Actuals', 'D13'): (2900 - (2400 + 1300 + 240 + 265) * 1.15) / 2900})
    for (s, c), v in exp.items(): bk.check(s, c, v if isinstance(v, str) else round(v, 6), 0.001, 'hand-computed in Python (%d openings)' % n)
    lock(bk); p = bk.save(outdir); return {'id': book_id, 'file': p, 'checks': bk.checks, 'na_ok': []}
TY = ['Double-hung', 'Casement', 'Picture', 'Slider']
OPEN12 = []
for i in range(12): OPEN12.append(['Window %d' % (i + 1), 30 + (i % 4) * 6, 48 + (i % 3) * 6, TY[i % 4], 180 + 15 * i, 1.5 + (i % 3) * 0.25, 1.0 if i % 4 else 1.25, 20 + 2 * i])
OPEN2 = [['Bedroom window', 36, 60, 'Double-hung', 210, 2.0, 1.0, 25], ['Kitchen window', 48, 36, 'Slider', 260, 2.5, 1.25, 30]]
meta.append(build_window('d20261207-D10', 'Window Job Quote and Margin Calculator', OPEN12, OUT))
tdir = os.path.join(OUT, 'test2'); os.makedirs(tdir, exist_ok=True); meta.append(build_window('d20261207-D10T2', 'two-window test variant', OPEN2, tdir, final=False))
json.dump(meta, open('meta.json', 'w'), indent=1, default=str); print('built', [m['id'] for m in meta])
