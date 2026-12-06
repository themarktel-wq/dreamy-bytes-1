# Lane B 2026-12-06 S2: three formula workbooks (openpyxl, real formulas). usage: python3 laneb_s2.py <outdir>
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

def inputs_sheet(wb, title, sub, rows, start=6, widths=(54, 16, 46)):
    ws = wb.create_sheet(title); banner(ws, title, sub)
    for col, w in zip('BCD', widths): ws.column_dimensions[col].width = w
    for i, (l, v, fmt, n) in enumerate(rows):
        r = start + i; lab(ws, 'B%d' % r, l); put(ws, 'C%d' % r, v, fmt, inp=True)
        if n: note(ws, 'D%d' % r, n)
    return ws

# =====================================================================
# B01  Retreat Pricing and Fill-Scenario Planner
# =====================================================================
def retreat_pricing():
    wb = Workbook()
    start_here(wb, 'Retreat Pricing and Fill-Scenario Planner', 'Price a retreat so it makes money at two-thirds or half full, not only at a sell-out.',
      ['1. Inputs: nights, capacity, venue, food, teachers, travel, insurance, marketing, card fee, your own fee and a contingency. Yellow cells are yours. Numbers shown are EXAMPLES.',
       '2. Costs splits your costs into fixed costs (paid whatever the numbers) and per-guest costs.',
       '3. Price calculates the price that gives your desired profit at the minimum guests you are willing to run. You can type your own price on Inputs to override it.',
       '4. Scenarios shows profit at full, two-thirds full, half full, your minimum guests, and after expected cancellations (with the deposit you keep). It also gives the break-even number of guests.',
       '5. Market check compares your price with a reference range you can replace.'],
      ['Food per person per day (EXAMPLE 40 to 80), market range (EXAMPLE 1,500 to 4,000) and every other value are placeholders from public guides and made-up examples: use your own quotes and market.',
       'Works in Excel, Google Sheets and LibreOffice. No macros. Not financial advice: check contracts, taxes and insurance with a professional.'])
    rows = [('Nights', 5, '0', ''), ('Guest capacity', 12, '0', ''), ('Venue flat fee (fixed)', 3000, USD0, 'Use this OR the per-person rate (or both)'), ('Venue per person per night', 40, USD0, ''),
            ('Food per person per day', 50, USD0, 'EXAMPLE range 40 to 80'), ('Other cost per guest (welcome pack, supplies)', 30, USD0, ''), ('Facilitators and teachers (fixed)', 3000, USD0, ''),
            ('Transport (fixed)', 600, USD0, ''), ('Insurance (fixed)', 300, USD0, ''), ('Marketing and ad spend (fixed)', 1200, USD0, ''), ('Host fee for your own time (fixed)', 2500, USD0, 'Pay yourself first'),
            ('Card / payment fee (% of price)', 0.03, PCT, ''), ('Contingency (% on all costs)', 0.10, PCT, ''), ('Desired profit beyond your host fee', 3000, USD0, ''),
            ('Minimum guests you will run with', 8, '0', ''), ('Expected cancellations (guests)', 1, '0', ''), ('Deposit you keep when a guest cancels (% of price)', 0.30, PCT, ''),
            ('Price override (leave blank to use the calculated price)', None, USD0, ''), ('Market range low (EXAMPLE)', 1500, USD0, 'Replace with your market'), ('Market range high (EXAMPLE)', 4000, USD0, '')]
    wi = inputs_sheet(wb, 'Inputs', 'Yellow cells are yours (EXAMPLE values).', rows)
    dv(wi, 'whole', 'C6:C7', operator='greaterThanOrEqual', formula1='1', error='At least 1')
    dv(wi, 'decimal', 'C8:C16', operator='greaterThanOrEqual', formula1='0', error='Enter 0 or more'); dv(wi, 'decimal', 'C17:C18', operator='between', formula1='0', formula2='0.9', error='0% to 90%')
    dv(wi, 'decimal', 'C19', operator='greaterThanOrEqual', formula1='0', error='0 or more'); dv(wi, 'whole', 'C20:C21', operator='greaterThanOrEqual', formula1='0', error='0 or more')
    dv(wi, 'decimal', 'C22', operator='between', formula1='0', formula2='1', error='0% to 100%'); dv(wi, 'decimal', 'C23:C25', operator='greaterThanOrEqual', formula1='0', error='0 or more')
    wc = wb.create_sheet('Costs'); banner(wc, 'Costs', 'Fixed costs are paid whatever the number of guests. Per-guest costs grow with each guest.')
    wc.column_dimensions['B'].width = 52; wc.column_dimensions['C'].width = 16
    head(wc, 5, ['Fixed costs', 'Amount'])
    fx = [('Venue flat fee', '=Inputs!C8'), ('Facilitators and teachers', '=Inputs!C12'), ('Transport', '=Inputs!C13'), ('Insurance', '=Inputs!C14'), ('Marketing and ad spend', '=Inputs!C15'), ('Host fee (your time)', '=Inputs!C16')]
    for i, (l, f) in enumerate(fx): lab(wc, 'B%d' % (6 + i), l); put(wc, 'C%d' % (6 + i), f, USD0)
    lab(wc, 'B12', 'Total fixed costs', True); put(wc, 'C12', '=SUM(C6:C11)', USD0, bold=True)
    head(wc, 14, ['Per-guest costs', 'Amount'])
    pg = [('Venue per person (rate x nights)', '=Inputs!C9*Inputs!C6'), ('Food per person (rate x days; days = nights + 1)', '=Inputs!C10*(Inputs!C6+1)'), ('Other per guest', '=Inputs!C11')]
    for i, (l, f) in enumerate(pg): lab(wc, 'B%d' % (15 + i), l); put(wc, 'C%d' % (15 + i), f, USD0)
    lab(wc, 'B18', 'Total cost per guest', True); put(wc, 'C18', '=SUM(C15:C17)', USD0, bold=True)
    lab(wc, 'B20', 'Fixed costs with contingency'); put(wc, 'C20', '=C12*(1+Inputs!C18)', USD0, bold=True)
    lab(wc, 'B21', 'Cost per guest with contingency'); put(wc, 'C21', '=C18*(1+Inputs!C18)', USD0, bold=True)
    wp = wb.create_sheet('Price'); banner(wp, 'Price', 'The price that earns your desired profit at the minimum guests.')
    wp.column_dimensions['B'].width = 56; wp.column_dimensions['C'].width = 18; wp.column_dimensions['D'].width = 50
    PR = [('Minimum guests', '=Inputs!C20', '0', ''), ('Price needed per guest', '=((Costs!C20+Inputs!C19)/C6+Costs!C21)/(1-Inputs!C17)', USD, '((fixed + desired profit) / minimum guests + cost per guest) / (1 - card fee)'),
          ('Price rounded up to the nearest 10', '=CEILING(C7,10)', USD0, ''), ('PRICE USED', '=IF(Inputs!C23="",C8,Inputs!C23)', USD0, 'Your override on Inputs, or the rounded price'), ('Price per night', '=C9/Inputs!C6', USD, '')]
    for i, (l, f, fmt, n) in enumerate(PR):
        r = 6 + i; lab(wp, 'B%d' % r, l, bold=(i == 3)); put(wp, 'C%d' % r, f, fmt, bold=(i == 3)); note(wp, 'D%d' % r, n)
    ws = wb.create_sheet('Scenarios'); banner(ws, 'Scenarios', 'Profit at different fill levels, at the price used.')
    ws.column_dimensions['B'].width = 40
    for col in 'CDEFG': ws.column_dimensions[col].width = 16
    head(ws, 5, ['', 'Full', 'Two-thirds full', 'Half full', 'Minimum guests', 'Full, with cancellations'])
    g = ['=Inputs!C7', '=ROUND(Inputs!C7*2/3,0)', '=ROUND(Inputs!C7/2,0)', '=Inputs!C20', '=Inputs!C7-Inputs!C21']
    lab(ws, 'B6', 'Guests attending', True)
    for col, f in zip('CDEFG', g): put(ws, '%s6' % col, f, '0', bold=True)
    lab(ws, 'B7', 'Cancelled guests whose deposit you keep')
    for col in 'CDEF': put(ws, '%s7' % col, 0, '0')
    put(ws, 'G7', '=Inputs!C21', '0')
    SC = [('Revenue', '=Price!$C$9*{c}6+Price!$C$9*Inputs!$C$22*{c}7', USD0), ('Card fees', '={c}8*Inputs!$C$17', USD0), ('Per-guest costs', '=Costs!$C$21*{c}6', USD0), ('Fixed costs', '=Costs!$C$20', USD0),
          ('PROFIT', '={c}8-{c}9-{c}10-{c}11', USD0), ('Margin', '=IF({c}8=0,0,{c}12/{c}8)', PCT), ('Profit per attending guest', '=IF({c}6=0,0,{c}12/{c}6)', USD0)]
    for i, (l, f, fmt) in enumerate(SC):
        r = 8 + i; lab(ws, 'B%d' % r, l, bold=(i == 4))
        for col in 'CDEFG': put(ws, '%s%d' % (col, r), f.replace('{c}', col), fmt, bold=(i == 4))
    ws.conditional_formatting.add('C12:G12', CellIsRule(operator='lessThan', formula=['0'], fill=RED, font=Font(color='B3261E', bold=True)))
    lab(ws, 'B16', 'Break-even guests', True)
    put(ws, 'C16', '=IF(Price!C9*(1-Inputs!C17)-Costs!C21<=0,"never",CEILING(Costs!C20/(Price!C9*(1-Inputs!C17)-Costs!C21),1))', '0', bold=True)
    lab(ws, 'B17', 'Break-even as a share of capacity'); put(ws, 'C17', '=IF(ISNUMBER(C16),C16/Inputs!C7,"n/a")', PCT)
    note(ws, 'B19', 'Break-even guests = fixed costs / (price after card fee - cost per guest), rounded up. Cancelled guests keep your deposit share of the price but cost you nothing per guest.')
    wm = wb.create_sheet('Market check'); banner(wm, 'Market check', 'Your price against a reference range (EXAMPLE: replace with what comparable retreats charge near you).')
    wm.column_dimensions['B'].width = 46; wm.column_dimensions['C'].width = 20
    lab(wm, 'B5', 'Your price'); put(wm, 'C5', '=Price!C9', USD0); lab(wm, 'B6', 'Reference low (Inputs)'); put(wm, 'C6', '=Inputs!C24', USD0); lab(wm, 'B7', 'Reference high (Inputs)'); put(wm, 'C7', '=Inputs!C25', USD0)
    lab(wm, 'B8', 'Where you sit', True); put(wm, 'C8', '=IF(C5<C6,"Below the range",IF(C5>C7,"Above the range","Inside the range"))', bold=True)
    lab(wm, 'B9', 'Position within the range'); put(wm, 'C9', '=IF(C7=C6,0,(C5-C6)/(C7-C6))', PCT)
    note(wm, 'B11', 'The 1,500 to 4,000 range is an example from public guides and varies by country, venue and length. Use your own comparisons.')
    wb.save(os.path.join(OUT, 'Retreat-Pricing-and-Fill-Scenario-Planner.xlsx'))

# =====================================================================
# B02  Counselling Practice Fee and Break-Even Calculator (business arithmetic only)
# =====================================================================
def counselling():
    wb = Workbook()
    start_here(wb, 'Counselling Practice Fee and Break-Even Calculator', 'Business arithmetic for a private practice: minimum session fee and a sustainable weekly caseload. No clinical content.',
      ['1. Inputs: monthly practice costs, your income target, tax set-aside, weeks worked, sessions per week, no-show rate, sliding-scale share and discount. Yellow cells are yours. Numbers shown are EXAMPLES.',
       '2. Fees: the minimum average fee that meets your target, and the standard fee you need to list once sliding-scale and insurance-paid clients are included.',
       '3. Sliding scale: what each discounted slot costs you and how much the standard fee must rise to cover it.',
       '4. Caseload: take-home, hours and take-home per hour at 15, 20, 25 and 30 sessions a week.',
       '5. Cancellation policy: how much lower your fee can be if you collect a share of the fee on late cancellations. Notes holds reference ranges.'],
      ['This tool is business arithmetic only. It contains no clinical content and stores no client information. Fees may be affected by local rules and professional guidance: check yours.',
       'Reference ranges on the Notes sheet (about 20 to 27 sessions a week typical in practitioner reports, 30 to 35 in some models; costs about 20% to 35% of revenue) are EXAMPLES from public articles, not rules.',
       'Works in Excel, Google Sheets and LibreOffice. No macros. Not financial or tax advice.'])
    rows = [('Room or office rent per month', 600, USD0, ''), ('Professional insurance per month', 60, USD0, ''), ('Supervision per month', 200, USD0, ''), ('Training and CPD per month', 100, USD0, ''),
            ('Software and tools per month', 50, USD0, ''), ('Admin and other per month', 150, USD0, ''), ('(not used)', None, None, ''), ('Annual personal income target (take-home)', 48000, USD0, ''),
            ('Tax set-aside (% of pre-tax profit)', 0.25, PCT, 'Check with your accountant'), ('Weeks worked per year', 44, '0', ''), ('Target sessions per week', 20, '0', 'Booked sessions'),
            ('No-show and late-cancel rate', 0.08, PCT, 'Share of booked sessions that are not paid'), ('Share of a late-cancelled fee you collect', 0.5, PCT, 'Your cancellation policy'),
            ('Sliding-scale share of clients', 0.15, PCT, ''), ('Sliding-scale discount', 0.30, PCT, ''), ('Insurance-paid share of clients (optional)', 0.0, PCT, 'Leave 0 if not used'),
            ('Insurance reimbursement (% of standard fee)', 0.70, PCT, ''), ('Session length (hours)', 1, NUM2, ''), ('Admin and notes time (extra % of session time)', 0.35, PCT, '')]
    wi = inputs_sheet(wb, 'Inputs', 'Yellow cells are yours (EXAMPLE values).', rows)
    wi['B12'] = None; wi['C12'] = None; wi['B12'].border = Border(); wi['C12'].border = Border(); wi['C12'].fill = PatternFill()
    dv(wi, 'decimal', 'C6:C11', operator='greaterThanOrEqual', formula1='0', error='0 or more'); dv(wi, 'decimal', 'C13', operator='greaterThanOrEqual', formula1='0', error='0 or more')
    dv(wi, 'decimal', 'C14:C14', operator='between', formula1='0', formula2='0.9', error='0% to 90%'); dv(wi, 'decimal', 'C15', operator='between', formula1='1', formula2='52', error='1 to 52')
    dv(wi, 'decimal', 'C16', operator='between', formula1='1', formula2='60', error='1 to 60'); dv(wi, 'decimal', 'C17:C21', operator='between', formula1='0', formula2='1', error='0% to 100%')
    dv(wi, 'decimal', 'C22:C24', operator='greaterThanOrEqual', formula1='0', error='0 or more')
    wf = wb.create_sheet('Fees'); banner(wf, 'Fees', 'Your minimum fee and the standard fee to list.')
    wf.column_dimensions['B'].width = 58; wf.column_dimensions['C'].width = 18; wf.column_dimensions['D'].width = 56
    FR = [('Practice costs per year', '=12*SUM(Inputs!C6:C11)', USD0, ''), ('Pre-tax income needed per year', '=Inputs!C13/(1-Inputs!C14)', USD0, 'Take-home / (1 - tax set-aside)'),
          ('Booked sessions per year', '=Inputs!C16*Inputs!C15', '#,##0', 'Sessions per week x weeks worked'), ('Share of booked sessions that are paid', '=1-Inputs!C17', PCT, '1 - no-show rate'),
          ('MINIMUM AVERAGE FEE', '=(C7+C6)/(C8*C9)', USD, '(income needed + costs) / (booked sessions x paid share)'),
          ('Average fee as a share of the standard fee', '=(1-Inputs!C19-Inputs!C21)+Inputs!C19*(1-Inputs!C20)+Inputs!C21*Inputs!C22', PCT, 'Full-fee clients, sliding-scale clients and insurance-paid clients'),
          ('STANDARD FEE TO LIST', '=C10/C11', USD, 'Minimum average fee / average-fee share'), ('Minimum average fee with a late-cancel fee collected', '=(C7+C6)/(C8*(1-Inputs!C17*(1-Inputs!C18)))', USD, 'Unpaid share falls to no-show rate x (1 - share collected)'),
          ('Standard fee to list with that policy', '=C13/C11', USD, ''), ('Fee saved per session by collecting late-cancel fees', '=C12-C14', USD, '')]
    for i, (l, f, fmt, n) in enumerate(FR):
        r = 6 + i; lab(wf, 'B%d' % r, l, bold=(i in (4, 6))); put(wf, 'C%d' % r, f, fmt, bold=(i in (4, 6))); note(wf, 'D%d' % r, n)
    # rows: 6 costs,7 pretax,8 sessions,9 paid,10 MIN,11 share,12 STANDARD,13 min policy,14 std policy,15 saving -> fix references used above
    wss = wb.create_sheet('Sliding scale'); banner(wss, 'Sliding scale', 'What discounted slots cost you.')
    wss.column_dimensions['B'].width = 58; wss.column_dimensions['C'].width = 18
    SS = [('Standard fee', '=Fees!C12', USD), ('Sliding-scale fee', '=C6*(1-Inputs!C20)', USD), ('Cost of each discounted slot (income given up)', '=C6-C7', USD),
          ('Discounted slots per week', '=Inputs!C16*Inputs!C19', NUM), ('Income given up per week', '=C8*C9', USD0), ('Income given up per year', '=C10*Inputs!C15', USD0),
          ('Standard fee uplift needed to cover the discounts (vs minimum fee)', '=Fees!C12/Fees!C10-1', PCT)]
    for i, (l, f, fmt) in enumerate(SS): lab(wss, 'B%d' % (6 + i), l, bold=(i == 6)); put(wss, 'C%d' % (6 + i), f, fmt, bold=(i == 6))
    wcl = wb.create_sheet('Caseload'); banner(wcl, 'Caseload', 'Income and hours at different weekly caseloads, at the standard fee you list. Yellow session counts are editable.')
    wcl.column_dimensions['B'].width = 46
    for col in 'CDEF': wcl.column_dimensions[col].width = 16
    head(wcl, 5, ['', 'Scenario 1', 'Scenario 2', 'Scenario 3', 'Scenario 4'])
    lab(wcl, 'B6', 'Booked sessions per week', True)
    for col, s in zip('CDEF', (15, 20, 25, 30)): put(wcl, '%s6' % col, s, '0', inp=True)
    dv(wcl, 'decimal', 'C6:F6', operator='between', formula1='1', formula2='60', error='1 to 60')
    CR = [('Paid sessions per year', '={c}6*Inputs!$C$15*(1-Inputs!$C$17)', '#,##0'), ('Average fee per paid session', '=Fees!$C$12*Fees!$C$11', USD), ('Revenue per year', '={c}7*{c}8', USD0),
          ('Practice costs per year', '=Fees!$C$6', USD0), ('Pre-tax profit', '={c}9-{c}10', USD0), ('Tax set-aside', '=MAX(0,{c}11)*Inputs!$C$14', USD0), ('Take-home per year', '={c}11-{c}12', USD0),
          ('Take-home vs your target', '={c}13-Inputs!$C$13', USD0), ('Working hours per week (sessions + admin)', '={c}6*Inputs!$C$23*(1+Inputs!$C$24)', NUM), ('Take-home per working hour', '=IF({c}15=0,0,{c}13/({c}15*Inputs!$C$15))', USD),
          ('Practice costs as a share of revenue', '=IF({c}9=0,0,{c}10/{c}9)', PCT), ('Check', '=IF({c}15>35,"Heavy week: over 35 hours",IF({c}14<0,"Below income target","OK"))', None)]
    for i, (l, f, fmt) in enumerate(CR):
        r = 7 + i; lab(wcl, 'B%d' % r, l, bold=(i in (6,)))
        for col in 'CDEF': put(wcl, '%s%d' % (col, r), f.replace('{c}', col), fmt, bold=(i == 6))
    wcl.conditional_formatting.add('C18:F18', FormulaRule(formula=['C18<>"OK"'], fill=RED, font=Font(color='B3261E', bold=True)))
    wcp = wb.create_sheet('Cancellation policy'); banner(wcp, 'Cancellation policy', 'How collecting part of the fee on late cancellations changes the numbers.')
    wcp.column_dimensions['B'].width = 58; wcp.column_dimensions['C'].width = 18
    CP = [('No-show and late-cancel rate', '=Inputs!C17', PCT), ('Share of the fee you collect on those sessions', '=Inputs!C18', PCT), ('Unpaid share of booked sessions with the policy', '=Inputs!C17*(1-Inputs!C18)', PCT),
          ('Extra paid sessions per year from the policy', '=Fees!C8*(Inputs!C17-C8)', '#,##0.0'), ('Standard fee without the policy', '=Fees!C12', USD), ('Standard fee with the policy', '=Fees!C14', USD), ('Fee you can list lower by', '=C10-C11', USD)]
    for i, (l, f, fmt) in enumerate(CP): lab(wcp, 'B%d' % (6 + i), l, bold=(i == 6)); put(wcp, 'C%d' % (6 + i), f, fmt, bold=(i == 6))
    wn = wb.create_sheet('Notes'); banner(wn, 'Notes', 'Reference ranges (EXAMPLES from public practitioner articles). Compare with your own situation.')
    wn.column_dimensions['B'].width = 60; wn.column_dimensions['C'].width = 14; wn.column_dimensions['D'].width = 14
    head(wn, 5, ['Reference (EXAMPLE)', 'Low', 'High'])
    for i, (l, a, b, f) in enumerate((('Sessions per week reported as typical', 20, 27, '0'), ('Sessions per week in some higher-volume models', 30, 35, '0'), ('Practice costs as a share of revenue', 0.20, 0.35, PCT))):
        r = 6 + i; lab(wn, 'B%d' % r, l); put(wn, 'C%d' % r, a, f, inp=True); put(wn, 'D%d' % r, b, f, inp=True)
    lab(wn, 'B10', 'Your costs as a share of revenue at scenario 2'); put(wn, 'C10', '=Caseload!D17', PCT)
    note(wn, 'B12', 'Business arithmetic only. No clinical content. Local rules and professional guidance may limit fees, advertising and record keeping: check yours.')
    wb.save(os.path.join(OUT, 'Counselling-Practice-Fee-and-Break-Even-Calculator.xlsx'))

# =====================================================================
# B03  Lab Unit Cost and Margin Sheet (admin and pricing only)
# =====================================================================
def dental_lab():
    wb = Workbook()
    start_here(wb, 'Lab Unit Cost and Margin Sheet', 'Know the real cost and margin per unit, then price rush work and remakes honestly. Admin and pricing only.',
      ['1. Overheads: your monthly fixed costs. Labour: technician hourly cost, headcount and productive hours; overhead per productive hour is calculated.',
       '2. Products: list each product with material cost, technician minutes, finishing/QC minutes, shipping, remake allowance and your price. Cost per unit, margin and margin per technician hour are calculated.',
       '3. Rush: compare a rush fee with the extra overtime cost. Volume: monthly units, break-even units and an owner draw check.',
       '4. Reference holds EXAMPLE public price points: unverified, third-party, for comparison only.'],
      ['This is an admin and pricing tool. It gives no clinical, material-selection or treatment guidance. Product names are your own labels.',
       'All numbers are EXAMPLES. The reference price points ($70 to $110 for zirconia, $130 to $180 for e-max) are from third-party public price lists, are unverified and vary by country and lab: use your own market.',
       'Works in Excel, Google Sheets and LibreOffice. No macros. Not financial advice.'])
    wo = wb.create_sheet('Overheads'); banner(wo, 'Overheads', 'Monthly fixed costs. Yellow = yours (EXAMPLE).'); wo.column_dimensions['B'].width = 40; wo.column_dimensions['C'].width = 16
    for i, (l, v) in enumerate((('Rent', 1800), ('Utilities', 400), ('Software and licences', 250), ('Insurance', 150), ('Equipment depreciation', 600), ('Admin and other', 500))):
        lab(wo, 'B%d' % (6 + i), l); put(wo, 'C%d' % (6 + i), v, USD0, inp=True)
    lab(wo, 'B12', 'Total overheads per month', True); put(wo, 'C12', '=SUM(C6:C11)', USD0, bold=True); dv(wo, 'decimal', 'C6:C11', operator='greaterThanOrEqual', formula1='0', error='0 or more')
    wl = wb.create_sheet('Labour'); banner(wl, 'Labour', 'Technician cost and productive hours.'); wl.column_dimensions['B'].width = 52; wl.column_dimensions['C'].width = 16
    lab(wl, 'B6', 'Technician hourly cost including payroll burden'); put(wl, 'C6', 28, USD, inp=True); lab(wl, 'B7', 'Number of technicians'); put(wl, 'C7', 2, '0', inp=True)
    lab(wl, 'B8', 'Productive hours per technician per month'); put(wl, 'C8', 130, '0', inp=True)
    lab(wl, 'B9', 'Total productive hours per month', True); put(wl, 'C9', '=C7*C8', '0', bold=True)
    lab(wl, 'B10', 'Overhead per productive hour', True); put(wl, 'C10', '=IF(C9=0,0,Overheads!C12/C9)', USD, bold=True)
    lab(wl, 'B11', 'Fully loaded cost per technician hour'); put(wl, 'C11', '=C6+C10', USD)
    dv(wl, 'decimal', 'C6:C8', operator='greaterThanOrEqual', formula1='0', error='0 or more')
    wp = wb.create_sheet('Products'); banner(wp, 'Products', 'One row per product (your own labels). Yellow = yours (EXAMPLE values). Rows 6 to 15.')
    for col, w in zip('BCDEFGHIJKLMNOPQR', (26, 10, 11, 11, 10, 10, 10, 11, 11, 11, 11, 10, 14, 11, 11, 18, 14)): wp.column_dimensions[col].width = w
    head(wp, 5, ['Product', 'Material cost', 'Technician minutes', 'Finishing / QC minutes', 'Shipping per unit', 'Remake allowance', 'Your price', 'Labour cost', 'Overhead share', 'Cost per unit', 'Margin per unit', 'Margin %', 'Margin per technician hour', 'Ref. low (EXAMPLE)', 'Ref. high (EXAMPLE)', 'Price vs reference', 'Status'])
    prods = [('Zirconia crown (example label)', 12, 35, 15, 3, 0.05, 95, 70, 110), ('E-max crown (example label)', 22, 45, 20, 3, 0.06, 150, 130, 180), ('PFM crown (example label)', 18, 40, 15, 3, 0.05, 80, None, None),
             ('Full denture (example label)', 40, 120, 40, 6, 0.08, 320, None, None), ('Night guard (example label)', 8, 20, 10, 3, 0.03, 55, None, None)]
    for i in range(10):
        r = 6 + i; p = prods[i] if i < len(prods) else (None,) * 9
        put(wp, 'B%d' % r, p[0], inp=True)
        for col, v, f in zip('CDEFGH', p[1:7], (USD, '0', '0', USD, PCT, USD)): put(wp, '%s%d' % (col, r), v, f, inp=True)
        put(wp, 'I%d' % r, '=IF(B%d="","",(D%d+E%d)/60*Labour!$C$6)' % (r, r, r), USD); put(wp, 'J%d' % r, '=IF(B%d="","",(D%d+E%d)/60*Labour!$C$10)' % (r, r, r), USD)
        put(wp, 'K%d' % r, '=IF(B%d="","",(C%d+I%d+J%d+F%d)*(1+G%d))' % (r, r, r, r, r, r), USD); put(wp, 'L%d' % r, '=IF(B%d="","",H%d-K%d)' % (r, r, r), USD)
        put(wp, 'M%d' % r, '=IF(OR(B%d="",H%d=0),"",L%d/H%d)' % (r, r, r, r), PCT); put(wp, 'N%d' % r, '=IF(OR(B%d="",D%d+E%d=0),"",L%d/((D%d+E%d)/60))' % (r, r, r, r, r, r), USD)
        put(wp, 'O%d' % r, p[7], USD0, inp=True); put(wp, 'P%d' % r, p[8], USD0, inp=True)
        put(wp, 'Q%d' % r, '=IF(OR(B%d="",O%d=""),"",IF(H%d<O%d,"Below reference",IF(H%d>P%d,"Above reference","Inside reference")))' % (r, r, r, r, r, r))
        put(wp, 'R%d' % r, '=IF(B%d="","",IF(H%d<K%d,"LOSS",IF(M%d<0.2,"Thin margin","OK")))' % (r, r, r, r))
    dv(wp, 'decimal', 'C6:H15', operator='greaterThanOrEqual', formula1='0', error='0 or more')
    wp.conditional_formatting.add('R6:R15', FormulaRule(formula=['OR($R6="LOSS",$R6="Thin margin")'], fill=RED, font=Font(color='B3261E', bold=True)))
    wr = wb.create_sheet('Rush'); banner(wr, 'Rush', 'Is your rush fee enough to pay for the overtime?'); wr.column_dimensions['B'].width = 30
    for col in 'CDEFG': wr.column_dimensions[col].width = 16
    lab(wr, 'B5', 'Overtime premium (% on labour)'); put(wr, 'C5', 0.5, PCT, inp=True); lab(wr, 'B6', 'Rush fee (% of price)'); put(wr, 'C6', 0.25, PCT, inp=True)
    dv(wr, 'decimal', 'C5:C6', operator='between', formula1='0', formula2='3', error='0% to 300%')
    head(wr, 8, ['Product', 'Price', 'Extra overtime cost', 'Rush fee', 'Net of rush', 'Verdict'])
    for i in range(10):
        r = 9 + i; s = 6 + i
        put(wr, 'B%d' % r, '=IF(Products!B%d="","",Products!B%d)' % (s, s)); put(wr, 'C%d' % r, '=IF(Products!B%d="","",Products!H%d)' % (s, s), USD)
        put(wr, 'D%d' % r, '=IF(Products!B%d="","",Products!I%d*$C$5*(1+Products!G%d))' % (s, s, s), USD); put(wr, 'E%d' % r, '=IF(Products!B%d="","",C%d*$C$6)' % (s, r), USD)
        put(wr, 'F%d' % r, '=IF(Products!B%d="","",E%d-D%d)' % (s, r, r), USD); put(wr, 'G%d' % r, '=IF(Products!B%d="","",IF(F%d>=0,"Rush fee covers overtime","Rush fee too low"))' % (s, r))
    wr.conditional_formatting.add('G9:G18', FormulaRule(formula=['G9="Rush fee too low"'], fill=RED, font=Font(color='B3261E', bold=True)))
    wv = wb.create_sheet('Volume'); banner(wv, 'Volume', 'Monthly units, break-even and owner draw. Yellow units are yours (EXAMPLE).'); wv.column_dimensions['B'].width = 30
    for col in 'CDEFG': wv.column_dimensions[col].width = 16
    head(wv, 5, ['Product', 'Units per month', 'Revenue', 'Variable cost', 'Contribution'])
    units = [60, 25, 20, 4, 30]
    for i in range(10):
        r = 6 + i; s = 6 + i
        put(wv, 'B%d' % r, '=IF(Products!B%d="","",Products!B%d)' % (s, s)); put(wv, 'C%d' % r, units[i] if i < 5 else None, '0', inp=True)
        put(wv, 'D%d' % r, '=IF(Products!B%d="","",C%d*Products!H%d)' % (s, r, s), USD0)
        put(wv, 'E%d' % r, '=IF(Products!B%d="","",C%d*(Products!C%d+Products!I%d+Products!F%d)*(1+Products!G%d))' % (s, r, s, s, s, s), USD0); put(wv, 'F%d' % r, '=IF(Products!B%d="","",D%d-E%d)' % (s, r, r), USD0)
    lab(wv, 'B16', 'Totals', True); put(wv, 'C16', '=SUM(C6:C15)', '0', bold=True); put(wv, 'D16', '=SUM(D6:D15)', USD0, bold=True); put(wv, 'E16', '=SUM(E6:E15)', USD0, bold=True); put(wv, 'F16', '=SUM(F6:F15)', USD0, bold=True)
    lab(wv, 'B18', 'Overheads per month'); put(wv, 'C18', '=Overheads!C12', USD0); lab(wv, 'B19', 'Profit after overheads', True); put(wv, 'C19', '=F16-C18', USD0, bold=True)
    lab(wv, 'B20', 'Owner draw wanted per month'); put(wv, 'C20', 4000, USD0, inp=True); lab(wv, 'B21', 'Draw check'); put(wv, 'C21', '=IF(C19>=C20,"Covers your draw","Short by "&TEXT(C20-C19,"$#,##0"))')
    lab(wv, 'B22', 'Average contribution per unit'); put(wv, 'C22', '=IF(C16=0,0,F16/C16)', USD)
    lab(wv, 'B23', 'Break-even units per month (at this product mix)', True); put(wv, 'C23', '=IF(C22<=0,"n/a",CEILING(C18/C22,1))', '0', bold=True)
    lab(wv, 'B24', 'Units per month to cover overheads and your draw'); put(wv, 'C24', '=IF(C22<=0,"n/a",CEILING((C18+C20)/C22,1))', '0')
    wv.conditional_formatting.add('C19', CellIsRule(operator='lessThan', formula=['$C$20'], fill=RED))
    wref = wb.create_sheet('Reference'); banner(wref, 'Reference', 'EXAMPLE public price points. Third-party, unverified, for comparison only.'); wref.column_dimensions['B'].width = 70
    for t, r in (('Zirconia crown: about $70 to $110 per unit in some public lab price lists (EXAMPLE).', 5), ('E-max crown: about $130 to $180 per unit in some public lab price lists (EXAMPLE).', 6),
                 ('Dentist-side lab fees of about $60 to $180 per unit are quoted in public sources: these are what dentists pay, not what a lab costs.', 7),
                 ('These figures are unverified, differ by country and lab and are not a recommendation. This sheet gives no clinical or material guidance.', 9)):
        wref['B%d' % r] = t; wref['B%d' % r].alignment = Alignment(wrap_text=True); wref.row_dimensions[r].height = 32
    wb.save(os.path.join(OUT, 'Lab-Unit-Cost-and-Margin-Sheet.xlsx'))

retreat_pricing(); counselling(); dental_lab(); print('built', OUT)
