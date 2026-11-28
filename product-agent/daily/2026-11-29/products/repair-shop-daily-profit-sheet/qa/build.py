import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
from sample import SAMPLE, TYPES
ACC = '2F5F8F'; FONT = 'Arial'
thin = Side(style='thin', color='D1D5DB'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
YEL = PatternFill('solid', fgColor='FFF4C2'); GRY = PatternFill('solid', fgColor='F3F4F6'); HEAD = PatternFill('solid', fgColor=ACC)
def f(**k): return Font(name=FONT, **k)
M = '#,##0.00;[Red]-#,##0.00'; P = '0.0%;[Red]-0.0%'; D = 'mmm d, yyyy'
wb = Workbook(); wb.remove(wb.active)
def title(ws, t, sub): ws['B2'] = t; ws['B2'].font = f(bold=True, size=20, color=ACC); ws['B3'] = sub; ws['B3'].font = f(italic=True, size=10, color='6B7280')
def hdr(ws, row, col, labels, h=44):
    for i, t in enumerate(labels):
        c = ws.cell(row, col + i, t); c.font = f(bold=True, color='FFFFFF', size=10); c.fill = HEAD; c.border = BOX; c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    ws.row_dimensions[row].height = h
def inp(c, fmt='General'): c.fill = YEL; c.border = BOX; c.font = f(size=10); c.number_format = fmt
def calc(c, fmt='General', bold=False): c.fill = GRY; c.border = BOX; c.font = f(size=10, bold=bold); c.number_format = fmt
st = wb.create_sheet('Start Here'); st.sheet_view.showGridLines = False; st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 110
title(st, 'Repair Shop Daily Profit Sheet', 'Which repairs actually pay? Profit, margin and return rate per ticket and per repair type.')
blocks = [('What this is', ['A profit log for phone, computer and device repair counters. Log each ticket (repair type, price, parts cost, minutes spent, whether it came back). The sheet shows profit and margin per ticket, the return rate and profit per hour by repair type, the best and worst repair types, and a daily and weekly summary.']),
 ('How to use it', ['1. Settings: enter your labour cost per hour, shop overhead per ticket, payment fee %, the cost of handling a return, your target margin and the minimum tickets before a repair type is ranked. Edit the list of repair types (up to 10).', '2. Tickets: one row per repair (up to 200). Enter date, ticket number, repair type, price charged, parts cost, minutes and whether the repair came back (Yes/No).', '3. Repair Types: profit, margin, profit per labour hour and return rate for each type, with the best and worst type.', '4. Daily and Weekly: type the day and the week-start date you want to review.']),
 ('How it is calculated', ['Labour cost = minutes / 60 x labour cost per hour. Payment fee = price x fee %. Total cost = parts + labour + payment fee + overhead per ticket + return cost (only when Returned is Yes).', 'Profit = price - total cost. Margin = profit / price. Profit per labour hour = profit / (minutes / 60) summed per type. Return rate = returned tickets / tickets.', 'Best and worst types are ranked by average profit per ticket among types with at least the minimum number of tickets.']),
 ('Good to know', ['The sample tickets and all rates are made-up EXAMPLES. Use your real labour cost and overhead. Warranty periods and what counts as a "return" are your own policy: mark Returned = Yes for a repair that came back for the same fault.', 'Not included: income tax, rent beyond your overhead per ticket, stock write-offs, and sales of accessories. A planning tool, not tax, legal or financial advice.', 'Works in Excel 2016+, Excel Online, Google Sheets and LibreOffice. No macros. Any currency.'])]
r = 5
for h, ls in blocks:
    st.cell(r, 2, h).font = f(bold=True, size=13, color=ACC); r += 1
    for l in ls:
        c = st.cell(r, 2, l); c.alignment = Alignment(wrap_text=True, vertical='top'); c.font = f(size=11); st.row_dimensions[r].height = 16 * (1 + len(l) // 105); r += 1
    r += 1
s = wb.create_sheet('Settings'); s.sheet_view.showGridLines = False
for col, w in zip('ABCD', (3, 48, 18, 66)): s.column_dimensions[col].width = w
title(s, 'Settings', 'Yellow = you type here. Sample values are examples; use your own.')
hdr(s, 4, 2, ['Setting', 'Value', 'Note'], 22)
rows = [('Labour cost per hour', 18, 'Technician wage plus payroll costs per hour. Example value', M), ('Overhead per ticket', 4, 'Rent, utilities, software and admin spread over tickets. Example value', M), ('Payment fee %', 0.029, 'Card processing % of price. Check your processor. Example value', '0.0%'), ('Cost of handling a return', 12, 'Extra labour and shipping when a repair comes back. Example value', M), ('Target margin', 0.4, 'Profit as % of price you aim for. Example value', '0%'), ('Minimum tickets before a type is ranked', 3, 'Types with fewer tickets are not ranked best/worst', '0'), ('Daily summary: day', dt.date(2026, 11, 24), 'Type the day to review', D), ('Weekly summary: week starting (Monday)', dt.date(2026, 11, 23), 'Type the Monday of the week to review', D)]
for i, (lab, v, note, fm) in enumerate(rows):
    r = 5 + i; s.cell(r, 2, lab).border = BOX; s.cell(r, 2).font = f(size=11); c = s.cell(r, 3, v); inp(c, fm); c.font = f(bold=True, size=11); n = s.cell(r, 4, note); n.font = f(size=10, color='6B7280'); n.border = BOX
hdr(s, 15, 2, ['Repair types (edit, up to 10)'], 22)
for i in range(10): inp(s.cell(16 + i, 2, TYPES[i] if i < len(TYPES) else None), '@')
dvn = DataValidation(type='decimal', operator='greaterThanOrEqual', formula1='0', showErrorMessage=True, error='Enter a number, zero or more.'); s.add_data_validation(dvn); dvn.add('C5:C10')
t = wb.create_sheet('Tickets'); t.sheet_view.showGridLines = False; t.column_dimensions['A'].width = 3
for col, w in zip('BCDEFGHIJKLMNOPQ', (13, 10, 20, 10, 10, 9, 10, 11, 11, 11, 11, 12, 11, 12, 12, 9)): t.column_dimensions[col].width = w
title(t, 'Tickets', 'One row per repair (up to 200). Yellow = input, grey = formulas.')
hdr(t, 5, 2, ['Date', 'Ticket', 'Repair type', 'Price', 'Parts cost', 'Minutes', 'Returned?', 'Labour cost', 'Payment fee', 'Return cost', 'Total cost', 'Profit', 'Margin', 'Status', 'Week starting', 'Counted'], 40)
for i in range(200):
    r = 6 + i
    for k in range(7):
        v = SAMPLE[i][k] if i < len(SAMPLE) else None
        inp(t.cell(r, 2 + k, v), D if k == 0 else ('@' if k in (1, 2, 6) else (M if k in (3, 4) else '0')))
    ok = 'AND(N($E%d)>0,$D%d<>"")' % (r, r)
    fm = {'I': '=IF($Q%d=1,$G%d/60*Settings!$C$5,"")' % (r, r), 'J': '=IF($Q%d=1,$E%d*Settings!$C$7,"")' % (r, r), 'K': '=IF($Q%d=1,IF($H%d="Yes",Settings!$C$8,0),"")' % (r, r),
          'L': '=IF($Q%d=1,N($F%d)+I%d+J%d+K%d+Settings!$C$6,"")' % (r, r, r, r, r), 'M': '=IF($Q%d=1,$E%d-L%d,"")' % (r, r, r), 'N': '=IF($Q%d=1,M%d/$E%d,"")' % (r, r, r),
          'O': '=IF($Q%d=1,IF(M%d<0,"Loss",IF(N%d<Settings!$C$9,"Below target","OK")),"")' % (r, r, r), 'P': '=IF($B%d="","",$B%d-WEEKDAY($B%d,2)+1)' % (r, r, r), 'Q': '=IF(AND(N($E%d)>0,$B%d<>"",$D%d<>""),1,0)' % (r, r, r)}
    for col, fo in fm.items():
        c = t['%s%d' % (col, r)]; c.value = fo; calc(c, D if col == 'P' else ('0' if col == 'Q' else (P if col == 'N' else (M if col != 'O' else 'General'))), bold=(col in 'MNO'))
t.conditional_formatting.add('O6:O205', CellIsRule(operator='equal', formula=['"Loss"'], fill=PatternFill('solid', bgColor='F8C9C4', fgColor='F8C9C4')))
t.conditional_formatting.add('O6:O205', CellIsRule(operator='equal', formula=['"Below target"'], fill=PatternFill('solid', bgColor='FDE9B8', fgColor='FDE9B8')))
t.conditional_formatting.add('O6:O205', CellIsRule(operator='equal', formula=['"OK"'], fill=PatternFill('solid', bgColor='CDEBD6', fgColor='CDEBD6')))
dvt = DataValidation(type='list', formula1='=Settings!$B$16:$B$25', allow_blank=True); dvy = DataValidation(type='list', formula1='"Yes,No"', allow_blank=True); dvx = DataValidation(type='decimal', operator='greaterThanOrEqual', formula1='0', showErrorMessage=True, error='Enter a number, zero or more.')
for x, rg in ((dvt, 'D6:D205'), (dvy, 'H6:H205'), (dvx, 'E6:G205')): t.add_data_validation(x); x.add(rg)
T_ = lambda col: 'Tickets!$%s$6:$%s$205' % (col, col)
a = wb.create_sheet('Repair Types'); a.sheet_view.showGridLines = False; a.column_dimensions['A'].width = 3; a.column_dimensions['B'].width = 26
for col in 'CDEFGHIJKLMN': a.column_dimensions[col].width = 14
title(a, 'Repair types', 'Which repairs pay? All formulas. Ranked by average profit per ticket among types with enough tickets.')
hdr(a, 5, 2, ['Repair type', 'Tickets', 'Revenue', 'Parts', 'Labour', 'Total profit', 'Margin', 'Average profit per ticket', 'Profit per labour hour', 'Returns', 'Return rate', 'Ranked average (for best/worst)', 'Ranked return rate'], 46)
for i in range(10):
    r = 6 + i; c = a.cell(r, 2, '=IF(Settings!B%d="","",Settings!B%d)' % (16 + i, 16 + i)); calc(c, 'General', True); crit = '%s,$B%d,%s,1' % (T_('D'), r, T_('Q'))
    fm = {'C': '=IF($B%d="","",COUNTIFS(%s))' % (r, crit), 'D': '=IF($B%d="","",SUMIFS(%s,%s))' % (r, T_('E'), crit), 'E': '=IF($B%d="","",SUMIFS(%s,%s))' % (r, T_('F'), crit), 'F': '=IF($B%d="","",SUMIFS(%s,%s))' % (r, T_('I'), crit),
          'G': '=IF($B%d="","",SUMIFS(%s,%s))' % (r, T_('M'), crit), 'H': '=IF($B%d="","",IF(D%d>0,G%d/D%d,0))' % (r, r, r, r), 'I': '=IF($B%d="","",IF(C%d>0,G%d/C%d,0))' % (r, r, r, r),
          'J': '=IF($B%d="","",IF(SUMIFS(%s,%s)>0,G%d/(SUMIFS(%s,%s)/60),"n/a"))' % (r, T_('G'), crit, r, T_('G'), crit), 'K': '=IF($B%d="","",COUNTIFS(%s,%s,"Yes"))' % (r, '%s,$B%d,%s,1' % (T_('D'), r, T_('Q')), T_('H')),
          'L': '=IF($B%d="","",IF(C%d>0,K%d/C%d,0))' % (r, r, r, r), 'M': '=IF($B%d="","",IF(C%d>=Settings!$C$10,I%d,""))' % (r, r, r), 'N': '=IF($B%d="","",IF(C%d>=Settings!$C$10,L%d,""))' % (r, r, r)}
    for col, fo in fm.items(): cell = a['%s%d' % (col, r)]; cell.value = fo; calc(cell, '0' if col in 'CK' else (P if col in 'HLN' else M))
for r_, lab, fo in ((17, 'Best repair type (highest average profit per ticket)', '=IF(COUNT(M6:M15)=0,"Not enough tickets yet",INDEX(B6:B15,MATCH(MAX(M6:M15),M6:M15,0)))'), (18, 'Worst repair type (lowest average profit per ticket)', '=IF(COUNT(M6:M15)=0,"Not enough tickets yet",INDEX(B6:B15,MATCH(MIN(M6:M15),M6:M15,0)))'), (19, 'Highest return rate (types with enough tickets)', '=IF(COUNT(N6:N15)=0,"Not enough tickets yet",INDEX(B6:B15,MATCH(MAX(N6:N15),N6:N15,0)))')):
    a.cell(r_, 2, lab).font = f(bold=True, size=10); a.cell(r_, 2).border = BOX; c = a.cell(r_, 5, fo); calc(c, 'General', True); a.merge_cells(start_row=r_, start_column=5, end_row=r_, end_column=6)
a.column_dimensions['B'].width = 46
ch = BarChart(); ch.type = 'col'; ch.title = 'Average profit per ticket by repair type'; ch.height = 8; ch.width = 20; ch.legend = None
ch.add_data(Reference(a, min_col=9, min_row=5, max_row=15), titles_from_data=True); ch.set_categories(Reference(a, min_col=2, min_row=6, max_row=15)); a.add_chart(ch, 'B22')
# Daily & Weekly
w = wb.create_sheet('Daily and Weekly'); w.sheet_view.showGridLines = False; w.column_dimensions['A'].width = 3; w.column_dimensions['B'].width = 40
for col in 'CDEFGH': w.column_dimensions[col].width = 15
title(w, 'Daily and weekly summary', 'Change the day and week-start in Settings. All formulas.')
hdr(w, 5, 2, ['Measure', 'Day', 'Week'], 24)
def agg(kind, key):  # kind: sum column letter or count
    return key
rowsd = [('Date / week starting', '=Settings!C11', '=Settings!C12', D), ('Tickets', '=COUNTIFS(%s,Settings!$C$11,%s,1)' % (T_('B'), T_('Q')), '=COUNTIFS(%s,Settings!$C$12,%s,1)' % (T_('P'), T_('Q')), '0'),
         ('Revenue', '=SUMIFS(%s,%s,Settings!$C$11,%s,1)' % (T_('E'), T_('B'), T_('Q')), '=SUMIFS(%s,%s,Settings!$C$12,%s,1)' % (T_('E'), T_('P'), T_('Q')), M),
         ('Total cost', '=SUMIFS(%s,%s,Settings!$C$11,%s,1)' % (T_('L'), T_('B'), T_('Q')), '=SUMIFS(%s,%s,Settings!$C$12,%s,1)' % (T_('L'), T_('P'), T_('Q')), M),
         ('Profit', '=C8-C9', '=D8-D9', M), ('Margin', '=IF(C8>0,C10/C8,0)', '=IF(D8>0,D10/D8,0)', P),
         ('Returns', '=COUNTIFS(%s,Settings!$C$11,%s,1,%s,"Yes")' % (T_('B'), T_('Q'), T_('H')), '=COUNTIFS(%s,Settings!$C$12,%s,1,%s,"Yes")' % (T_('P'), T_('Q'), T_('H')), '0'),
         ('Average profit per ticket', '=IF(C7>0,C10/C7,0)', '=IF(D7>0,D10/D7,0)', M)]
for i, (lab, f1, f2, fm_) in enumerate(rowsd):
    r = 6 + i; w.cell(r, 2, lab).border = BOX; w.cell(r, 2).font = f(size=11); calc(w.cell(r, 3, f1), fm_, True); calc(w.cell(r, 4, f2), fm_, True)
hdr(w, 16, 2, ['Day of the selected week', 'Date', 'Tickets', 'Revenue', 'Profit'], 30)
for i, nm in enumerate(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']):
    r = 17 + i; w.cell(r, 2, nm).border = BOX; w.cell(r, 2).font = f(bold=True, size=10); calc(w.cell(r, 3, '=Settings!$C$12+%d' % i), D)
    calc(w.cell(r, 4, '=COUNTIFS(%s,C%d,%s,1)' % (T_('B'), r, T_('Q'))), '0'); calc(w.cell(r, 5, '=SUMIFS(%s,%s,C%d,%s,1)' % (T_('E'), T_('B'), r, T_('Q'))), M); calc(w.cell(r, 6, '=SUMIFS(%s,%s,C%d,%s,1)' % (T_('M'), T_('B'), r, T_('Q'))), M)
sn = wb.create_sheet('Sources and Notes'); sn.sheet_view.showGridLines = False; sn.column_dimensions['A'].width = 3; sn.column_dimensions['B'].width = 120
sn['B2'] = 'Sources and notes'; sn['B2'].font = f(bold=True, size=20, color=ACC)
lines = ['Context: IBISWorld lists US cell phone repair at roughly 1,400 businesses and about $4.2bn revenue in 2025 with a flat-to-declining outlook as phones become more durable. Repair shop software (RepairShopr, RepairDesk, RepairHQ and others) is priced monthly. Background only; none of it is used as a default.',
 'Every ticket, price, rate and date in the sample is an EXAMPLE generated for the demonstration. Replace them with your own figures.',
 'Real shop policies differ on warranties (commonly 30 to 90 days), diagnostic fees and what counts as a return. Decide your own definition and use it consistently.',
 'Formulas are listed on the Start Here sheet. Planning tool only; not tax, legal or financial advice.']
r = 4
for l in lines:
    x = sn.cell(r, 2, l); x.alignment = Alignment(wrap_text=True, vertical='top'); x.font = f(size=11); sn.row_dimensions[r].height = 16 * (1 + len(l) // 110); r += 1
for ws_ in wb.worksheets:
    ws_.sheet_properties.tabColor = ACC; ws_.page_setup.orientation = 'landscape'; ws_.page_setup.fitToWidth = 1; ws_.page_setup.fitToHeight = 0; ws_.sheet_properties.pageSetUpPr.fitToPage = True
wb.save('Repair-Shop-Daily-Profit-Sheet.xlsx'); print('saved')
