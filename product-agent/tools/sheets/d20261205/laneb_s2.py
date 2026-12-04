# Lane B 2026-12-05 S2: three formula workbooks (openpyxl, real formulas). usage: python3 laneb_s2.py <outdir>
import sys, os, datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
ACC = '1F6F5C'
HF = Font(bold=True, color='FFFFFF'); HFILL = PatternFill('solid', fgColor=ACC)
INP = PatternFill('solid', fgColor='FFF4C2'); CALC = PatternFill('solid', fgColor='E8F3EF')
thin = Side(style='thin', color='C9D3CF'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
RED = PatternFill('solid', bgColor='F8D0CC', fgColor='F8D0CC')
USD = '$#,##0.00'; USD0 = '$#,##0'; PCT = '0.0%'; NUM = '0.0'; NUM2 = '0.00'

def banner(ws, title, sub):
    ws.sheet_view.showGridLines = False
    ws['B2'] = title; ws['B2'].font = Font(bold=True, size=18, color=ACC)
    ws['B3'] = sub; ws['B3'].font = Font(italic=True, color='5D6B67'); ws.column_dimensions['A'].width = 3

def head(ws, row, labels, col=2):
    for i, l in enumerate(labels):
        c = ws.cell(row=row, column=col + i, value=l); c.font = HF; c.fill = HFILL
        c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True); c.border = BOX
    ws.row_dimensions[row].height = 34

def put(ws, ref, v, fmt=None, inp=False, bold=False, wrap=False):
    c = ws[ref]; c.value = v; c.border = BOX
    if fmt: c.number_format = fmt
    c.fill = INP if inp else (CALC if isinstance(v, str) and v.startswith('=') else PatternFill())
    if bold: c.font = Font(bold=True)
    if wrap: c.alignment = Alignment(wrap_text=True, vertical='top')
    return c

def lab(ws, ref, text, bold=False):
    ws[ref] = text; ws[ref].border = BOX
    if bold: ws[ref].font = Font(bold=True)

def note(ws, ref, text):
    ws[ref] = text; ws[ref].font = Font(italic=True, color='5D6B67')

def start_here(wb, title, sub, how, notes):
    ws = wb.active; ws.title = 'Start Here'; banner(ws, title, sub); ws.column_dimensions['B'].width = 110
    r = 5
    for hd, items in (('HOW TO USE', how), ('NOTES', notes)):
        ws.cell(row=r, column=2, value=hd).font = Font(bold=True, color=ACC, size=12); r += 1
        for t in items:
            c = ws.cell(row=r, column=2, value=t); c.alignment = Alignment(wrap_text=True, vertical='top')
            ws.row_dimensions[r].height = 15 * (1 + len(t) // 105); r += 1
        r += 1

def dv(ws, kind, rng, **kw):
    d = DataValidation(type=kind, showErrorMessage=True, allow_blank=True, **kw); ws.add_data_validation(d); d.add(rng); return d

# =====================================================================
# B02  SEO Retainer Scope and Price Sheet
# =====================================================================
def seo_retainer():
    wb = Workbook()
    start_here(wb, 'SEO Retainer Scope and Price Sheet', 'Write the scope into the price: fixed deliverables, hours, tool costs and your real hourly rate.',
      ['1. Deliverables: list what you can deliver each month with the hours each one really takes. Yellow cells are yours.',
       '2. Packages: for 3 tiers, type how many of each deliverable per month (0.25 = once a quarter).',
       '3. Costs: list your monthly tool stack and how many clients share each tool. The tool share per client is calculated.',
       '4. Pricing: set your target hourly rate, admin hours and buffer. You get the minimum monthly price per package. Type the price you will quote: the sheet shows your effective hourly rate and margin.',
       '5. Benchmarks compares your rate with editable reference numbers. Scope Text builds the proposal wording. Client P&L tracks hours against fee over 6 months.'],
      ['The benchmark row (about $1,349 average retainer, about $72 average hourly, from a published freelancer survey) is an EXAMPLE: check the source date, compare with your own market and replace it.',
       'Example deliverables, hours and prices are made up. Works in Excel, Google Sheets and LibreOffice. No macros. Not financial advice.'])
    wd = wb.create_sheet('Deliverables'); banner(wd, 'Deliverables', 'Your menu. Hours each = real time including prep and sending. Rows 6 to 17.')
    for col, w in zip('BCDE', (34, 12, 70, 4)): wd.column_dimensions[col].width = w
    head(wd, 5, ['Deliverable', 'Hours each', 'Client-facing description'])
    dl = [('Technical SEO audit', 8, 'Full crawl, issues ranked by impact, fix list'), ('Keyword research refresh', 4, 'Updated keyword map and priorities'),
          ('Content brief', 1.5, 'Brief with target query, outline and internal links'), ('On-page optimisation (per page)', 1, 'Titles, headings, copy and internal links updated'),
          ('Link outreach batch (5 outreach emails)', 6, 'Prospecting and outreach to relevant sites'), ('Monthly report', 2, 'One-page results report and recommendations'),
          ('Strategy call', 1, 'Review results and agree priorities'), ('Local profile update', 2, 'Google Business Profile posts, Q&A and photos'),
          ('Content edit and review', 1, 'Edit a draft for SEO and accuracy'), ('Technical fixes (per batch)', 3, 'Implement redirects, schema and speed fixes')]
    for i in range(12):
        r = 6 + i; d = dl[i] if i < len(dl) else (None, None, None)
        put(wd, 'B%d' % r, d[0], inp=True); put(wd, 'C%d' % r, d[1], NUM, inp=True); put(wd, 'D%d' % r, d[2], inp=True)
    dv(wd, 'decimal', 'C6:C17', operator='greaterThanOrEqual', formula1='0', error='Enter hours of 0 or more')
    wp = wb.create_sheet('Packages'); banner(wp, 'Packages', 'Counts per month for each tier (0.25 = once a quarter). Hours are calculated.')
    for col, w in zip('BCDEF', (34, 12, 12, 12, 12)): wp.column_dimensions[col].width = w
    head(wp, 5, ['Deliverable', 'Hours each', 'Starter', 'Standard', 'Growth'])
    cnt = {'Starter': [0.25, 0.25, 2, 4, 0, 1, 0.5, 0, 0, 0], 'Standard': [0.25, 0.5, 4, 8, 1, 1, 1, 1, 2, 1], 'Growth': [0.33, 1, 8, 12, 2, 1, 2, 2, 4, 2]}
    for i in range(12):
        r = 6 + i
        put(wp, 'B%d' % r, '=IF(Deliverables!B%d="","",Deliverables!B%d)' % (r, r)); put(wp, 'C%d' % r, '=IF(Deliverables!B%d="","",Deliverables!C%d)' % (r, r), NUM)
        for col, nm in zip('DEF', ('Starter', 'Standard', 'Growth')): put(wp, '%s%d' % (col, r), cnt[nm][i] if i < 10 else None, NUM2, inp=True)
    lab(wp, 'B18', 'Deliverable hours per month', True)
    for col in 'DEF': put(wp, '%s18' % col, '=SUMPRODUCT($C$6:$C$17,%s6:%s17)' % (col, col), NUM, bold=True)
    for r in range(6, 18): wp['C%d' % r].number_format = NUM
    dv(wp, 'decimal', 'D6:F17', operator='greaterThanOrEqual', formula1='0', error='Enter a count of 0 or more')
    wc = wb.create_sheet('Costs'); banner(wc, 'Costs', 'Monthly tool stack. The share per client = tool cost / clients sharing it.')
    for col, w in zip('BCDE', (34, 16, 16, 18)): wc.column_dimensions[col].width = w
    head(wc, 5, ['Tool', 'Monthly cost', 'Clients sharing', 'Cost per client'])
    tools = [('Rank tracker', 99, 8), ('Site crawler', 149, 10), ('Reporting dashboard', 49, 8), ('Backlink tool', 129, 10), ('Other', 20, 8)]
    for i in range(8):
        r = 6 + i; t = tools[i] if i < len(tools) else (None, None, None)
        put(wc, 'B%d' % r, t[0], inp=True); put(wc, 'C%d' % r, t[1], USD, inp=True); put(wc, 'D%d' % r, t[2], '0', inp=True)
        put(wc, 'E%d' % r, '=IF(OR(C%d="",D%d=""),0,C%d/MAX(D%d,1))' % (r, r, r, r), USD)
    lab(wc, 'B14', 'Tool cost per client per month', True); put(wc, 'E14', '=SUM(E6:E13)', USD, bold=True)
    dv(wc, 'decimal', 'C6:C13', operator='greaterThanOrEqual', formula1='0', error='Enter 0 or more'); dv(wc, 'whole', 'D6:D13', operator='greaterThanOrEqual', formula1='1', error='At least 1 client')
    wr = wb.create_sheet('Pricing'); banner(wr, 'Pricing', 'Minimum monthly price per package, and what your quoted price really pays you.')
    wr.column_dimensions['B'].width = 46
    for col in 'CDE': wr.column_dimensions[col].width = 16
    lab(wr, 'B5', 'Target hourly rate'); put(wr, 'C5', 60, USD, inp=True)
    lab(wr, 'B6', 'Admin and reporting hours per client per month (not in deliverables)'); put(wr, 'C6', 1.5, NUM, inp=True)
    lab(wr, 'B7', 'Buffer for scope creep and surprises'); put(wr, 'C7', 0.10, PCT, inp=True)
    dv(wr, 'decimal', 'C5:C6', operator='greaterThanOrEqual', formula1='0', error='Enter 0 or more'); dv(wr, 'decimal', 'C7', operator='between', formula1='0', formula2='0.9', error='0% to 90%')
    head(wr, 9, ['Per month', 'Starter', 'Standard', 'Growth'])
    PR = [('Deliverable hours', '=Packages!{c}18', NUM), ('Admin and reporting hours', '=$C$6', NUM), ('Total hours', '={c}10+{c}11', NUM),
          ('Labour at target rate', '={c}12*$C$5', USD0), ('Tool cost per client', '=Costs!$E$14', USD0), ('Buffer', '=({c}13+{c}14)*$C$7', USD0),
          ('MINIMUM MONTHLY PRICE', '={c}13+{c}14+{c}15', USD0)]
    for i, (l, f, fmt) in enumerate(PR):
        r = 10 + i; lab(wr, 'B%d' % r, l, bold=(i == 6))
        for col, pc in zip('CDE', 'DEF'):
            put(wr, '%s%d' % (col, r), f.replace('{c}', col).replace('Packages!%s18' % '{c}', 'Packages!%s18' % pc) if i != 0 else '=Packages!%s18' % pc, fmt, bold=(i == 6))
    lab(wr, 'B18', 'PRICE YOU QUOTE (type it)', True)
    for col, v in zip('CDE', (1000, 2500, 4000)): put(wr, '%s18' % col, v, USD0, inp=True)
    lab(wr, 'B19', 'Effective hourly rate (after tools)')
    lab(wr, 'B20', 'Margin over minimum price')
    lab(wr, 'B21', 'Status')
    for col in 'CDE':
        put(wr, '%s19' % col, '=IF(%s12=0,0,(%s18-%s14)/%s12)' % (col, col, col, col), USD)
        put(wr, '%s20' % col, '=%s18-%s16' % (col, col), USD0)
        put(wr, '%s21' % col, '=IF(%s18<%s16,"Below minimum price","OK")' % (col, col))
    wr.conditional_formatting.add('C21:E21', FormulaRule(formula=['C21="Below minimum price"'], fill=RED, font=Font(color='B3261E', bold=True)))
    wr.conditional_formatting.add('C19:E19', FormulaRule(formula=['C19<$C$5'], fill=RED))
    wbm = wb.create_sheet('Benchmarks'); banner(wbm, 'Benchmarks', 'EXAMPLE reference numbers from a published freelancer survey. Check the date, compare with your market, replace.')
    wbm.column_dimensions['B'].width = 42
    for col in 'CDE': wbm.column_dimensions[col].width = 18
    head(wbm, 5, ['Reference', 'Value', 'Your Standard package', 'Difference'])
    lab(wbm, 'B6', 'Average freelancer SEO retainer per month (EXAMPLE)'); put(wbm, 'C6', 1349, USD0, inp=True); put(wbm, 'D6', '=Pricing!D18', USD0); put(wbm, 'E6', '=D6-C6', USD0)
    lab(wbm, 'B7', 'Average freelancer hourly rate (EXAMPLE)'); put(wbm, 'C7', 72, USD, inp=True); put(wbm, 'D7', '=Pricing!D19', USD); put(wbm, 'E7', '=D7-C7', USD)
    note(wbm, 'B9', 'Source: published SEO freelancer pricing survey, figures rounded, date to be checked by you. These are averages, not targets.')
    wt = wb.create_sheet('Scope Text'); banner(wt, 'Scope Text', 'Copy these into your proposal. They update from the Packages sheet.')
    wt.column_dimensions['B'].width = 14; wt.column_dimensions['C'].width = 120
    for k, (nm, col) in enumerate((('Starter', 'D'), ('Standard', 'E'), ('Growth', 'F'))):
        r = 6 + k * 2; lab(wt, 'B%d' % r, nm, True)
        parts = '&'.join('IF(Packages!%s%d>0,Packages!%s%d&" x "&Packages!B%d&"; ","")' % (col, i, col, i, i) for i in range(6, 18))
        put(wt, 'C%d' % r, '="Each month: "&%s&"Price: "&TEXT(Pricing!%s18,"$#,##0")&" per month."' % (parts, 'CDE'[k]), wrap=True)
        wt.row_dimensions[r].height = 60
    wl = wb.create_sheet('Client P&L'); banner(wl, 'Client P&L', 'Log hours and fee for one client over 6 months. Yellow = yours (EXAMPLE).')
    for col, w in zip('BCDEFG', (14, 14, 14, 16, 16, 16)): wl.column_dimensions[col].width = w
    head(wl, 5, ['Month', 'Hours logged', 'Fee billed', 'Tool share', 'Effective hourly', 'Status'])
    for i, (m, h, fe) in enumerate((('Month 1', 14, 1500), ('Month 2', 16, 1500), ('Month 3', 19, 1500), ('Month 4', 30, 1500), ('Month 5', 15, 1500), ('Month 6', 17, 1500))):
        r = 6 + i; put(wl, 'B%d' % r, m, inp=True); put(wl, 'C%d' % r, h, NUM, inp=True); put(wl, 'D%d' % r, fe, USD0, inp=True); put(wl, 'E%d' % r, '=Costs!$E$14', USD0)
        put(wl, 'F%d' % r, '=IF(C%d=0,0,(D%d-E%d)/C%d)' % (r, r, r, r), USD); put(wl, 'G%d' % r, '=IF(F%d<Pricing!$C$5,"Below target rate","OK")' % r)
    lab(wl, 'B12', 'Total / average', True); put(wl, 'C12', '=SUM(C6:C11)', NUM, bold=True); put(wl, 'D12', '=SUM(D6:D11)', USD0, bold=True); put(wl, 'E12', '=SUM(E6:E11)', USD0)
    put(wl, 'F12', '=IF(C12=0,0,(D12-E12)/C12)', USD, bold=True); put(wl, 'G12', '=IF(F12<Pricing!$C$5,"Below target rate","OK")')
    wl.conditional_formatting.add('G6:G12', FormulaRule(formula=['G6="Below target rate"'], fill=RED, font=Font(color='B3261E', bold=True)))
    wb.save(os.path.join(OUT, 'SEO-Retainer-Scope-and-Price-Sheet.xlsx'))

# =====================================================================
# B04  Ads Fee Model Compare Calculator
# =====================================================================
def fee_compare():
    wb = Workbook()
    start_here(wb, 'Ads Fee Model Compare Calculator', 'Put flat, percent-of-spend and hybrid fee offers side by side at different ad budgets.',
      ['1. Inputs: your monthly hours by activity, your target hourly rate and how much extra work each 1,000 of spend adds.',
       '2. Models: set the flat fee, the percent with floor and cap, and the hybrid (base plus percent).',
       '3. Scenarios: six monthly ad budgets (editable). Results shows, for each budget and model, your fee, your effective hourly income, the management rate (fee / spend) and the client\'s total cost.',
       '4. The best model at each budget is the one that pays you the most per hour while staying under the highest management rate your client will accept (editable).',
       '5. Breakpoints shows the spend where the percent model overtakes the flat fee. Proposal text builds a sentence you can paste into a quote.'],
      ['Public guides often quote 10% to 25% of spend or $500 to $1,500 flat: the Benchmarks columns are EXAMPLES to compare with, not targets. All numbers shown are examples.',
       'Works in Excel, Google Sheets and LibreOffice. No macros. Not financial advice.'])
    wi = wb.create_sheet('Inputs'); banner(wi, 'Inputs', 'Yellow cells are yours (example values).')
    wi.column_dimensions['B'].width = 54; wi.column_dimensions['C'].width = 16; wi.column_dimensions['D'].width = 40
    items = [('Optimisation and management hours per month', 6, NUM), ('Creative support hours per month', 3, NUM), ('Reporting hours per month', 2, NUM), ('Client calls hours per month', 2, NUM),
             ('Account setup hours (one time)', 10, NUM), ('Months to spread setup over', 6, '0'), ('Extra hours per 1,000 of monthly spend', 0.3, NUM2), ('Target hourly income', 60, USD),
             ('Highest management rate the client will accept', 0.30, PCT)]
    for i, (l, v, fmt) in enumerate(items):
        r = 6 + i; lab(wi, 'B%d' % r, l); put(wi, 'C%d' % r, v, fmt, inp=True)
    note(wi, 'D11', 'Setup hours / months = extra monthly hours'); wi['D14'].value = None
    lab(wi, 'B16', 'Fixed monthly hours', True); put(wi, 'C16', '=C6+C7+C8+C9+C10/MAX(C11,1)', NUM, bold=True)
    dv(wi, 'decimal', 'C6:C13', operator='greaterThanOrEqual', formula1='0', error='Enter 0 or more'); dv(wi, 'decimal', 'C14', operator='between', formula1='0.01', formula2='1', error='1% to 100%')
    wm = wb.create_sheet('Models'); banner(wm, 'Models', 'Your fee offers. Yellow cells are yours (example values).')
    wm.column_dimensions['B'].width = 40; wm.column_dimensions['C'].width = 16; wm.column_dimensions['D'].width = 40
    ml = [('Flat fee per month', 900, USD0, ''), ('Percent of spend: percent', 0.15, PCT, 'Benchmark examples: 10-20% agency, 15-25% freelancer'), ('Percent of spend: minimum fee (floor)', 500, USD0, ''),
          ('Percent of spend: maximum fee (cap, 0 = none)', 3000, USD0, ''), ('Hybrid: base fee per month', 400, USD0, ''), ('Hybrid: percent of spend', 0.07, PCT, '')]
    for i, (l, v, fmt, n) in enumerate(ml):
        r = 6 + i; lab(wm, 'B%d' % r, l); put(wm, 'C%d' % r, v, fmt, inp=True); note(wm, 'D%d' % r, n)
    dv(wm, 'decimal', 'C6:C11', operator='greaterThanOrEqual', formula1='0', error='Enter 0 or more')
    ws = wb.create_sheet('Results'); banner(ws, 'Results', 'Six budgets. Yellow budgets are editable. Fee, hourly income, management rate and client cost for each model.')
    ws.column_dimensions['B'].width = 38
    for col in 'CDEFGH': ws.column_dimensions[col].width = 14
    head(ws, 5, ['Monthly ad spend', 'Scenario 1', 'Scenario 2', 'Scenario 3', 'Scenario 4', 'Scenario 5', 'Scenario 6'])
    lab(ws, 'B6', 'Ad spend per month', True)
    for col, sp in zip('CDEFGH', (500, 1000, 2500, 5000, 10000, 25000)): put(ws, '%s6' % col, sp, USD0, inp=True)
    lab(ws, 'B7', 'Your hours per month');
    for col in 'CDEFGH': put(ws, '%s7' % col, '=Inputs!$C$16+Inputs!$C$12*%s6/1000' % col, NUM)
    rows = [('FLAT FEE', None), ('Fee', '=Models!$C$6'), ('Effective hourly income', '=IF({c}7=0,0,{c}9/{c}7)'), ('Management rate (fee / spend)', '=IF({c}6=0,0,{c}9/{c}6)'), ('Client total cost (spend + fee)', '={c}6+{c}9'),
            ('PERCENT OF SPEND', None), ('Fee', '=MAX(Models!$C$8,Models!$C$7*{c}6)'), ('Effective hourly income', '=IF({c}7=0,0,{c}14/{c}7)'), ('Management rate (fee / spend)', '=IF({c}6=0,0,{c}14/{c}6)'), ('Client total cost (spend + fee)', '={c}6+{c}14'),
            ('HYBRID', None), ('Fee', '=Models!$C$10+Models!$C$11*{c}6'), ('Effective hourly income', '=IF({c}7=0,0,{c}19/{c}7)'), ('Management rate (fee / spend)', '=IF({c}6=0,0,{c}19/{c}6)'), ('Client total cost (spend + fee)', '={c}6+{c}19')]
    for i, (l, f) in enumerate(rows):
        r = 8 + i
        if f is None:
            lab(ws, 'B%d' % r, l, True); ws['B%d' % r].font = Font(bold=True, color=ACC); continue
        lab(ws, 'B%d' % r, l)
        kind = i % 5
        fmt = {1: USD0, 2: USD, 3: PCT, 4: USD0}[kind]
        for col in 'CDEFGH':
            ff = f.replace('{c}', col)
            if i == 6: ff = '=IF(Models!$C$9>0,MIN(Models!$C$9,MAX(Models!$C$8,Models!$C$7*%s6)),MAX(Models!$C$8,Models!$C$7*%s6))' % (col, col)
            put(ws, '%s%d' % (col, r), ff, fmt)
    lab(ws, 'B24', 'BEST MODEL FOR YOU', True)
    for col in 'CDEFGH':
        # choose highest hourly among models whose management rate is within the client's limit
        okf = '%s11<=Inputs!$C$14' % col; okp = '%s16<=Inputs!$C$14' % col; okh = '%s21<=Inputs!$C$14' % col
        f = ('=IF(AND(NOT(%s),NOT(%s),NOT(%s)),"None fits: raise minimum spend",' % (okf, okp, okh) +
             'IF(AND(%s,OR(NOT(%s),%s10>=%s15),OR(NOT(%s),%s10>=%s20)),"Flat fee",' % (okf, okp, col, col, okh, col, col) +
             'IF(AND(%s,OR(NOT(%s),%s15>=%s20)),"Percent of spend","Hybrid")))' % (okp, okh, col, col))
        put(ws, '%s24' % col, f, wrap=True)
    ws.row_dimensions[24].height = 32
    ws.conditional_formatting.add('C10:H10', FormulaRule(formula=['C10<Inputs!$C$13'], fill=RED)); ws.conditional_formatting.add('C15:H15', FormulaRule(formula=['C15<Inputs!$C$13'], fill=RED)); ws.conditional_formatting.add('C20:H20', FormulaRule(formula=['C20<Inputs!$C$13'], fill=RED))
    wb_ = wb.create_sheet('Breakpoints'); banner(wb_, 'Breakpoints', 'Spend levels where one model overtakes another (before floor and cap).')
    wb_.column_dimensions['B'].width = 60; wb_.column_dimensions['C'].width = 18
    lab(wb_, 'B5', 'Percent of spend overtakes the flat fee at a monthly spend of'); put(wb_, 'C5', '=IF(Models!C7=0,"n/a",Models!C6/Models!C7)', USD0)
    lab(wb_, 'B6', 'Hybrid overtakes the flat fee at a monthly spend of'); put(wb_, 'C6', '=IF(Models!C11=0,"n/a",MAX(0,(Models!C6-Models!C10)/Models!C11))', USD0)
    lab(wb_, 'B7', 'Percent of spend overtakes the hybrid at a monthly spend of'); put(wb_, 'C7', '=IF(Models!C7<=Models!C11,"never",Models!C10/(Models!C7-Models!C11))', USD0)
    lab(wb_, 'B8', 'Minimum spend where the percent fee reaches your target hourly income'); put(wb_, 'C8', '=IF(Models!C7-Inputs!C13*Inputs!C12/1000<=0,"never",(Inputs!C13*Inputs!C16)/(Models!C7-Inputs!C13*Inputs!C12/1000))', USD0)
    note(wb_, 'B10', 'Formulas: flat = F; percent = p x S; hybrid = B + h x S. Overtake points are where the two fee lines cross: S = F / p, S = (F - B) / h, S = B / (p - h). Floors and caps move these points.')
    wpr = wb.create_sheet('Proposal text'); banner(wpr, 'Proposal text', 'Pick a scenario column (1 to 6) and a model. Copy the sentence into your quote.')
    wpr.column_dimensions['B'].width = 24; wpr.column_dimensions['C'].width = 110
    lab(wpr, 'B5', 'Scenario number (1-6)'); put(wpr, 'C5', 3, '0', inp=True); wpr['C5'].alignment = Alignment(horizontal='left')
    lab(wpr, 'B6', 'Model (1 flat, 2 percent, 3 hybrid)'); put(wpr, 'C6', 2, '0', inp=True); wpr['C6'].alignment = Alignment(horizontal='left')
    dv(wpr, 'whole', 'C5', operator='between', formula1='1', formula2='6', error='1 to 6'); dv(wpr, 'whole', 'C6', operator='between', formula1='1', formula2='3', error='1 to 3')
    lab(wpr, 'B7', 'Spend'); put(wpr, 'C7', '=INDEX(Results!C6:H6,C5)', USD0); wpr['C7'].alignment = Alignment(horizontal='left')
    lab(wpr, 'B8', 'Fee'); put(wpr, 'C8', '=INDEX(CHOOSE(C6,Results!C9:H9,Results!C14:H14,Results!C19:H19),C5)', USD0); wpr['C8'].alignment = Alignment(horizontal='left')
    lab(wpr, 'B9', 'Proposal sentence', True)
    put(wpr, 'C9', '="Management fee: "&TEXT(C8,"$#,##0")&" per month ("&TEXT(C8/C7,"0.0%")&" of a "&TEXT(C7,"$#,##0")&" monthly ad budget), covering setup, campaign management, creative support, weekly optimisation and a monthly report and call. Ad spend is paid directly by you to the ad platform."', wrap=True)
    wpr.row_dimensions[9].height = 60
    wbk = wb.create_sheet('Benchmarks'); banner(wbk, 'Benchmarks', 'EXAMPLE public ranges to compare with. Editable. Not targets.')
    wbk.column_dimensions['B'].width = 46
    for col in 'CD': wbk.column_dimensions[col].width = 14
    head(wbk, 5, ['Reference (EXAMPLE)', 'Low', 'High'])
    for i, (l, a, b, f) in enumerate((('Agency percent of spend', 0.10, 0.20, PCT), ('Freelancer percent of spend (single source)', 0.15, 0.25, PCT), ('Flat monthly fee', 500, 1500, USD0))):
        r = 6 + i; lab(wbk, 'B%d' % r, l); put(wbk, 'C%d' % r, a, f, inp=True); put(wbk, 'D%d' % r, b, f, inp=True)
    wb.save(os.path.join(OUT, 'Ads-Fee-Model-Compare-Calculator.xlsx'))

# =====================================================================
# B05  Care Plan Pricer and Recurring Revenue Forecaster
# =====================================================================
def care_plan():
    wb = Workbook()
    start_here(wb, 'Care Plan Pricer and Recurring Revenue Forecaster', 'Price website care plans from your real costs and time, then forecast monthly recurring revenue.',
      ['1. Costs: hosting per site, tool costs shared across clients, plugin licences and your hourly rate. Yellow cells are yours.',
       '2. Tiers: set 3 plans with included hours, response time and tasks.',
       '3. Pricing: cost per client, price at your target margin, and a check against the market anchor row.',
       '4. Bundle compare: what a client pays buying hosting, CDN, backups and maintenance separately vs your bundled plan.',
       '5. MRR forecast: starting clients, new clients each month, churn and tier mix give 12 months of recurring revenue and hours load vs your capacity. Terms text gives wording for your agreement.'],
      ['The market anchor row ($49 to $199 per month) is an EXAMPLE: check what your local competitors charge. All numbers are examples.',
       'Works in Excel, Google Sheets and LibreOffice. No macros. Not accounting or legal advice.'])
    wc = wb.create_sheet('Costs'); banner(wc, 'Costs', 'Your real costs. Yellow = yours (example values).')
    wc.column_dimensions['B'].width = 54; wc.column_dimensions['C'].width = 16; wc.column_dimensions['D'].width = 44
    cl = [('Hosting cost per site per month', 12, USD), ('Backup and monitoring tools, total per month', 60, USD), ('Clients sharing those tools', 15, '0'), ('Plugin and licence cost per site per month', 8, USD), ('Your hourly rate', 55, USD)]
    for i, (l, v, f) in enumerate(cl): lab(wc, 'B%d' % (6 + i), l); put(wc, 'C%d' % (6 + i), v, f, inp=True)
    lab(wc, 'B11', 'Tool cost per client per month', True); put(wc, 'C11', '=C7/MAX(C8,1)', USD, bold=True)
    lab(wc, 'B12', 'Fixed cost per client per month (hosting + tools + licences)', True); put(wc, 'C12', '=C6+C11+C9', USD, bold=True)
    dv(wc, 'decimal', 'C6:C10', operator='greaterThanOrEqual', formula1='0', error='Enter 0 or more'); dv(wc, 'whole', 'C8', operator='greaterThanOrEqual', formula1='1', error='At least 1')
    wt = wb.create_sheet('Tiers'); banner(wt, 'Tiers', 'Three plans. Yellow = yours.')
    wt.column_dimensions['B'].width = 30
    for col in 'CDE': wt.column_dimensions[col].width = 36
    head(wt, 5, ['', 'Basic', 'Standard', 'Premium'])
    lab(wt, 'B6', 'Included hours per month')
    for col, h in zip('CDE', (0.25, 0.75, 1.5)): put(wt, '%s6' % col, h, NUM, inp=True)
    lab(wt, 'B7', 'Response time')
    for col, h in zip('CDE', ('2 working days', '1 working day', '4 working hours')): put(wt, '%s7' % col, h, inp=True)
    lab(wt, 'B8', 'Tasks included')
    for col, h in zip('CDE', ('Core, theme and plugin updates, weekly backup, uptime monitoring', 'Basic plus security scan, small content edits, monthly report', 'Standard plus speed checks, priority fixes, quarterly review call')): put(wt, '%s8' % col, h, inp=True, wrap=True)
    wt.row_dimensions[8].height = 60
    lab(wt, 'B9', 'Tier mix of new clients')
    for col, h in zip('CDE', (0.5, 0.35, 0.15)): put(wt, '%s9' % col, h, PCT, inp=True)
    lab(wt, 'B10', 'Mix check (should be 100%)'); put(wt, 'C10', '=SUM(C9:E9)', PCT); put(wt, 'D10', '=IF(ABS(C10-1)<0.0001,"OK","Mix must total 100%")')
    dv(wt, 'decimal', 'C6:E6', operator='greaterThanOrEqual', formula1='0', error='Enter 0 or more'); dv(wt, 'decimal', 'C9:E9', operator='between', formula1='0', formula2='1', error='0% to 100%')
    wp = wb.create_sheet('Pricing'); banner(wp, 'Pricing', 'Cost per client and price at your target margin, per tier.')
    wp.column_dimensions['B'].width = 46
    for col in 'CDE': wp.column_dimensions[col].width = 16
    lab(wp, 'B5', 'Target margin'); put(wp, 'C5', 0.5, PCT, inp=True); lab(wp, 'B6', 'Round the price up to the nearest'); put(wp, 'C6', 5, USD0, inp=True)
    dv(wp, 'decimal', 'C5', operator='between', formula1='0', formula2='0.95', error='0% to 95%'); dv(wp, 'decimal', 'C6', operator='greaterThan', formula1='0', error='Above 0')
    head(wp, 8, ['Per client per month', 'Basic', 'Standard', 'Premium'])
    for r, (l, f, fmt) in enumerate((('Fixed costs (hosting, tools, licences)', '=Costs!$C$12', USD), ('Included hours', '=Tiers!{c}6', NUM), ('Labour cost (hours x your rate)', '={c}10*Costs!$C$10', USD), ('Total cost per client', '={c}9+{c}11', USD), ('PRICE AT TARGET MARGIN', '=CEILING({c}12/(1-$C$5),$C$6)', USD0)), start=9):
        lab(wp, 'B%d' % r, l, bold=(r == 13))
        for col in 'CDE': put(wp, '%s%d' % (col, r), f.replace('{c}', col), fmt, bold=(r == 13))
    lab(wp, 'B14', 'Price you charge (type it)', True)
    for col, v in zip('CDE', (89, 139, 199)): put(wp, '%s14' % col, v, USD0, inp=True)
    lab(wp, 'B15', 'Margin at that price'); lab(wp, 'B16', 'Profit per client per month'); lab(wp, 'B17', 'Status')
    for col in 'CDE':
        put(wp, '%s15' % col, '=IF(%s14=0,0,(%s14-%s12)/%s14)' % (col, col, col, col), PCT); put(wp, '%s16' % col, '=%s14-%s12' % (col, col), USD)
        put(wp, '%s17' % col, '=IF(%s14<%s12,"LOSS",IF(%s15<$C$5,"Below target margin","OK"))' % (col, col, col))
    wp.conditional_formatting.add('C17:E17', FormulaRule(formula=['OR(C17="LOSS",C17="Below target margin")'], fill=RED, font=Font(color='B3261E', bold=True)))
    lab(wp, 'B19', 'Market anchor, low (EXAMPLE)'); put(wp, 'C19', 49, USD0, inp=True); lab(wp, 'B20', 'Market anchor, high (EXAMPLE)'); put(wp, 'C20', 199, USD0, inp=True)
    lab(wp, 'B21', 'Where your prices sit')
    for col in 'CDE': put(wp, '%s21' % col, '=IF(%s14<$C$19,"Below market range",IF(%s14>$C$20,"Above market range","Inside market range"))' % (col, col))
    note(wp, 'B22', 'The $49 to $199 anchor is an example of public care plan pricing: check your own market.')
    wbd = wb.create_sheet('Bundle compare'); banner(wbd, 'Bundle compare', 'What the client pays buying separately vs your bundle (monthly). Yellow = yours (EXAMPLE).')
    wbd.column_dimensions['B'].width = 46
    for col in 'CDE': wbd.column_dimensions[col].width = 16
    head(wbd, 5, ['Client buys separately', 'Basic', 'Standard', 'Premium'])
    sep = [('Hosting', (40, 50, 80)), ('CDN and security', (15, 25, 40)), ('Backups and monitoring', (15, 25, 40)), ('Freelancer maintenance time (hours x a-la-carte rate)', None)]
    for i, (l, v) in enumerate(sep):
        r = 6 + i; lab(wbd, 'B%d' % r, l)
        for k, col in enumerate('CDE'):
            if v: put(wbd, '%s%d' % (col, r), v[k], USD0, inp=True)
            else: put(wbd, '%s%d' % (col, r), '=Tiers!%s6*$C$15' % col, USD0)
    lab(wbd, 'B10', 'Total bought separately', True); lab(wbd, 'B11', 'Your bundled plan price'); lab(wbd, 'B12', 'Client saves per month', True); lab(wbd, 'B13', 'Client saves per year')
    for col in 'CDE':
        put(wbd, '%s10' % col, '=SUM(%s6:%s9)' % (col, col), USD0, bold=True); put(wbd, '%s11' % col, '=Pricing!%s14' % col, USD0)
        put(wbd, '%s12' % col, '=%s10-%s11' % (col, col), USD0, bold=True); put(wbd, '%s13' % col, '=%s12*12' % col, USD0)
    lab(wbd, 'B15', 'A-la-carte maintenance rate per hour (EXAMPLE)'); put(wbd, 'C15', 90, USD, inp=True)
    wm = wb.create_sheet('MRR forecast'); banner(wm, 'MRR forecast', '12 months of recurring revenue. Yellow = yours (EXAMPLE).')
    wm.column_dimensions['B'].width = 40
    for col in 'CDEFGHIJ': wm.column_dimensions[col].width = 14
    lab(wm, 'B5', 'Clients at the start'); put(wm, 'C5', 4, '0', inp=True)
    lab(wm, 'B6', 'Monthly churn (clients lost)'); put(wm, 'C6', 0.03, PCT, inp=True)
    lab(wm, 'B7', 'Hours per month you can give to care plans'); put(wm, 'C7', 20, NUM, inp=True)
    lab(wm, 'B8', 'Average price per client (from tier mix)', True); put(wm, 'C8', '=SUMPRODUCT(Tiers!C9:E9,Pricing!C14:E14)', USD, bold=True)
    lab(wm, 'B9', 'Average included hours per client'); put(wm, 'C9', '=SUMPRODUCT(Tiers!C9:E9,Tiers!C6:E6)', NUM2)
    lab(wm, 'B10', 'Average cost per client'); put(wm, 'C10', '=SUMPRODUCT(Tiers!C9:E9,Pricing!C12:E12)', USD)
    dv(wm, 'decimal', 'C6', operator='between', formula1='0', formula2='0.5', error='0% to 50%'); dv(wm, 'whole', 'C5', operator='greaterThanOrEqual', formula1='0', error='0 or more')
    head(wm, 12, ['Month', 'New clients', 'Clients lost', 'Clients at end', 'MRR', 'Cumulative revenue', 'Hours load', 'Capacity left', 'Profit this month', 'Over capacity (month no.)'])
    new = [2, 2, 3, 2, 2, 3, 2, 3, 2, 3, 2, 3]
    for i in range(12):
        r = 13 + i
        put(wm, 'B%d' % r, i + 1, '0'); put(wm, 'C%d' % r, new[i], '0', inp=True)
        prev = '$C$5' if i == 0 else 'E%d' % (r - 1)
        put(wm, 'D%d' % r, '=%s*$C$6' % prev, NUM2); put(wm, 'E%d' % r, '=%s-D%d+C%d' % (prev, r, r), NUM2)
        put(wm, 'F%d' % r, '=E%d*$C$8' % r, USD0); put(wm, 'G%d' % r, ('=F%d' % r) if i == 0 else '=G%d+F%d' % (r - 1, r), USD0)
        put(wm, 'H%d' % r, '=E%d*$C$9' % r, NUM); put(wm, 'I%d' % r, '=$C$7-H%d' % r, NUM); put(wm, 'K%d' % r, '=IF(I%d<0,B%d,"")' % (r, r), '0'); put(wm, 'J%d' % r, '=E%d*($C$8-$C$10)' % r, USD0)
    lab(wm, 'B26', 'Year total', True); put(wm, 'F26', '=SUM(F13:F24)', USD0, bold=True); put(wm, 'J26', '=SUM(J13:J24)', USD0, bold=True)
    lab(wm, 'B27', 'MRR in month 12', True); put(wm, 'F27', '=F24', USD0, bold=True)
    lab(wm, 'B28', 'First month over capacity (blank = never)'); put(wm, 'F28', '=IF(COUNT(K13:K24)=0,"never",MIN(K13:K24))')
    wm.conditional_formatting.add('I13:I24', CellIsRule(operator='lessThan', formula=['0'], fill=RED, font=Font(color='B3261E', bold=True)))
    wtx = wb.create_sheet('Terms text'); banner(wtx, 'Terms text', 'Wording for your care plan page or agreement. Updates from the Tiers and Pricing sheets. Have your own terms reviewed.')
    wtx.column_dimensions['B'].width = 14; wtx.column_dimensions['C'].width = 120
    for k, (nm, col) in enumerate((('Basic', 'C'), ('Standard', 'D'), ('Premium', 'E'))):
        r = 6 + k * 2; lab(wtx, 'B%d' % r, nm, True)
        put(wtx, 'C%d' % r, '="%s care plan, "&TEXT(Pricing!%s14,"$#,##0")&" per month: includes "&TEXT(Tiers!%s6,"0.0#")&" hours of support each month, response within "&Tiers!%s7&". Covers: "&Tiers!%s8&". Unused hours do not roll over. Extra work is quoted before it starts."' % (nm, col, col, col, col), wrap=True)
        wtx.row_dimensions[r].height = 60
    wb.save(os.path.join(OUT, 'Care-Plan-Pricer-and-MRR-Forecaster.xlsx'))

seo_retainer(); fee_compare(); care_plan(); print('built', OUT)
