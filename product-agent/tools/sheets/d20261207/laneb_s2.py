# Lane B 2026-12-07 S2: two formula workbooks (openpyxl, real formulas). usage: python3 laneb_s2.py <outdir>
import sys, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
ACC = '1F6F5C'
HF = Font(bold=True, color='FFFFFF'); HFILL = PatternFill('solid', fgColor=ACC)
INP = PatternFill('solid', fgColor='FFF4C2'); CALC = PatternFill('solid', fgColor='E8F3EF')
thin = Side(style='thin', color='C9D3CF'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
RED = PatternFill('solid', bgColor='F8D0CC', fgColor='F8D0CC'); AMB = PatternFill('solid', bgColor='FFF1CC', fgColor='FFF1CC'); GRN = PatternFill('solid', bgColor='DFF3E5', fgColor='DFF3E5')
RS = '#,##0'; RS2 = '#,##0.00'; PCT = '0.0%'; NUM = '0.0'; DATE = 'yyyy-mm-dd'

def banner(ws, title, sub):
    ws.sheet_view.showGridLines = False
    ws['B2'] = title; ws['B2'].font = Font(bold=True, size=18, color=ACC)
    ws['B3'] = sub; ws['B3'].font = Font(italic=True, color='5D6B67'); ws.column_dimensions['A'].width = 3

def head(ws, row, labels, col=2):
    for i, l in enumerate(labels):
        c = ws.cell(row=row, column=col + i, value=l); c.font = HF; c.fill = HFILL
        c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True); c.border = BOX
    ws.row_dimensions[row].height = 40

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
# B02  GuardRate
# =====================================================================
def guardrate():
    wb = Workbook()
    start_here(wb, 'GuardRate: Margin-Correct Guard Contract Pricing Sheet', 'Turn post costs into a bill rate for the margin you actually need, and see what overtime and call-outs do to it.',
      ['1. Inputs: guard pay, employer contributions, insurance, leave, relief allowance, uniform and training, supervision, company overhead and your TARGET MARGIN. Yellow cells are yours; all numbers are EXAMPLES in Rs.',
       '2. Post cost: list each post (hours per week, guards on duty). You get the loaded cost per guard-hour, the bill rate and the monthly price.',
       '3. Bill rate: shows the markup-versus-margin mistake with a worked example (cost 29, 15% markup gives about 13% margin; 15% margin needs a price of about 34.12).',
       '4. Overtime: non-billable overtime and call-outs reduce your margin: enter the hours and see the effect.',
       '5. Contract P&L: monthly revenue, cost, profit and margin per post and in total.'],
      ['Margin = (price - cost) / price. Markup = (price - cost) / cost. A 15% markup is NOT a 15% margin. This sheet prices from the margin you need.',
       'Reference wages on the Reference sheet (Punjab Rs 40,000 and Sindh Rs 43,000 per month) are UNVERIFIED: confirm the current legal minimum wage in the official gazette. US bill rates of $25 to $35 are context only. This is not legal advice.',
       'Works in Excel, Google Sheets and LibreOffice. No macros.'])
    wi = wb.create_sheet('Inputs'); banner(wi, 'Inputs', 'Yellow cells are yours (EXAMPLE values in Rs).')
    wi.column_dimensions['B'].width = 58; wi.column_dimensions['C'].width = 16; wi.column_dimensions['D'].width = 56
    rows = [('Guard monthly salary', 40000, RS, 'Or leave blank and use the hourly wage below'), ('Paid hours per month for that salary', 208, '0', 'EXAMPLE: 8 hours x 26 days'), ('Hourly wage override (blank = salary / hours)', None, RS2, ''),
            ('Employer taxes and contributions (% of wage)', 0.08, PCT, 'EXAMPLE: confirm local rules'), ('Insurance and compensation (% of wage)', 0.02, PCT, ''), ('Paid leave and public holidays (% of wage)', 0.08, PCT, ''),
            ('Uniform and equipment per guard per month', 1500, RS, ''), ('Training and licence per guard per year', 12000, RS, ''), ('Relief and absence allowance (% on guard cost)', 0.10, PCT, 'Cover for sickness, call-outs and breaks'),
            ('Supervisor monthly cost', 60000, RS, ''), ('Posts per supervisor', 10, '0', ''), ('Company overhead per month', 150000, RS, 'Office, vehicles, admin, licences'),
            ('TARGET MARGIN', 0.20, PCT, 'Margin on the bill rate, not markup'), ('Overtime pay multiplier', 1.5, '0.00', 'Overtime pay = wage x this')]
    for i, (l, v, f, n) in enumerate(rows):
        r = 6 + i; lab(wi, 'B%d' % r, l, bold=(i == 12)); put(wi, 'C%d' % r, v, f, inp=True); note(wi, 'D%d' % r, n)
    lab(wi, 'B21', 'Hourly wage used', True); put(wi, 'C21', '=IF(C8<>"",C8,C6/C7)', RS2, bold=True)
    dv(wi, 'decimal', 'C6:C8', operator='greaterThanOrEqual', formula1='0', error='0 or more'); dv(wi, 'decimal', 'C9:C11', operator='between', formula1='0', formula2='1', error='0% to 100%')
    dv(wi, 'decimal', 'C12:C13', operator='greaterThanOrEqual', formula1='0', error='0 or more'); dv(wi, 'decimal', 'C14', operator='between', formula1='0', formula2='1', error='0% to 100%')
    dv(wi, 'decimal', 'C15:C17', operator='greaterThanOrEqual', formula1='0', error='0 or more'); dv(wi, 'decimal', 'C18', operator='between', formula1='0', formula2='0.9', error='0% to 90%'); dv(wi, 'decimal', 'C19', operator='between', formula1='1', formula2='4', error='1 to 4')
    # NOTE: rows list index -> sheet row: 6 salary,7 hours,8 override,9 contrib,10 insur,11 leave,12 uniform,13 training,14 relief,15 supervisor,16 posts per sup,17 overhead,18 margin,19 OT mult
    wc = wb.create_sheet('Post cost'); banner(wc, 'Post cost', 'One row per post. Guard-hours = hours per week x 52/12 x guards on duty. Yellow = yours (EXAMPLE).')
    for col, w in zip('BCDEFGHIJKLM', (26, 12, 10, 12, 14, 14, 14, 14, 14, 14, 14, 14)): wc.column_dimensions[col].width = w
    head(wc, 5, ['Post', 'Hours per week', 'Guards on duty', 'Guard-hours per month', 'Guard cost (loaded)', 'Supervision share', 'Overhead share', 'Total cost per month', 'Cost per guard-hour', 'Bill rate per guard-hour', 'Monthly price', 'Markup % at that price'])
    posts = [('Main gate 24/7', 168, 1), ('Night watch', 84, 1), ('Office reception', 40, 1)]
    N = 'COUNTIF($C$6:$C$15,">0")'
    for i in range(10):
        r = 6 + i; p = posts[i] if i < len(posts) else (None, None, None)
        put(wc, 'B%d' % r, p[0], inp=True); put(wc, 'C%d' % r, p[1], '0', inp=True); put(wc, 'D%d' % r, p[2], '0', inp=True)
        put(wc, 'E%d' % r, '=IF(OR(B%d="",C%d=0),0,C%d*52/12*D%d)' % (r, r, r, r), RS2)
        put(wc, 'F%d' % r, '=E%d*(Inputs!$C$21*(1+Inputs!$C$9+Inputs!$C$10+Inputs!$C$11)+(Inputs!$C$12+Inputs!$C$13/12)/Inputs!$C$7)*(1+Inputs!$C$14)' % r, RS)
        put(wc, 'G%d' % r, '=IF(E%d=0,0,Inputs!$C$15/Inputs!$C$16)' % r, RS); put(wc, 'H%d' % r, '=IF(E%d=0,0,Inputs!$C$17/%s)' % (r, N), RS)
        put(wc, 'I%d' % r, '=F%d+G%d+H%d' % (r, r, r), RS); put(wc, 'J%d' % r, '=IF(E%d=0,0,I%d/E%d)' % (r, r, r), RS2)
        put(wc, 'K%d' % r, '=IF(E%d=0,0,J%d/(1-Inputs!$C$18))' % (r, r), RS2); put(wc, 'L%d' % r, '=K%d*E%d' % (r, r), RS)
        put(wc, 'M%d' % r, '=IF(J%d=0,0,K%d/J%d-1)' % (r, r, r), PCT)
    lab(wc, 'B16', 'Totals', True)
    for col in 'EFGHIL': put(wc, '%s16' % col, '=SUM(%s6:%s15)' % (col, col), RS, bold=True)
    dv(wc, 'decimal', 'C6:D15', operator='greaterThanOrEqual', formula1='0', error='0 or more')
    wr = wb.create_sheet('Bill rate'); banner(wr, 'Bill rate', 'Margin vs markup. A markup is not a margin.')
    wr.column_dimensions['B'].width = 60; wr.column_dimensions['C'].width = 18; wr.column_dimensions['D'].width = 18
    lab(wr, 'B5', 'Worked example: cost per hour'); put(wr, 'C5', 29, RS2, inp=True); lab(wr, 'B6', 'Markup applied (%)'); put(wr, 'C6', 0.15, PCT, inp=True)
    lab(wr, 'B7', 'Price with that MARKUP (cost x (1 + markup))'); put(wr, 'C7', '=C5*(1+C6)', RS2); lab(wr, 'B8', 'Margin you actually earn at that price', True); put(wr, 'C8', '=1-C5/C7', PCT, bold=True)
    lab(wr, 'B9', 'Price you need for the SAME % as a MARGIN (cost / (1 - margin))'); put(wr, 'C9', '=C5/(1-C6)', RS2); lab(wr, 'B10', 'Price difference per hour'); put(wr, 'C10', '=C9-C7', RS2)
    lab(wr, 'B11', 'Markup you need to earn that margin'); put(wr, 'C11', '=C6/(1-C6)', PCT)
    head(wr, 13, ['Your posts', 'Cost per guard-hour', 'Price at your target margin', 'If you used the same % as markup', 'Margin you would really earn'])
    wr.column_dimensions['E'].width = 20; wr.column_dimensions['F'].width = 20
    for i in range(10):
        r = 14 + i; s = 6 + i
        put(wr, 'B%d' % r, '=IF(\'Post cost\'!E%d=0,"",\'Post cost\'!B%d)' % (s, s)); put(wr, 'C%d' % r, '=IF(\'Post cost\'!E%d=0,"",\'Post cost\'!J%d)' % (s, s), RS2)
        put(wr, 'D%d' % r, '=IF(\'Post cost\'!E%d=0,"",\'Post cost\'!K%d)' % (s, s), RS2); put(wr, 'E%d' % r, '=IF(\'Post cost\'!E%d=0,"",C%d*(1+Inputs!$C$18))' % (s, r), RS2)
        put(wr, 'F%d' % r, '=IF(\'Post cost\'!E%d=0,"",1-C%d/E%d)' % (s, r, r), PCT)
    wo = wb.create_sheet('Overtime'); banner(wo, 'Overtime', 'Non-billable overtime and call-outs reduce margin. Yellow = yours (EXAMPLE).')
    wo.column_dimensions['B'].width = 60; wo.column_dimensions['C'].width = 18
    lab(wo, 'B5', 'Non-billable overtime and call-out hours per month'); put(wo, 'C5', 120, '0', inp=True)
    lab(wo, 'B6', 'Cost per overtime hour (wage x multiplier x (1 + contributions + insurance))'); put(wo, 'C6', '=Inputs!C21*Inputs!C19*(1+Inputs!C9+Inputs!C10)', RS2)
    lab(wo, 'B7', 'Overtime cost per month'); put(wo, 'C7', '=C5*C6', RS)
    lab(wo, 'B9', 'Monthly revenue (all posts)'); put(wo, 'C9', "='Post cost'!L16", RS); lab(wo, 'B10', 'Monthly cost before overtime'); put(wo, 'C10', "='Post cost'!I16", RS)
    lab(wo, 'B11', 'Margin before overtime', True); put(wo, 'C11', '=IF(C9=0,0,(C9-C10)/C9)', PCT, bold=True)
    lab(wo, 'B12', 'Margin after overtime', True); put(wo, 'C12', '=IF(C9=0,0,(C9-C10-C7)/C9)', PCT, bold=True)
    lab(wo, 'B13', 'Margin points lost'); put(wo, 'C13', '=C11-C12', PCT)
    lab(wo, 'B14', 'Overtime hours per month that would use up the whole profit'); put(wo, 'C14', '=IF(C6=0,0,(C9-C10)/C6)', '#,##0')
    lab(wo, 'B15', 'Status'); put(wo, 'C15', '=IF(C12<Inputs!C18-0.05,"Margin more than 5 points under target",IF(C12<Inputs!C18,"Slightly under target","On target"))')
    wo.conditional_formatting.add('C15', FormulaRule(formula=['C15<>"On target"'], fill=RED, font=Font(color='B3261E', bold=True)))
    wp = wb.create_sheet('Contract P&L'); banner(wp, 'Contract P&L', 'Monthly revenue, cost, profit and margin per post (before overtime).')
    for col, w in zip('BCDEFG', (26, 16, 16, 16, 12, 18)): wp.column_dimensions[col].width = w
    head(wp, 5, ['Post', 'Monthly revenue', 'Monthly cost', 'Profit', 'Margin', 'Status'])
    for i in range(10):
        r = 6 + i; s = 6 + i
        put(wp, 'B%d' % r, '=IF(\'Post cost\'!E%d=0,"",\'Post cost\'!B%d)' % (s, s)); put(wp, 'C%d' % r, '=IF(\'Post cost\'!E%d=0,"",\'Post cost\'!L%d)' % (s, s), RS)
        put(wp, 'D%d' % r, '=IF(\'Post cost\'!E%d=0,"",\'Post cost\'!I%d)' % (s, s), RS); put(wp, 'E%d' % r, '=IF(C%d="","",C%d-D%d)' % (r, r, r), RS)
        put(wp, 'F%d' % r, '=IF(C%d="","",IF(C%d=0,0,E%d/C%d))' % (r, r, r, r), PCT); put(wp, 'G%d' % r, '=IF(C%d="","",IF(F%d<Inputs!$C$18-0.0001,"Below target","OK"))' % (r, r))
    lab(wp, 'B16', 'Total', True)
    for col in 'CDE': put(wp, '%s16' % col, '=SUM(%s6:%s15)' % (col, col), RS, bold=True)
    put(wp, 'F16', '=IF(C16=0,0,E16/C16)', PCT, bold=True)
    wref = wb.create_sheet('Reference'); banner(wref, 'Reference', 'UNVERIFIED reference cells. Confirm against official sources. Not legal advice.')
    wref.column_dimensions['B'].width = 58; wref.column_dimensions['C'].width = 16; wref.column_dimensions['D'].width = 36
    lab(wref, 'B5', 'Punjab minimum monthly wage (UNVERIFIED, check the gazette)'); put(wref, 'C5', 40000, RS, inp=True)
    lab(wref, 'B6', 'Sindh minimum monthly wage (UNVERIFIED, check the gazette)'); put(wref, 'C6', 43000, RS, inp=True)
    lab(wref, 'B7', 'Your guard salary (Inputs)'); put(wref, 'C7', '=Inputs!C6', RS)
    lab(wref, 'B8', 'Check against Punjab'); put(wref, 'C8', '=IF(C7<C5,"Below reference: verify","At or above")'); lab(wref, 'B9', 'Check against Sindh'); put(wref, 'C9', '=IF(C7<C6,"Below reference: verify","At or above")')
    lab(wref, 'B11', 'US guard bill rate context, low (USD per hour)'); put(wref, 'C11', 25, '$#,##0', inp=True); lab(wref, 'B12', 'US guard bill rate context, high (USD per hour)'); put(wref, 'C12', 35, '$#,##0', inp=True)
    note(wref, 'B14', 'US rates are context only and are not comparable with Rs rates. Minimum wage rules, overtime law and licensing differ: confirm yours. This is not legal advice.')
    wref.conditional_formatting.add('C8:C9', FormulaRule(formula=['LEFT(C8,5)="Below"'], fill=RED, font=Font(color='B3261E', bold=True)))
    wb.save(os.path.join(OUT, 'GuardRate-Contract-Pricing-Sheet.xlsx'))

# =====================================================================
# B04  Cleaning Contract Profit and Churn Warning Sheet
# =====================================================================
def cleaning_warning():
    wb = Workbook()
    start_here(wb, 'Cleaning Contract Profit and Churn Warning Sheet', 'One sheet for the whole portfolio: which sites lose money and which accounts are at risk, month by month.',
      ['1. Settings: your labour cost per hour, target margin and the warning thresholds (all editable). Set the review month and the previous month (text like Nov26: letters then year digits, so spreadsheets keep it as text).',
       '2. Contracts: one row per site with monthly revenue, hours you bid, start date and notice period.',
       '3. Monthly log: one row per site per month with actual hours, supply cost, complaints, average response hours, inspection score and days since inspection.',
       '4. Dashboard: revenue per hour, margin, hours overrun, complaint change and five flags with a red / amber / green rating per site.',
       '5. Actions lists the sites to review, with owner and due date columns for you to fill in.'],
      ['Thresholds are editable EXAMPLES. No churn benchmark is claimed: slow responses and unaddressed complaints are widely named warning signs, but you decide what is worrying for your accounts.',
       'All site names, numbers and dates are made up. Works in Excel, Google Sheets and LibreOffice. No macros.'])
    ws = wb.create_sheet('Settings'); banner(ws, 'Settings', 'Yellow cells are yours (EXAMPLE values).')
    ws.column_dimensions['B'].width = 52; ws.column_dimensions['C'].width = 16; ws.column_dimensions['D'].width = 44
    st = [('Review month (text, e.g. Nov26)', 'Nov26', '@', 'Text such as Nov26 (same spelling in the log)'), ('Previous month (text, e.g. Oct26)', 'Oct26', '@', ''), ('Labour cost per hour (incl. burden)', 10, RS2, ''), ('Target margin', 0.25, PCT, 'Margin = (revenue - cost) / revenue'),
          ('Warn if hours exceed bid by more than', 0.15, PCT, ''), ('Warn if average response is slower than (hours)', 24, '0', ''), ('Warn if inspection score is below', 80, '0', ''), ('Warn if last inspection is older than (days)', 60, '0', '')]
    for i, (l, v, f, n) in enumerate(st): lab(ws, 'B%d' % (6 + i), l); put(ws, 'C%d' % (6 + i), v, f, inp=True); note(ws, 'D%d' % (6 + i), n)
    dv(ws, 'decimal', 'C8', operator='greaterThanOrEqual', formula1='0', error='0 or more'); dv(ws, 'decimal', 'C9:C10', operator='between', formula1='0', formula2='1', error='0% to 100%')
    dv(ws, 'decimal', 'C11:C13', operator='greaterThanOrEqual', formula1='0', error='0 or more')
    wc = wb.create_sheet('Contracts'); banner(wc, 'Contracts', 'One row per site (rows 6 to 25). Yellow = yours (EXAMPLE).')
    for col, w in zip('BCDEF', (26, 16, 16, 14, 14)): wc.column_dimensions[col].width = w
    head(wc, 5, ['Site', 'Monthly revenue', 'Bid hours per month', 'Start date', 'Notice period (days)'])
    import datetime
    sites = [('Harbour Offices', 3200, 220, 30), ('Greenfield School', 5200, 380, 60), ('Metro Clinic', 2800, 150, 30), ('Sunrise Mall (food court)', 4600, 300, 30),
             ('Delta Warehouse', 2400, 160, 30), ('Civic Library', 1900, 130, 30), ('Park View Gym', 2100, 140, 30), ('Elm Street Dental', 1500, 90, 30)]
    for i in range(20):
        r = 6 + i; s = sites[i] if i < len(sites) else (None, None, None, None)
        put(wc, 'B%d' % r, s[0], inp=True); put(wc, 'C%d' % r, s[1], RS, inp=True); put(wc, 'D%d' % r, s[2], '0', inp=True)
        put(wc, 'E%d' % r, datetime.date(2025, 3 + i % 8, 1) if s[0] else None, DATE, inp=True); put(wc, 'F%d' % r, s[3], '0', inp=True)
    dv(wc, 'decimal', 'C6:D25', operator='greaterThanOrEqual', formula1='0', error='0 or more')
    wl = wb.create_sheet('Monthly log'); banner(wl, 'Monthly log', 'One row per site per month (rows 6 to 205). Month as text like Nov26. Yellow = yours (EXAMPLE).')
    for col, w in zip('BCDEFGHI', (26, 12, 14, 14, 14, 16, 14, 16)): wl.column_dimensions[col].width = w
    head(wl, 5, ['Site', 'Month', 'Actual hours', 'Supply cost', 'Complaints', 'Average response (hours)', 'Inspection score', 'Days since inspection'])
    # (site, month) -> hours, supplies, complaints, response, score, days
    log = {'Harbour Offices': [(228, 120, 1, 6, 92, 20), (221, 118, 0, 5, 94, 35)], 'Greenfield School': [(395, 260, 2, 12, 88, 40), (452, 290, 4, 30, 76, 75)],
           'Metro Clinic': [(150, 110, 0, 4, 95, 15), (149, 105, 0, 3, 96, 30)], 'Sunrise Mall (food court)': [(318, 180, 3, 20, 82, 45), (360, 200, 5, 36, 74, 70)],
           'Delta Warehouse': [(158, 90, 0, 8, 85, 30), (165, 95, 1, 10, 83, 50)], 'Civic Library': [(131, 60, 1, 18, 84, 50), (128, 58, 1, 20, 82, 65)],
           'Park View Gym': [(150, 85, 2, 22, 81, 40), (146, 80, 1, 26, 85, 55)], 'Elm Street Dental': [(92, 40, 0, 2, 97, 10), (91, 42, 0, 2, 98, 25)]}
    k = 0
    for site, vals in log.items():
        for m, v in zip(('Oct26', 'Nov26'), vals):
            r = 6 + k; k += 1
            put(wl, 'B%d' % r, site, inp=True); put(wl, 'C%d' % r, m, '@', inp=True)
            for col, x, f in zip('DEFGHI', v, (NUM, RS, '0', NUM, '0', '0')): put(wl, '%s%d' % (col, r), x, f, inp=True)
    for r in range(6 + k, 206):
        for col in 'BCDEFGHI': put(wl, '%s%d' % (col, r), None, inp=True)
    dv(wl, 'decimal', 'D6:I205', operator='greaterThanOrEqual', formula1='0', error='0 or more')
    wd = wb.create_sheet('Dashboard'); banner(wd, 'Dashboard', 'Review month from Settings. Red / amber / green per site.')
    for col, w in zip('BCDEFGHIJKLMNOPQR', (26, 14, 12, 12, 13, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 10, 8)): wd.column_dimensions[col].width = w
    head(wd, 5, ['Site', 'Revenue', 'Actual hours', 'Revenue per hour', 'Cost (labour + supplies)', 'Margin', 'Hours vs bid', 'Complaints this month', 'Change vs last month', 'Response (hours)', 'Inspection score', 'Days since inspection', 'Flags', 'Rating', 'Why', 'Review #', ''])
    M = 'Settings!$C$6'; PM = 'Settings!$C$7'; LG = "'Monthly log'!"
    sums = lambda col, r, m=M: 'SUMIFS(%s$%s$6:$%s$205,%s$B$6:$B$205,$B%d,%s$C$6:$C$205,%s)' % (LG, col, col, LG, r, LG, m)
    for i in range(20):
        r = 6 + i; s = 6 + i
        put(wd, 'B%d' % r, '=IF(Contracts!B%d="","",Contracts!B%d)' % (s, s))
        put(wd, 'C%d' % r, '=IF(B%d="","",Contracts!C%d)' % (r, s), RS)
        put(wd, 'D%d' % r, '=IF(B%d="","",%s)' % (r, sums('D', r)), NUM)
        put(wd, 'E%d' % r, '=IF(OR(B%d="",D%d=0),"",C%d/D%d)' % (r, r, r, r), RS2)
        put(wd, 'F%d' % r, '=IF(B%d="","",D%d*Settings!$C$8+%s)' % (r, r, sums('E', r)), RS)
        put(wd, 'G%d' % r, '=IF(OR(B%d="",C%d=0),"",(C%d-F%d)/C%d)' % (r, r, r, r, r), PCT)
        put(wd, 'H%d' % r, '=IF(OR(B%d="",Contracts!D%d=0),"",D%d/Contracts!D%d-1)' % (r, s, r, s), PCT)
        put(wd, 'I%d' % r, '=IF(B%d="","",%s)' % (r, sums('F', r)), '0')
        put(wd, 'J%d' % r, '=IF(B%d="","",I%d-%s)' % (r, r, sums('F', r, PM)), '+0;-0;0')
        put(wd, 'K%d' % r, '=IF(B%d="","",IFERROR(AVERAGEIFS(%s$G$6:$G$205,%s$B$6:$B$205,$B%d,%s$C$6:$C$205,%s),""))' % (r, LG, LG, r, LG, M), NUM)
        put(wd, 'L%d' % r, '=IF(B%d="","",IFERROR(AVERAGEIFS(%s$H$6:$H$205,%s$B$6:$B$205,$B%d,%s$C$6:$C$205,%s),""))' % (r, LG, LG, r, LG, M), '0')
        put(wd, 'M%d' % r, '=IF(B%d="","",IFERROR(AVERAGEIFS(%s$I$6:$I$205,%s$B$6:$B$205,$B%d,%s$C$6:$C$205,%s),""))' % (r, LG, LG, r, LG, M), '0')
        put(wd, 'N%d' % r, '=IF(B%d="","",(G%d<Settings!$C$9)+(H%d>Settings!$C$10)+(AND(K%d<>"",K%d>Settings!$C$11))+(AND(L%d<>"",L%d<Settings!$C$12))+(AND(M%d<>"",M%d>Settings!$C$13)))' % (r, r, r, r, r, r, r, r, r), '0')
        put(wd, 'O%d' % r, '=IF(B%d="","",IF(OR(G%d<0,N%d>=3),"RED",IF(N%d>=1,"AMBER","GREEN")))' % (r, r, r, r))
        put(wd, 'P%d' % r, '=IF(B%d="","",IF(G%d<Settings!$C$9,"margin ","")&IF(H%d>Settings!$C$10,"hours over bid ","")&IF(AND(K%d<>"",K%d>Settings!$C$11),"slow response ","")&IF(AND(L%d<>"",L%d<Settings!$C$12),"low score ","")&IF(AND(M%d<>"",M%d>Settings!$C$13),"inspection overdue",""))' % ((r,) * 9))
        put(wd, 'Q%d' % r, '=IF(OR(O%d="RED",O%d="AMBER"),COUNTIF($O$6:O%d,"RED")+COUNTIF($O$6:O%d,"AMBER"),"")' % (r, r, r, r), '0')
    wd.conditional_formatting.add('O6:O25', CellIsRule(operator='equal', formula=['"RED"'], fill=RED, font=Font(color='B3261E', bold=True)))
    wd.conditional_formatting.add('O6:O25', CellIsRule(operator='equal', formula=['"AMBER"'], fill=AMB))
    wd.conditional_formatting.add('O6:O25', CellIsRule(operator='equal', formula=['"GREEN"'], fill=GRN))
    lab(wd, 'B27', 'Sites rated RED', True); put(wd, 'C27', '=COUNTIF(O6:O25,"RED")', '0', bold=True); lab(wd, 'B28', 'Sites rated AMBER', True); put(wd, 'C28', '=COUNTIF(O6:O25,"AMBER")', '0', bold=True)
    lab(wd, 'B29', 'Portfolio margin', True); put(wd, 'C29', '=IF(SUM(C6:C25)=0,0,(SUM(C6:C25)-SUM(F6:F25))/SUM(C6:C25))', PCT, bold=True)
    wa = wb.create_sheet('Actions'); banner(wa, 'Actions', 'Sites to review this month, in dashboard order. Fill in owner and due date.')
    for col, w in zip('BCDEFG', (6, 26, 10, 44, 18, 14)): wa.column_dimensions[col].width = w
    head(wa, 5, ['No.', 'Site', 'Rating', 'Why', 'Owner', 'Due date'])
    for i in range(20):
        r = 6 + i; n = i + 1
        put(wa, 'B%d' % r, n, '0')
        put(wa, 'C%d' % r, '=IFERROR(INDEX(Dashboard!$B$6:$B$25,MATCH(B%d,Dashboard!$Q$6:$Q$25,0)),"")' % r)
        put(wa, 'D%d' % r, '=IFERROR(INDEX(Dashboard!$O$6:$O$25,MATCH(B%d,Dashboard!$Q$6:$Q$25,0)),"")' % r)
        put(wa, 'E%d' % r, '=IFERROR(INDEX(Dashboard!$P$6:$P$25,MATCH(B%d,Dashboard!$Q$6:$Q$25,0)),"")' % r)
        put(wa, 'F%d' % r, None, inp=True); put(wa, 'G%d' % r, None, DATE, inp=True)
    wa.conditional_formatting.add('D6:D25', CellIsRule(operator='equal', formula=['"RED"'], fill=RED, font=Font(color='B3261E', bold=True)))
    wb.save(os.path.join(OUT, 'Cleaning-Contract-Profit-and-Churn-Warning-Sheet.xlsx'))

guardrate(); cleaning_warning(); print('built', OUT)
