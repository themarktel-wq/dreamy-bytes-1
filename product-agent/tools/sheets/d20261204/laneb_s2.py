# Lane B 2026-12-04 S2: three formula workbooks (xlsx, openpyxl, real formulas).
# usage: python3 laneb_s2.py <outdir>   (then recalc in LibreOffice headless for cached values)
import sys, os, datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.chart import LineChart, Reference

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
ACC = '1F6F5C'
HF = Font(bold=True, color='FFFFFF'); HFILL = PatternFill('solid', fgColor=ACC)
INP = PatternFill('solid', fgColor='FFF4C2'); CALC = PatternFill('solid', fgColor='E8F3EF')
thin = Side(style='thin', color='C9D3CF'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
RED = PatternFill('solid', bgColor='F8D0CC', fgColor='F8D0CC')
RS = '#,##0'; PCT = '0.0%'; DATE = 'yyyy-mm-dd'; NUM = '0.0'
D = datetime.date

def banner(ws, title, sub):
    ws.sheet_view.showGridLines = False
    ws['B2'] = title; ws['B2'].font = Font(bold=True, size=18, color=ACC)
    ws['B3'] = sub; ws['B3'].font = Font(italic=True, color='5D6B67'); ws.column_dimensions['A'].width = 3

def head(ws, row, labels, col=2):
    for i, l in enumerate(labels):
        c = ws.cell(row=row, column=col + i, value=l); c.font = HF; c.fill = HFILL
        c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True); c.border = BOX
    ws.row_dimensions[row].height = 34

def put(ws, ref, v, fmt=None, inp=False, bold=False):
    c = ws[ref]; c.value = v; c.border = BOX
    if fmt: c.number_format = fmt
    c.fill = INP if inp else (CALC if isinstance(v, str) and v.startswith('=') else PatternFill())
    if bold: c.font = Font(bold=True)
    return c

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
# B03  COD Cash Stuck Planner
# =====================================================================
def cash_planner():
    wb = Workbook()
    start_here(wb, 'COD Cash Stuck Planner', 'See how much cash is with your couriers each day, and the day supplier payments would not be covered.',
      ['1. Inputs: enter each courier\'s transit days, payout lag, settlement weekday, RTO % and COD fee. All numbers shown are EXAMPLES.',
       '2. Daily: enter the COD value you dispatch each day per courier (yellow). Dispatch dates start on the date set in Inputs.',
       '3. Suppliers: list the dates and amounts you must pay suppliers.',
       '4. Cash: read your lowest balance, the first shortfall date, days negative and the cash stuck with couriers. Chart shows balance and cash stuck.',
       'How the forecast works: expected cash = dispatched value x (1 - RTO %) x (1 - COD fee %). It arrives on dispatch date + transit days + payout lag, moved forward to the courier\'s settlement weekday if you set one. Cash that arrives after the last forecast day is not counted.'],
      ['Payout cycles differ by courier and sources disagree (about 3 to 7 days for some, 7 to 14 for others): ask each courier for its real cycle and replace the example values.',
       'Works in Excel, Google Sheets and LibreOffice. No macros. Not accounting or financial advice. Example numbers are not real data.'])
    wi = wb.create_sheet('Inputs'); banner(wi, 'Inputs', 'Yellow cells are yours. Example values: replace them.')
    for col, w in zip('BCDEFGH', (30, 16, 16, 18, 12, 14, 36)): wi.column_dimensions[col].width = w
    head(wi, 5, ['Courier', 'Transit days (dispatch to delivery)', 'Payout lag days (after delivery)', 'Settlement weekday (0 = any day, 1 = Mon ... 7 = Sun)', 'RTO %', 'COD fee % of collected', 'Note'])
    for i, (n, tr, lag, wd, rto, fee) in enumerate([('Courier A', 3, 7, 0, 0.25, 0.02), ('Courier B', 3, 4, 5, 0.30, 0.02), ('Courier C', 4, 14, 0, 0.20, 0.015)]):
        r = 6 + i; put(wi, 'B%d' % r, n, inp=True)
        for col, v, f in zip('CDEFG', (tr, lag, wd, rto, fee), ('0', '0', '0', PCT, PCT)): put(wi, '%s%d' % (col, r), v, f, inp=True)
        wi['H%d' % r] = 'EXAMPLE: ask your courier'; wi['H%d' % r].font = Font(italic=True, color='5D6B67')
    wi['B10'] = 'First dispatch date'; put(wi, 'C10', D(2026, 12, 7), DATE, inp=True)
    wi['B11'] = 'Opening cash balance'; put(wi, 'C11', 150000, RS, inp=True)
    dv(wi, 'whole', 'E6:E8', operator='between', formula1='0', formula2='7', error='Enter 0 to 7')
    dv(wi, 'decimal', 'F6:G8', operator='between', formula1='0', formula2='0.95', error='Enter a percentage between 0% and 95%')
    dv(wi, 'whole', 'C6:D8', operator='between', formula1='0', formula2='60', error='Enter days between 0 and 60')
    for r in (10, 11): wi['B%d' % r].border = BOX
    # Daily sheet
    wd = wb.create_sheet('Daily'); banner(wd, 'Daily', '98 days (14 weeks). Yellow = COD value you dispatch each day. Grey columns are formulas.')
    hdr = ['Date']
    for k in range(3): hdr += ['=Inputs!$B$%d&" dispatched"' % (6 + k), '=Inputs!$B$%d&" expected cash"' % (6 + k), '=Inputs!$B$%d&" cash arrives on"' % (6 + k)]
    hdr += ['Cash in today', 'Supplier payments today', 'Net', 'Closing balance', 'Shortfall?', 'Cash stuck with couriers']
    head(wd, 5, hdr)
    wd.column_dimensions['B'].width = 14
    for col in 'CDEFGHIJKLMNOPQ': wd.column_dimensions[col].width = 15
    R0, R1 = 6, 6 + 97
    for i in range(98):
        r = R0 + i
        put(wd, 'B%d' % r, '=Inputs!$C$10+%d' % i if i else '=Inputs!$C$10', DATE)
        for k, (c1, c2, c3) in enumerate((('C', 'D', 'E'), ('F', 'G', 'H'), ('I', 'J', 'K'))):
            base = (60000 + (i % 7) * 5000, 40000 + ((i * 3) % 7) * 4000, 25000 + ((i * 5) % 7) * 3000)[k]
            put(wd, '%s%d' % (c1, r), base, RS, inp=True)
            cr = 6 + k
            put(wd, '%s%d' % (c2, r), '=%s%d*(1-Inputs!$F$%d)*(1-Inputs!$G$%d)' % (c1, r, cr, cr), RS)
            x = '$B%d+Inputs!$C$%d+Inputs!$D$%d' % (r, cr, cr)
            put(wd, '%s%d' % (c3, r), '=%s+IF(Inputs!$E$%d=0,0,MOD(Inputs!$E$%d-WEEKDAY(%s,2),7))' % (x, cr, cr, x), DATE)
        put(wd, 'L%d' % r, '=SUMIF($E$%d:$E$%d,$B%d,$D$%d:$D$%d)+SUMIF($H$%d:$H$%d,$B%d,$G$%d:$G$%d)+SUMIF($K$%d:$K$%d,$B%d,$J$%d:$J$%d)' % ((R0, R1, r) * 1 + (R0, R1) + (R0, R1, r, R0, R1) + (R0, R1, r, R0, R1)) if False else
            '=SUMIF($E$%d:$E$%d,$B%d,$D$%d:$D$%d)+SUMIF($H$%d:$H$%d,$B%d,$G$%d:$G$%d)+SUMIF($K$%d:$K$%d,$B%d,$J$%d:$J$%d)' % (R0, R1, r, R0, R1, R0, R1, r, R0, R1, R0, R1, r, R0, R1), RS)
        put(wd, 'M%d' % r, '=SUMIF(Suppliers!$B$6:$B$45,$B%d,Suppliers!$C$6:$C$45)' % r, RS)
        put(wd, 'N%d' % r, '=L%d-M%d' % (r, r), RS)
        put(wd, 'O%d' % r, ('=Inputs!$C$11+N%d' % r) if i == 0 else '=O%d+N%d' % (r - 1, r), RS)
        put(wd, 'P%d' % r, '=IF(O%d<0,"SHORT","")' % r)
        put(wd, 'Q%d' % r, ('=D%d+G%d+J%d-L%d' % (r, r, r, r)) if i == 0 else '=Q%d+D%d+G%d+J%d-L%d' % (r - 1, r, r, r, r), RS)
    wd.conditional_formatting.add('O%d:O%d' % (R0, R1), CellIsRule(operator='lessThan', formula=['0'], fill=RED, font=Font(color='B3261E', bold=True)))
    wd.freeze_panes = 'C6'
    ws = wb.create_sheet('Suppliers'); banner(ws, 'Suppliers', 'Payments you must make. Yellow cells are yours (EXAMPLE rows shown).')
    ws.column_dimensions['B'].width = 16; ws.column_dimensions['C'].width = 16; ws.column_dimensions['D'].width = 34
    head(ws, 5, ['Payment date', 'Amount', 'Supplier / note'])
    sup = [(D(2026, 12, 17), 250000, 'Supplier 1 (example)'), (D(2027, 1, 7), 300000, 'Supplier 1 (example)'), (D(2027, 1, 21), 300000, 'Supplier 2 (example)'),
           (D(2027, 2, 4), 350000, 'Supplier 1 (example)'), (D(2027, 2, 18), 350000, 'Supplier 2 (example)'), (D(2027, 3, 4), 400000, 'Supplier 1 (example)')]
    for i in range(40):
        r = 6 + i; d_, a_, n_ = sup[i] if i < len(sup) else (None, None, None)
        put(ws, 'B%d' % r, d_, DATE, inp=True); put(ws, 'C%d' % r, a_, RS, inp=True); put(ws, 'D%d' % r, n_, inp=True)
    # Cash summary
    wc = wb.create_sheet('Cash'); banner(wc, 'Cash', 'Your cash position over the 14-week forecast.')
    wc.column_dimensions['B'].width = 44; wc.column_dimensions['C'].width = 18
    head(wc, 5, ['Result', 'Value'])
    cr = [('Opening cash balance', '=Inputs!$C$11', RS), ('Total supplier payments in the period', '=SUM(Daily!M%d:M%d)' % (R0, R1), RS),
          ('Total cash received from couriers in the period', '=SUM(Daily!L%d:L%d)' % (R0, R1), RS),
          ('Lowest closing balance', '=MIN(Daily!O%d:O%d)' % (R0, R1), RS),
          ('Date of lowest balance', '=INDEX(Daily!B%d:B%d,MATCH(C9,Daily!O%d:O%d,0))' % (R0, R1, R0, R1), DATE),
          ('First shortfall date (blank = none)', '=IFERROR(INDEX(Daily!B%d:B%d,MATCH("SHORT",Daily!P%d:P%d,0)),"none")' % (R0, R1, R0, R1), DATE),
          ('Days with a negative balance', '=COUNTIF(Daily!O%d:O%d,"<0")' % (R0, R1), '0'),
          ('Largest cash stuck with couriers', '=MAX(Daily!Q%d:Q%d)' % (R0, R1), RS),
          ('Cash stuck with couriers on the last day', '=Daily!Q%d' % R1, RS),
          ('Closing balance on the last day', '=Daily!O%d' % R1, RS)]
    for i, (lab, f, fmt) in enumerate(cr):
        r = 6 + i; wc['B%d' % r] = lab; wc['B%d' % r].border = BOX; put(wc, 'C%d' % r, f, fmt, bold=(i in (3, 5)))
    lc = LineChart(); lc.title = 'Closing balance and cash stuck with couriers'; lc.height = 9; lc.width = 22
    lc.add_data(Reference(wd, min_col=15, min_row=5, max_row=R1), titles_from_data=True)
    lc.add_data(Reference(wd, min_col=17, min_row=5, max_row=R1), titles_from_data=True)
    lc.set_categories(Reference(wd, min_col=2, min_row=R0, max_row=R1)); wc.add_chart(lc, 'B18')
    wb.save(os.path.join(OUT, 'COD-Cash-Stuck-Planner.xlsx'))

# =====================================================================
# B04  Accessory Margin and Bundle Pricer
# =====================================================================
def accessory():
    wb = Workbook()
    start_here(wb, 'Accessory Margin and Bundle Pricer', 'Know the real margin on every accessory and the lowest safe price for each bundle.',
      ['1. Rules: set your target margin and the rounding step for suggested prices (for example 10 or 50).',
       '2. Items: list each item with category, cost, selling price and units sold per month. Margin, monthly profit, rank and the price for your target margin are calculated.',
       '3. Bundles: pick 2 to 4 items from the drop-downs, type the bundle price you plan to charge. See the discount, margin, the lowest safe price and the biggest discount you can give.',
       '4. Categories shows which categories earn the profit. What-if shows margin if supplier cost rises or you discount.',
       'Margin % = (price - cost) / price. Lowest safe bundle price = total cost / (1 - target margin), rounded up to your step.'],
      ['Published claims for accessory margins range widely (roughly 40% to 90%). Use your own costs: the example items and prices are made up, in Rs.',
       'Works in Excel, Google Sheets and LibreOffice. No macros. Not accounting advice.'])
    wr = wb.create_sheet('Rules'); banner(wr, 'Rules', 'Yellow cells are yours.')
    wr.column_dimensions['B'].width = 40; wr.column_dimensions['C'].width = 16
    wr['B6'] = 'Target gross margin'; put(wr, 'C6', 0.5, PCT, inp=True)
    wr['B7'] = 'Round suggested prices up to nearest (Rs)'; put(wr, 'C7', 10, '0', inp=True)
    for r in (6, 7): wr['B%d' % r].border = BOX
    dv(wr, 'decimal', 'C6', operator='between', formula1='0', formula2='0.95', error='Enter 0% to 95%')
    dv(wr, 'decimal', 'C7', operator='greaterThan', formula1='0', error='Enter a number above 0')
    wr['B9'] = 'Categories'; wr['B9'].font = Font(bold=True, color=ACC)
    cats = ['Cases', 'Screen protectors', 'Cables', 'Chargers', 'Audio', 'Other']
    for i, c in enumerate(cats): put(wr, 'B%d' % (10 + i), c, inp=True)
    # Items
    wi = wb.create_sheet('Items'); banner(wi, 'Items', 'One row per item (EXAMPLE data in Rs). Yellow = yours. Rows 6 to 45.')
    for col, w in zip('BCDEFGHIJKLM', (18, 26, 10, 10, 10, 10, 12, 14, 14, 8, 16, 18)): wi.column_dimensions[col].width = w
    head(wi, 5, ['Category', 'Item', 'Cost', 'Price', 'Units per month', 'Margin %', 'Margin per unit', 'Monthly revenue', 'Monthly gross profit', 'Rank', 'Price for target margin', 'Status'])
    items = [('Cases', 'Silicone case basic', 150, 600, 60), ('Cases', 'Premium hard case', 400, 1200, 25), ('Cases', 'Clear gel case', 100, 500, 40),
             ('Screen protectors', 'Tempered glass', 70, 450, 90), ('Screen protectors', 'Privacy glass', 180, 800, 20), ('Screen protectors', 'Hydrogel film', 120, 600, 15),
             ('Cables', 'Type-C cable 1m', 130, 450, 50), ('Cables', 'Lightning cable 1m', 350, 900, 20), ('Cables', 'Braided cable 2m', 220, 700, 18),
             ('Chargers', '20W wall charger', 650, 1500, 30), ('Chargers', '65W GaN charger', 1800, 3200, 8), ('Chargers', 'Car charger', 400, 900, 12),
             ('Audio', 'Wired earphones', 180, 600, 35), ('Audio', 'Wireless earbuds', 1700, 3300, 14), ('Audio', 'Bluetooth speaker', 1500, 2800, 6),
             ('Other', 'Phone stand', 120, 500, 22), ('Other', 'Power bank 10000mAh', 2200, 3600, 9), ('Other', 'Memory card 64GB', 700, 1100, 10)]
    for i in range(40):
        r = 6 + i; it = items[i] if i < len(items) else (None, None, None, None, None)
        put(wi, 'B%d' % r, it[0], inp=True); put(wi, 'C%d' % r, it[1], inp=True); put(wi, 'D%d' % r, it[2], RS, inp=True); put(wi, 'E%d' % r, it[3], RS, inp=True); put(wi, 'F%d' % r, it[4], '0', inp=True)
        put(wi, 'G%d' % r, '=IF(OR(C%d="",E%d=0),"",(E%d-D%d)/E%d)' % (r, r, r, r, r), PCT)
        put(wi, 'H%d' % r, '=IF(C%d="","",E%d-D%d)' % (r, r, r), RS)
        put(wi, 'I%d' % r, '=IF(C%d="","",E%d*F%d)' % (r, r, r), RS)
        put(wi, 'J%d' % r, '=IF(C%d="","",H%d*F%d)' % (r, r, r), RS)
        put(wi, 'K%d' % r, '=IF(C%d="","",RANK(J%d,$J$6:$J$45))' % (r, r), '0')
        put(wi, 'L%d' % r, '=IF(C%d="","",CEILING(D%d/(1-Rules!$C$6),Rules!$C$7))' % (r, r), RS)
        put(wi, 'M%d' % r, '=IF(C%d="","",IF(G%d<Rules!$C$6,"Below target margin","OK"))' % (r, r))
    dv(wi, 'list', 'B6:B45', formula1='=Rules!$B$10:$B$15'); dv(wi, 'decimal', 'D6:F45', operator='greaterThanOrEqual', formula1='0', error='Enter a number of 0 or more')
    wi.conditional_formatting.add('M6:M45', FormulaRule(formula=['$M6="Below target margin"'], fill=RED, font=Font(color='B3261E', bold=True)))
    wi.freeze_panes = 'D6'
    # Bundles
    wbn = wb.create_sheet('Bundles'); banner(wbn, 'Bundles', 'Pick 2 to 4 items from the lists and type the bundle price you plan to charge.')
    for col, w in zip('BCDEFGHIJKLMNOP', (20, 22, 22, 22, 22, 12, 12, 14, 11, 11, 13, 16, 16, 14, 22)): wbn.column_dimensions[col].width = w
    head(wbn, 5, ['Bundle name', 'Item 1', 'Item 2', 'Item 3 (optional)', 'Item 4 (optional)', 'Sum of prices', 'Total cost', 'Bundle price', 'Discount vs sum', 'Margin %', 'Margin per bundle', 'Lowest safe price', 'Biggest discount at target', 'Break-even discount', 'Status'])
    bl = [('Starter pack', 'Silicone case basic', 'Tempered glass', '20W wall charger', None, 2200), ('Cable duo', 'Type-C cable 1m', 'Braided cable 2m', None, None, 1050),
          ('Audio set', 'Wireless earbuds', 'Phone stand', None, None, 3500), ('Full kit', 'Premium hard case', 'Privacy glass', '65W GaN charger', 'Type-C cable 1m', 5000)]
    for i in range(10):
        r = 6 + i; b = bl[i] if i < len(bl) else (None,) * 6
        for col, v in zip('BCDEF', b[:5]): put(wbn, '%s%d' % (col, r), v, inp=True)
        put(wbn, 'I%d' % r, b[5], RS, inp=True)
        pr = lambda c: 'IFERROR(INDEX(Items!$E$6:$E$45,MATCH(%s%d,Items!$C$6:$C$45,0)),0)' % (c, r)
        co = lambda c: 'IFERROR(INDEX(Items!$D$6:$D$45,MATCH(%s%d,Items!$C$6:$C$45,0)),0)' % (c, r)
        put(wbn, 'G%d' % r, '=IF(C%d="","",%s)' % (r, '+'.join(pr(c) for c in 'CDEF')), RS)
        put(wbn, 'H%d' % r, '=IF(C%d="","",%s)' % (r, '+'.join(co(c) for c in 'CDEF')), RS)
        put(wbn, 'J%d' % r, '=IF(OR(C%d="",G%d=0),"",1-I%d/G%d)' % (r, r, r, r), PCT)
        put(wbn, 'K%d' % r, '=IF(OR(C%d="",I%d=0),"",(I%d-H%d)/I%d)' % (r, r, r, r, r), PCT)
        put(wbn, 'L%d' % r, '=IF(C%d="","",I%d-H%d)' % (r, r, r), RS)
        put(wbn, 'M%d' % r, '=IF(C%d="","",CEILING(H%d/(1-Rules!$C$6),Rules!$C$7))' % (r, r), RS)
        put(wbn, 'N%d' % r, '=IF(OR(C%d="",G%d=0),"",MAX(0,1-(H%d/(1-Rules!$C$6))/G%d))' % (r, r, r, r), PCT)
        put(wbn, 'O%d' % r, '=IF(OR(C%d="",G%d=0),"",1-H%d/G%d)' % (r, r, r, r), PCT)
        put(wbn, 'P%d' % r, '=IF(C%d="","",IF(I%d<H%d,"LOSS",IF(I%d<M%d,"Below target margin","OK")))' % (r, r, r, r, r))
    for col in 'CDEF': dv(wbn, 'list', '%s6:%s15' % (col, col), formula1='=Items!$C$6:$C$45')
    wbn.conditional_formatting.add('P6:P15', FormulaRule(formula=['OR($P6="LOSS",$P6="Below target margin")'], fill=RED, font=Font(color='B3261E', bold=True)))
    # Categories
    wk = wb.create_sheet('Categories'); banner(wk, 'Categories', 'Which categories bring the revenue and the profit.')
    for col, w in zip('BCDEFG', (22, 16, 12, 16, 12, 12)): wk.column_dimensions[col].width = w
    head(wk, 5, ['Category', 'Monthly revenue', 'Revenue share', 'Monthly gross profit', 'Profit share', 'Margin %'])
    for i in range(6):
        r = 6 + i
        put(wk, 'B%d' % r, '=Rules!B%d' % (10 + i))
        put(wk, 'C%d' % r, '=SUMIF(Items!$B$6:$B$45,B%d,Items!$I$6:$I$45)' % r, RS)
        put(wk, 'D%d' % r, '=IF($C$12=0,0,C%d/$C$12)' % r, PCT)
        put(wk, 'E%d' % r, '=SUMIF(Items!$B$6:$B$45,B%d,Items!$J$6:$J$45)' % r, RS)
        put(wk, 'F%d' % r, '=IF($E$12=0,0,E%d/$E$12)' % r, PCT)
        put(wk, 'G%d' % r, '=IF(C%d=0,0,E%d/C%d)' % (r, r, r), PCT)
    wk['B12'] = 'Total'; wk['B12'].font = Font(bold=True)
    put(wk, 'C12', '=SUM(C6:C11)', RS, bold=True); put(wk, 'D12', '=SUM(D6:D11)', PCT); put(wk, 'E12', '=SUM(E6:E11)', RS, bold=True); put(wk, 'F12', '=SUM(F6:F11)', PCT); put(wk, 'G12', '=IF(C12=0,0,E12/C12)', PCT, bold=True)
    # What-if
    ww = wb.create_sheet('What-if'); banner(ww, 'What-if', 'Shop-wide gross margin if supplier costs rise and if you discount everything. Yellow headers are editable.')
    ww.column_dimensions['B'].width = 30
    for col in 'CDEF': ww.column_dimensions[col].width = 14
    ww['B5'] = 'Monthly revenue (from Items)'; put(ww, 'C5', '=SUM(Items!I6:I45)', RS); ww['B6'] = 'Monthly cost of goods (from Items)'; put(ww, 'C6', '=SUMPRODUCT(Items!D6:D45,Items!F6:F45)', RS)
    ww['B8'] = 'Gross margin %'; ww['B8'].font = Font(bold=True, color=ACC)
    ww['B9'] = 'Supplier cost rise (down) / discount (across)'
    for col, dsc in zip('CDEF', (0, 0.05, 0.10, 0.15)): put(ww, '%s9' % col, dsc, PCT, inp=True)
    for i, inc in enumerate((0, 0.05, 0.10)):
        r = 10 + i; put(ww, 'B%d' % r, inc, PCT, inp=True)
        for col in 'CDEF': put(ww, '%s%d' % (col, r), '=IF($C$5*(1-%s$9)=0,0,($C$5*(1-%s$9)-$C$6*(1+$B%d))/($C$5*(1-%s$9)))' % (col, col, r, col), PCT)
    ww['B14'] = 'Monthly gross profit'; ww['B14'].font = Font(bold=True, color=ACC)
    ww['B15'] = 'Supplier cost rise (down) / discount (across)'
    for col in 'CDEF': put(ww, '%s15' % col, '=%s9' % col, PCT)
    for i in range(3):
        r = 16 + i; put(ww, 'B%d' % r, '=B%d' % (10 + i), PCT)
        for col in 'CDEF': put(ww, '%s%d' % (col, r), '=$C$5*(1-%s$15)-$C$6*(1+$B%d)' % (col, r), RS)
    ww.conditional_formatting.add('C10:F12', CellIsRule(operator='lessThan', formula=['Rules!$C$6'], fill=RED))
    wb.save(os.path.join(OUT, 'Accessory-Margin-and-Bundle-Pricer.xlsx'))

# =====================================================================
# B05  Open-to-Buy Season Planner
# =====================================================================
def otb():
    wb = Workbook()
    start_here(wb, 'Open-to-Buy Season Planner', 'Turn planned sales, markdowns and target stock into a monthly buying budget, and see when purchase orders have used it up.',
      ['1. Inputs: set your markup multiplier, weeks per month, opening stock and the stock check tolerance. All numbers are EXAMPLES in Rs.',
       '2. Plan: type the 12 month names, planned net sales, planned markdown % of sales and the weeks of stock cover you want at month end. Planned purchases are calculated.',
       '3. PO log: enter every purchase order with delivery month, status (Received or On order) and cost. Retail value is cost x your markup multiplier.',
       '4. OTB: open-to-buy = planned purchases - received - on order. A negative number is marked OVER-COMMITTED even if you have cash.',
       '5. Actuals: type real month-end stock at retail and see whether you are within the tolerance (default 5%). Margin shows markup, margin after markdowns and GMROI.',
       'Formulas: planned end-of-month stock = next month sales / weeks per month x weeks of cover. Planned purchases (retail) = sales + markdowns + end stock - beginning stock.'],
      ['The plus or minus 5% month-end stock check follows a common open-to-buy guide: set your own tolerance. Not accounting or buying advice.',
       'Works in Excel, Google Sheets and LibreOffice. No macros. Example numbers are made up.'])
    wi = wb.create_sheet('Inputs'); banner(wi, 'Inputs', 'Yellow cells are yours.'); wi.column_dimensions['B'].width = 46; wi.column_dimensions['C'].width = 16; wi.column_dimensions['D'].width = 44
    rows = [('Markup multiplier (retail / cost)', 2.2, '0.00', 'EXAMPLE: 2.2x means cost is 45.5% of retail'), ('Weeks per month', 4.33, '0.00', ''), ('Opening stock at retail (start of month 1)', 2000000, RS, 'EXAMPLE'),
            ('Sales estimate for the month after month 12', 950000, RS, 'Needed for month 12 end stock'), ('Month-end stock check tolerance', 0.05, PCT, 'Plus or minus')]
    for i, (lab, v, f, n) in enumerate(rows):
        r = 6 + i; wi['B%d' % r] = lab; wi['B%d' % r].border = BOX; put(wi, 'C%d' % r, v, f, inp=True); wi['D%d' % r] = n; wi['D%d' % r].font = Font(italic=True, color='5D6B67')
    dv(wi, 'decimal', 'C6', operator='greaterThanOrEqual', formula1='1', error='Multiplier must be at least 1'); dv(wi, 'decimal', 'C7', operator='greaterThan', formula1='0', error='Enter a number above 0')
    dv(wi, 'decimal', 'C10', operator='between', formula1='0', formula2='0.5', error='Enter 0% to 50%')
    wp = wb.create_sheet('Plan'); banner(wp, 'Plan', '12-month plan (retail values). Yellow = yours (EXAMPLE numbers).')
    for col, w in zip('BCDEFGHIJ', (12, 14, 12, 14, 16, 12, 16, 18, 18)): wp.column_dimensions[col].width = w
    head(wp, 5, ['Month', 'Planned net sales', 'Planned markdown % of sales', 'Markdown amount', 'Beginning stock (retail)', 'Weeks of cover at month end', 'Planned month-end stock', 'Planned purchases (retail)', 'Planned purchases (cost)'])
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    sales = [900000, 850000, 1100000, 1500000, 1300000, 1000000, 950000, 1100000, 1250000, 1400000, 1800000, 2100000]
    md = [0.20, 0.25, 0.15, 0.10, 0.12, 0.20, 0.25, 0.15, 0.10, 0.12, 0.20, 0.30]
    for i in range(12):
        r = 6 + i
        put(wp, 'B%d' % r, months[i], inp=True); put(wp, 'C%d' % r, sales[i], RS, inp=True); put(wp, 'D%d' % r, md[i], PCT, inp=True)
        put(wp, 'E%d' % r, '=C%d*D%d' % (r, r), RS)
        put(wp, 'F%d' % r, '=Inputs!$C$8' if i == 0 else '=H%d' % (r - 1), RS)
        put(wp, 'G%d' % r, 10, NUM, inp=True)
        nxt = 'C%d' % (r + 1) if i < 11 else 'Inputs!$C$9'
        put(wp, 'H%d' % r, '=%s/Inputs!$C$7*G%d' % (nxt, r), RS)
        put(wp, 'I%d' % r, '=C%d+E%d+H%d-F%d' % (r, r, r, r), RS)
        put(wp, 'J%d' % r, '=I%d/Inputs!$C$6' % r, RS)
    wp['B18'] = 'Total'; wp['B18'].font = Font(bold=True)
    for col in 'CEIJ': put(wp, '%s18' % col, '=SUM(%s6:%s17)' % (col, col), RS, bold=True)
    dv(wp, 'decimal', 'C6:C17', operator='greaterThanOrEqual', formula1='0', error='Enter 0 or more'); dv(wp, 'decimal', 'D6:D17', operator='between', formula1='0', formula2='0.9', error='Enter 0% to 90%')
    dv(wp, 'decimal', 'G6:G17', operator='between', formula1='0', formula2='52', error='Enter weeks between 0 and 52')
    wp.conditional_formatting.add('I6:I17', CellIsRule(operator='lessThan', formula=['0'], fill=RED))
    wl = wb.create_sheet('PO log'); banner(wl, 'PO log', 'Every purchase order. Yellow = yours (EXAMPLE rows). Retail value = cost x markup multiplier.')
    for col, w in zip('BCDEFGH', (22, 14, 14, 12, 14, 16, 26)): wl.column_dimensions[col].width = w
    head(wl, 5, ['Supplier', 'PO date', 'Delivery month', 'Status', 'Cost', 'Retail value', 'Note'])
    pos = [('Supplier A', D(2026, 11, 20), 'Jan', 'Received', 180000), ('Supplier B', D(2026, 11, 28), 'Jan', 'Received', 210000), ('Supplier D', D(2026, 12, 2), 'Jan', 'On order', 100000), ('Supplier A', D(2026, 12, 5), 'Feb', 'Received', 160000),
           ('Supplier C', D(2026, 12, 10), 'Feb', 'On order', 170000), ('Supplier B', D(2026, 12, 15), 'Mar', 'On order', 240000), ('Supplier D', D(2026, 12, 18), 'Mar', 'On order', 150000),
           ('Supplier A', D(2026, 12, 20), 'Apr', 'On order', 300000), ('Supplier C', D(2026, 12, 22), 'Apr', 'On order', 220000), ('Supplier B', D(2026, 12, 28), 'May', 'On order', 260000)]
    for i in range(40):
        r = 6 + i; p = pos[i] if i < len(pos) else (None,) * 5
        put(wl, 'B%d' % r, p[0], inp=True); put(wl, 'C%d' % r, p[1], DATE, inp=True); put(wl, 'D%d' % r, p[2], inp=True); put(wl, 'E%d' % r, p[3], inp=True); put(wl, 'F%d' % r, p[4], RS, inp=True)
        put(wl, 'G%d' % r, '=IF(F%d="","",F%d*Inputs!$C$6)' % (r, r), RS); put(wl, 'H%d' % r, None, inp=True)
    dv(wl, 'list', 'D6:D45', formula1='=Plan!$B$6:$B$17'); dv(wl, 'list', 'E6:E45', formula1='"Received,On order,Cancelled"')
    wo = wb.create_sheet('OTB'); banner(wo, 'OTB', 'Open-to-buy by month (retail). Negative = over-committed.')
    for col, w in zip('BCDEFGHI', (12, 18, 16, 16, 16, 18, 18, 18)): wo.column_dimensions[col].width = w
    head(wo, 5, ['Month', 'Planned purchases (retail)', 'POs received (retail)', 'POs on order (retail)', 'Open-to-buy (retail)', 'Status', 'Cumulative OTB', 'Open-to-buy (cost)'])
    for i in range(12):
        r = 6 + i
        put(wo, 'B%d' % r, '=Plan!B%d' % r); put(wo, 'C%d' % r, '=Plan!I%d' % r, RS)
        put(wo, 'D%d' % r, '=SUMIFS(\'PO log\'!$G$6:$G$45,\'PO log\'!$D$6:$D$45,B%d,\'PO log\'!$E$6:$E$45,"Received")' % r, RS)
        put(wo, 'E%d' % r, '=SUMIFS(\'PO log\'!$G$6:$G$45,\'PO log\'!$D$6:$D$45,B%d,\'PO log\'!$E$6:$E$45,"On order")' % r, RS)
        put(wo, 'F%d' % r, '=C%d-D%d-E%d' % (r, r, r), RS)
        put(wo, 'G%d' % r, '=IF(F%d<0,"OVER-COMMITTED",IF(F%d<C%d*0.1,"LOW","OK"))' % (r, r, r))
        put(wo, 'H%d' % r, ('=F%d' % r) if i == 0 else '=H%d+F%d' % (r - 1, r), RS)
        put(wo, 'I%d' % r, '=F%d/Inputs!$C$6' % r, RS)
    wo.conditional_formatting.add('F6:G17', FormulaRule(formula=['$F6<0'], fill=RED, font=Font(color='B3261E', bold=True)))
    wa = wb.create_sheet('Actuals'); banner(wa, 'Actuals', 'Type real month-end stock at retail (yellow). Blank months are skipped.')
    for col, w in zip('BCDEFG', (12, 18, 18, 14, 12, 12)): wa.column_dimensions[col].width = w
    head(wa, 5, ['Month', 'Planned month-end stock', 'Actual month-end stock', 'Variance', 'Variance %', 'Check'])
    act = [2010000, 2150000, None]
    for i in range(12):
        r = 6 + i
        put(wa, 'B%d' % r, '=Plan!B%d' % r); put(wa, 'C%d' % r, '=Plan!H%d' % r, RS); put(wa, 'D%d' % r, act[i] if i < 3 else None, RS, inp=True)
        put(wa, 'E%d' % r, '=IF(D%d="","",D%d-C%d)' % (r, r, r), RS); put(wa, 'F%d' % r, '=IF(D%d="","",E%d/C%d)' % (r, r, r), PCT)
        put(wa, 'G%d' % r, '=IF(D%d="","",IF(ABS(F%d)<=Inputs!$C$10,"OK","CHECK"))' % (r, r))
    wa.conditional_formatting.add('G6:G17', FormulaRule(formula=['$G6="CHECK"'], fill=RED, font=Font(color='B3261E', bold=True)))
    wm = wb.create_sheet('Margin'); banner(wm, 'Margin', 'Markup, margin after markdowns and GMROI for the plan.')
    wm.column_dimensions['B'].width = 50; wm.column_dimensions['C'].width = 18; wm.column_dimensions['D'].width = 50
    mr = [('Initial markup % (retail - cost) / retail', '=1-1/Inputs!C6', PCT, 'From your multiplier'),
          ('Planned markdown % of sales (yearly)', '=IF(Plan!C18=0,0,Plan!E18/Plan!C18)', PCT, 'Total markdown / total sales'),
          ('Maintained margin % after markdowns', '=1-(1-C6)/(1-C7)', PCT, '1 - cost share / (1 - markdown %)'),
          ('Planned gross margin for the year', '=Plan!C18*C8', RS, 'Planned sales x maintained margin'),
          ('Average planned inventory at cost', '=AVERAGE(Plan!F6:F17,Plan!H6:H17)*(1-C6)', RS, 'Average of beginning and end stock x cost share'),
          ('GMROI (gross margin per Rs of inventory at cost)', '=IF(C10=0,0,C9/C10)', '0.00', 'Higher is better')]
    for i, (lab, f, fmt, n) in enumerate(mr):
        r = 6 + i; wm['B%d' % r] = lab; wm['B%d' % r].border = BOX; put(wm, 'C%d' % r, f, fmt, bold=(i in (2, 5))); wm['D%d' % r] = n; wm['D%d' % r].font = Font(italic=True, color='5D6B67')
    wb.save(os.path.join(OUT, 'Open-to-Buy-Season-Planner.xlsx'))

cash_planner(); accessory(); otb(); print('built', OUT)
