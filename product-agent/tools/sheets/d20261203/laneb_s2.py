# Lane B 2026-12-03 S2: Trainer Capacity and Package Price Sheet (xlsx, real formulas).
# usage: python3 laneb_s2.py <output.xlsx>
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

OUT = sys.argv[1]
ACC = '1F6F5C'
HF = Font(bold=True, color='FFFFFF'); HFILL = PatternFill('solid', fgColor=ACC)
INP = PatternFill('solid', fgColor='FFF4C2'); CALC = PatternFill('solid', fgColor='E8F3EF')
thin = Side(style='thin', color='C9D3CF'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
USD = '$#,##0.00'; USD0 = '$#,##0'; PCT = '0.0%'; NUM = '0.0'

wb = Workbook()

def banner(ws, title, sub, width=6):
    ws.sheet_view.showGridLines = False
    ws['B2'] = title; ws['B2'].font = Font(bold=True, size=18, color=ACC)
    ws['B3'] = sub; ws['B3'].font = Font(italic=True, color='5D6B67')
    ws.column_dimensions['A'].width = 3

def head(ws, row, labels, col=2):
    for i, l in enumerate(labels):
        c = ws.cell(row=row, column=col + i, value=l); c.font = HF; c.fill = HFILL
        c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True); c.border = BOX

def put(ws, ref, v, fmt=None, inp=False, bold=False):
    c = ws[ref]; c.value = v; c.border = BOX
    if fmt: c.number_format = fmt
    c.fill = INP if inp else (CALC if isinstance(v, str) and v.startswith('=') else PatternFill())
    if bold: c.font = Font(bold=True)
    return c

# ---------- Start Here
ws = wb.active; ws.title = 'Start Here'
banner(ws, 'Trainer Capacity and Package Price Sheet', 'Find the minimum price your training business must charge, based on the hours you can really bill.')
lines = ['HOW TO USE',
 '1. Go to Inputs. Yellow cells are yours. Every number shown is an EXAMPLE: replace it with your own.',
 '2. Rates shows your minimum hourly rate, private session price, group class price per dog and board-and-train weekly price.',
 '3. Packages turns the private price into 3, 5 and 10 session bundles with the discount you choose.',
 '4. Scenarios shows income at 15, 20 and 25 billable hours per week at the hourly rate you actually charge.',
 '5. Capacity checks your real weekly time: how many hours you work, how many you can bill, and where the rest goes.',
 '',
 'WHY CAPACITY MATTERS',
 'You cannot bill every hour you work. Travel, admin, marketing and session planning are real work that is not paid directly. The price has to cover them. Fifteen to twenty billable hours a week is a common planning range for a solo trainer, but use your own number.',
 '',
 'NOTES',
 'No macros. Works in Excel, Google Sheets and LibreOffice. The example numbers are not market data: compare them with local prices before you decide. This is a planning tool, not tax, legal or accounting advice.']
for i, t in enumerate(lines):
    c = ws.cell(row=5 + i, column=2, value=t); c.alignment = Alignment(wrap_text=True, vertical='top')
    if t in ('HOW TO USE', 'WHY CAPACITY MATTERS', 'NOTES'): c.font = Font(bold=True, color=ACC, size=12)
ws.column_dimensions['B'].width = 110
for r in (13, 16): ws.row_dimensions[r].height = 48

# ---------- Inputs
wi = wb.create_sheet('Inputs'); banner(wi, 'Inputs', 'Yellow cells are yours. Example values shown: replace them.')
wi.column_dimensions['B'].width = 52; wi.column_dimensions['C'].width = 16; wi.column_dimensions['D'].width = 48
head(wi, 5, ['Item', 'Value', 'Note'])
rows = [
 ('Desired annual take-home pay (after tax)', 60000, USD0, 'What you want to keep each year (example)'),
 ('Tax set-aside (% of pre-tax profit)', 0.25, PCT, 'Ask your accountant: set your own %'),
 ('Insurance per year', 900, USD0, ''),
 ('Software and subscriptions per year', 600, USD0, ''),
 ('Education and certification per year', 800, USD0, ''),
 ('Vehicle and travel costs per year', 2400, USD0, 'Fuel, upkeep, parking'),
 ('Rent or facility per year', 3600, USD0, 'Training space, storage'),
 ('Other overhead per year', 500, USD0, 'Equipment, treats, printing'),
 ('Marketing (% of revenue)', 0.08, PCT, 'Common planning range 5% to 12%: set your own'),
 ('Weeks off per year', 6, '0', 'Holidays, sick days, courses'),
 ('Billable hours per week', 18, NUM, 'Hours you are paid for, not hours you work'),
 ('Your current hourly rate (what you charge today)', 70, USD, 'Used by Scenarios'),
 ('Group class: dogs per class (max)', 6, '0', ''),
 ('Group class: sessions per course', 6, '0', ''),
 ('Group class: hours per session', 1, NUM, ''),
 ('Group class: expected fill rate', 0.7, PCT, 'Classes are rarely full'),
 ('Board-and-train: training hours per week', 10, NUM, 'Hands-on training hours per dog per week'),
 ('Board-and-train: care and overhead uplift', 0.3, PCT, 'Feeding, cleaning, supervision added on top'),
]
for i, (lab, val, fmt, note) in enumerate(rows):
    r = 6 + i
    c = wi.cell(row=r, column=2, value=lab); c.border = BOX
    put(wi, 'C%d' % r, val, fmt, inp=True); wi['D%d' % r] = note; wi['D%d' % r].font = Font(italic=True, color='5D6B67')
# named positions
I = {'take': 'Inputs!$C$6', 'tax': 'Inputs!$C$7', 'ins': 'Inputs!$C$8', 'soft': 'Inputs!$C$9', 'edu': 'Inputs!$C$10', 'veh': 'Inputs!$C$11',
     'rent': 'Inputs!$C$12', 'oth': 'Inputs!$C$13', 'mkt': 'Inputs!$C$14', 'off': 'Inputs!$C$15', 'bh': 'Inputs!$C$16', 'cur': 'Inputs!$C$17',
     'dogs': 'Inputs!$C$18', 'sess': 'Inputs!$C$19', 'ch': 'Inputs!$C$20', 'fill': 'Inputs!$C$21', 'bth': 'Inputs!$C$22', 'upl': 'Inputs!$C$23'}
dv_pct = DataValidation(type='decimal', operator='between', formula1='0', formula2='0.95', showErrorMessage=True, error='Enter a percentage between 0% and 95%')
dv_pos = DataValidation(type='decimal', operator='greaterThanOrEqual', formula1='0', showErrorMessage=True, error='Enter a number of 0 or more')
dv_wk = DataValidation(type='decimal', operator='between', formula1='0', formula2='51', showErrorMessage=True, error='Weeks off must be between 0 and 51')
dv_bh = DataValidation(type='decimal', operator='between', formula1='1', formula2='60', showErrorMessage=True, error='Billable hours per week must be between 1 and 60')
for dv in (dv_pct, dv_pos, dv_wk, dv_bh): wi.add_data_validation(dv)
for r in (7, 14, 21, 23): dv_pct.add('C%d' % r)
for r in (6, 8, 9, 10, 11, 12, 13, 17, 18, 19, 20, 22): dv_pos.add('C%d' % r)
dv_wk.add('C15'); dv_bh.add('C16')

# ---------- Rates
wr = wb.create_sheet('Rates'); banner(wr, 'Rates', 'Your minimum prices, worked out from your inputs.')
wr.column_dimensions['B'].width = 52; wr.column_dimensions['C'].width = 18; wr.column_dimensions['D'].width = 60
head(wr, 5, ['Result', 'Value', 'How it is worked out'])
R = [
 ('Fixed expenses per year', '=%s+%s+%s+%s+%s+%s' % (I['ins'], I['soft'], I['edu'], I['veh'], I['rent'], I['oth']), USD0, 'Insurance + software + education + vehicle + rent + other'),
 ('Pre-tax profit needed per year', '=%s/(1-%s)' % (I['take'], I['tax']), USD0, 'Take-home divided by (1 - tax set-aside)'),
 ('Revenue needed per year', '=(C7+C6)/(1-%s)' % I['mkt'], USD0, '(profit + fixed expenses) divided by (1 - marketing %)'),
 ('Weeks worked per year', '=52-%s' % I['off'], '0', '52 minus weeks off'),
 ('Billable hours per year', '=%s*C9' % I['bh'], '#,##0', 'Billable hours per week x weeks worked'),
 ('MINIMUM HOURLY RATE', '=C8/C10', USD, 'Revenue needed divided by billable hours: charge at least this'),
 ('Private session price (60 min)', '=ROUND(C11,0)', USD0, 'Minimum rate rounded to a whole dollar'),
 ('Group class price per dog (full course)', '=ROUND(C11*%s*%s/(%s*%s),0)' % (I['ch'], I['sess'], I['dogs'], I['fill']), USD0, 'Rate x class hours x sessions, shared over expected paying dogs'),
 ('Board-and-train price per week', '=ROUND(C11*%s*(1+%s),0)' % (I['bth'], I['upl']), USD0, 'Rate x training hours per week, plus care uplift'),
 ('Gap to your current rate (per hour)', '=%s-C11' % I['cur'], USD, 'Negative means you charge less than the minimum'),
]
for i, (lab, f, fmt, note) in enumerate(R):
    r = 6 + i
    c = wr.cell(row=r, column=2, value=lab); c.border = BOX
    put(wr, 'C%d' % r, f, fmt, bold=(i == 5)); wr['D%d' % r] = note; wr['D%d' % r].font = Font(italic=True, color='5D6B67')
wr['B11'].font = Font(bold=True, color=ACC)

# ---------- Packages
wp = wb.create_sheet('Packages'); banner(wp, 'Packages', 'Private session bundles. Yellow discount cells are yours.')
for col, w in zip('BCDEFGH', (22, 12, 14, 16, 16, 18, 22)): wp.column_dimensions[col].width = w
head(wp, 5, ['Package', 'Sessions', 'Discount', 'Package price', 'Price per session', 'Vs minimum rate', 'Status'])
for i, (name, n, d) in enumerate([('3-session pack', 3, 0.0), ('5-session pack', 5, 0.05), ('10-session pack', 10, 0.10)]):
    r = 6 + i
    wp['B%d' % r] = name; wp['B%d' % r].border = BOX
    put(wp, 'C%d' % r, n, '0', inp=True); put(wp, 'D%d' % r, d, PCT, inp=True)
    put(wp, 'E%d' % r, '=ROUND(C%d*Rates!$C$12*(1-D%d),0)' % (r, r), USD0)
    put(wp, 'F%d' % r, '=E%d/C%d' % (r, r), USD)
    put(wp, 'G%d' % r, '=F%d/Rates!$C$11-1' % r, PCT)
    put(wp, 'H%d' % r, '=IF(F%d<Rates!$C$11,"Below minimum rate","OK")' % r)
dvp2=DataValidation(type='decimal',operator='between',formula1='0',formula2='0.95',showErrorMessage=True,error='Enter a percentage between 0% and 95%');wp.add_data_validation(dvp2);dvp2.add('D6:D8')
wp['B10'] = 'A discount lowers your effective hourly rate. If a pack shows "Below minimum rate", raise the base price or cut the discount.'
wp['B10'].font = Font(italic=True, color='5D6B67')

# ---------- Scenarios
wsn = wb.create_sheet('Scenarios'); banner(wsn, 'Scenarios', 'What a year looks like at different billable hours, at the hourly rate you charge today (Inputs).')
wsn.column_dimensions['B'].width = 42
for col in 'CDE': wsn.column_dimensions[col].width = 16
head(wsn, 5, ['Per year', 'Case 1', 'Case 2', 'Case 3'])
wsn['B6'] = 'Billable hours per week'
for col, h in zip('CDE', (15, 20, 25)): put(wsn, '%s6' % col, h, NUM, inp=True)
dvb2=DataValidation(type='decimal',operator='between',formula1='1',formula2='60',showErrorMessage=True,error='Billable hours per week must be between 1 and 60');wsn.add_data_validation(dvb2);dvb2.add('C6:E6')
SC = [
 ('Weeks worked', '=Rates!$C$9', '0'),
 ('Hourly rate charged', '=%s' % I['cur'], USD),
 ('Revenue', '={c}6*{c}7*{c}8', USD0),
 ('Marketing', '={c}9*%s' % I['mkt'], USD0),
 ('Fixed expenses', '=Rates!$C$6', USD0),
 ('Pre-tax profit', '={c}9-{c}10-{c}11', USD0),
 ('Tax set-aside', '=MAX(0,{c}12)*%s' % I['tax'], USD0),
 ('Take-home', '={c}12-{c}13', USD0),
 ('Take-home vs your target', '={c}14-%s' % I['take'], USD0),
 ('Profit margin (pre-tax)', '=IF({c}9=0,0,{c}12/{c}9)', PCT),
]
for i, (lab, f, fmt) in enumerate(SC):
    r = 7 + i
    wsn['B%d' % r] = lab; wsn['B%d' % r].border = BOX
    for col in 'CDE': put(wsn, '%s%d' % (col, r), f.format(c=col), fmt)
for col in 'CDE': wsn['%s14' % col].font = Font(bold=True)
wsn['B6'].border = BOX; wsn['B14'].font = Font(bold=True, color=ACC)

# ---------- Capacity
wc = wb.create_sheet('Capacity'); banner(wc, 'Capacity', 'A typical working week. Yellow cells are yours (example numbers).')
wc.column_dimensions['B'].width = 40
for col in 'CDE': wc.column_dimensions[col].width = 16
head(wc, 5, ['Billable work', 'Count per week', 'Hours each', 'Hours per week'])
bill = [('Private sessions', 10, 1), ('Group classes', 2, 1), ('Board-and-train training hours', 0, 1)]
for i, (lab, n, h) in enumerate(bill):
    r = 6 + i; wc['B%d' % r] = lab; wc['B%d' % r].border = BOX
    put(wc, 'C%d' % r, n, '0', inp=True); put(wc, 'D%d' % r, h, NUM, inp=True); put(wc, 'E%d' % r, '=C%d*D%d' % (r, r), NUM)
wc['B9'] = 'Total billable hours'; wc['B9'].font = Font(bold=True)
put(wc, 'E9', '=SUM(E6:E8)', NUM, bold=True)
head(wc, 11, ['Unpaid work', '', '', 'Hours per week'])
unb = [('Travel between clients', 3), ('Admin, emails, invoicing', 3), ('Marketing and social media', 2), ('Session planning and client notes', 3), ('Learning and continuing education', 1)]
for i, (lab, h) in enumerate(unb):
    r = 12 + i; wc['B%d' % r] = lab; wc['B%d' % r].border = BOX; put(wc, 'E%d' % r, h, NUM, inp=True)
wc['B17'] = 'Total unpaid hours'; wc['B17'].font = Font(bold=True); put(wc, 'E17', '=SUM(E12:E16)', NUM, bold=True)
head(wc, 19, ['Check', '', '', 'Result'])
CK = [('Total hours worked per week', '=E9+E17', NUM), ('Billable share of the week', '=IF(E20=0,0,E9/E20)', PCT),
      ('Billable hours target (Inputs)', '=%s' % I['bh'], NUM), ('Billable hours vs target', '=E9-E22', NUM),
      ('Status', '=IF(E20>50,"Over 50 hours: risk of burnout",IF(E9>E22,"Booked above your pricing hours: price is safe",IF(E9=E22,"On target","Under target: raise price or book more")))', None)]
for i, (lab, f, fmt) in enumerate(CK):
    r = 20 + i; wc['B%d' % r] = lab; wc['B%d' % r].border = BOX; put(wc, 'E%d' % r, f, fmt)
wc.column_dimensions['E'].width = 44
dvq=DataValidation(type='decimal',operator='greaterThanOrEqual',formula1='0',showErrorMessage=True,error='Enter a number of 0 or more');wc.add_data_validation(dvq);dvq.add('C6:D8');dvq.add('E12:E16')

wb.save(OUT)
print('saved', OUT)
