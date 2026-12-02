# python3 d20261203_crop_backplanner.py <out.xlsx>   builds the Crop Back-Planner Sheet (live formulas, openpyxl)
import sys, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
out = sys.argv[1]
G = '166534'; wb = Workbook()
H = Font(bold=True, color='FFFFFF'); HF = PatternFill('solid', fgColor=G); INP = PatternFill('solid', fgColor='FEF9C3'); thin = Side(style='thin', color='D1D5DB'); BD = Border(left=thin, right=thin, top=thin, bottom=thin)
def hdr(ws, row, labels):
    for i, t in enumerate(labels, 1):
        c = ws.cell(row, i, t); c.font = H; c.fill = HF; c.alignment = Alignment(wrap_text=True, vertical='center', horizontal='center'); c.border = BD
# ---- README
r = wb.active; r.title = 'README'
lines = ['Crop Back-Planner Sheet', '',
 'What it does: pick the week you want to SELL each crop and the sheet works backwards to the pot-up week and the sowing/sticking week, then adds up the bench space used each week and flags weeks where you run out of space.', '',
 'How to use',
 '1. Settings: set the first week you want to plan from (any date, it snaps to Monday) and your total bench capacity per week in your own space unit (sq ft, trays, bench metres: your choice, use the same unit everywhere).',
 '2. Crops: edit the yellow cells. Qty to sell, sale date (any day in the sale week), weeks of propagation, weeks of finishing, loss % and space per plant for each stage. Rows 5 to 24 (20 crops). Leave unused rows empty.',
 '3. Look at the grey columns: start qty (allows for losses), sale week, pot-up week, sow/stick week.',
 '4. Space: one row per week for 52 weeks. Red OVER means that week needs more space than your capacity. Move the sale date of a crop or change its durations until the weeks are green.',
 '5. Calendar: month by month markers SOW, POT and SELL for each crop. Print it for the propagation bench.', '',
 'Rules used (so you can check the maths)',
 '- Weeks start on Monday. A crop sits in propagation from its sow/stick week up to (not including) its pot-up week, then in finishing up to (not including) its sale week.',
 '- Start qty = qty to sell / (1 - loss %), rounded up. All losses are assumed to happen in propagation, so finishing space uses qty to sell.',
 '- Space needed = plants x space per plant for that stage.', '',
 'Honest notes',
 '- The 4 sample crops, durations, losses and space figures are ILLUSTRATIVE only. They are not growing advice. Replace them with your own records.',
 '- No horticultural claims are made. The sheet only does date and space arithmetic on the numbers you type.',
 '- Tested by recalculating in LibreOffice and comparing with an independent calculation. Not opened in every version of Excel or Google Sheets.']
for i, t in enumerate(lines, 1):
    c = r.cell(i, 1, t); c.alignment = Alignment(wrap_text=True, vertical='top')
r['A1'].font = Font(bold=True, size=16, color=G); r.column_dimensions['A'].width = 110
for i in (5, 12, 17): r.cell(i, 1).font = Font(bold=True)
# ---- Settings
s = wb.create_sheet('Settings'); s['A1'] = 'Settings'; s['A1'].font = Font(bold=True, size=14, color=G)
s['A3'] = 'Plan from (any date)'; s['B3'] = dt.date(2026, 10, 5); s['B3'].number_format = 'yyyy-mm-dd'
s['A4'] = 'First planning week (Monday)'; s['B4'] = '=B3-WEEKDAY(B3,2)+1'; s['B4'].number_format = 'yyyy-mm-dd'
s['A5'] = 'Bench capacity per week (space units)'; s['B5'] = 600
s['A7'] = 'Yellow = you edit. Space unit is your choice (sq ft, trays, bench metres); use it consistently.'
for c in ('B3', 'B5'): s[c].fill = INP
s.column_dimensions['A'].width = 42; s.column_dimensions['B'].width = 16
# ---- Crops
c = wb.create_sheet('Crops'); c['A1'] = 'Crops: edit the yellow cells'; c['A1'].font = Font(bold=True, size=14, color=G)
c['A2'] = 'Sample rows are illustrative (not growing advice). Replace with your own numbers. Leave unused rows empty.'
hdr(c, 4, ['Crop', 'Qty to sell', 'Sale date (any day in sale week)', 'Propagation weeks', 'Finishing weeks', 'Loss % in propagation', 'Space per plant: propagation', 'Space per plant: finishing', 'Start qty (incl. losses)', 'Sale week (Monday)', 'Pot-up week (Monday)', 'Sow / stick week (Monday)', 'Peak space need'])
c.row_dimensions[4].height = 48
S = [('Sample crop A (illustrative)', 200, dt.date(2027, 1, 13), 6, 14, 10, 0.25, 1.0),
     ('Sample crop B (illustrative)', 150, dt.date(2027, 3, 24), 8, 12, 5, 0.25, 1.5),
     ('Sample crop C (illustrative)', 300, dt.date(2027, 4, 14), 5, 9, 15, 0.2, 0.8),
     ('Sample crop D (illustrative)', 120, dt.date(2027, 5, 5), 10, 16, 8, 0.3, 2.0)]
for i in range(20):
    rr = 5 + i
    if i < len(S):
        for j, v in enumerate(S[i], 1): c.cell(rr, j, v)
    for j in range(1, 9): c.cell(rr, j).fill = INP; c.cell(rr, j).border = BD
    c.cell(rr, 3).number_format = 'yyyy-mm-dd'
    c.cell(rr, 9, f'=IF(OR($A{rr}="",$B{rr}=""),0,ROUNDUP($B{rr}/(1-$F{rr}/100),0))')
    c.cell(rr, 10, f'=IF($C{rr}="",0,$C{rr}-WEEKDAY($C{rr},2)+1)')
    c.cell(rr, 11, f'=IF($C{rr}="",0,$J{rr}-7*$E{rr})')
    c.cell(rr, 12, f'=IF($C{rr}="",0,$K{rr}-7*$D{rr})')
    c.cell(rr, 13, f'=IF($I{rr}=0,0,MAX($I{rr}*$G{rr},$B{rr}*$H{rr}))')
    for j in (10, 11, 12): c.cell(rr, j).number_format = 'yyyy-mm-dd;;'
    c.cell(rr, 9).number_format = '0;;'; c.cell(rr, 13).number_format = '0.0;;'
    for j in range(9, 14): c.cell(rr, j).fill = PatternFill('solid', fgColor='F3F4F6'); c.cell(rr, j).border = BD
for col, w in zip('ABCDEFGHIJKLM', [30, 10, 16, 12, 12, 12, 14, 14, 12, 14, 14, 16, 12]): c.column_dimensions[col].width = w
dv = DataValidation(type='decimal', operator='between', formula1='0', formula2='95', allow_blank=True, showErrorMessage=True, error='Loss % must be 0 to 95'); c.add_data_validation(dv); dv.add('F5:F24')
dv2 = DataValidation(type='whole', operator='between', formula1='0', formula2='104', allow_blank=True, showErrorMessage=True, error='Weeks must be 0 to 104'); c.add_data_validation(dv2); dv2.add('D5:E24')
c.freeze_panes = 'B5'
# ---- Space
sp = wb.create_sheet('Space'); sp['A1'] = 'Weekly bench space (52 weeks from Settings)'; sp['A1'].font = Font(bold=True, size=14, color=G)
hdr(sp, 3, ['Week starting (Mon)', 'ISO week', 'Propagation space', 'Finishing space', 'Total used', 'Capacity', 'Free', 'Status'])
sp.row_dimensions[3].height = 32
for i in range(52):
    rr = 4 + i
    sp.cell(rr, 1, '=Settings!$B$4' if i == 0 else f'=A{rr-1}+7').number_format = 'yyyy-mm-dd'
    sp.cell(rr, 2, f'=WEEKNUM(A{rr},21)')
    sp.cell(rr, 3, f'=SUMPRODUCT((Crops!$L$5:$L$24<=A{rr})*(A{rr}<Crops!$K$5:$K$24)*Crops!$I$5:$I$24*Crops!$G$5:$G$24)')
    sp.cell(rr, 4, f'=SUMPRODUCT((Crops!$K$5:$K$24<=A{rr})*(A{rr}<Crops!$J$5:$J$24)*Crops!$B$5:$B$24*Crops!$H$5:$H$24)')
    sp.cell(rr, 5, f'=C{rr}+D{rr}'); sp.cell(rr, 6, '=Settings!$B$5'); sp.cell(rr, 7, f'=F{rr}-E{rr}')
    sp.cell(rr, 8, f'=IF(E{rr}>F{rr},"OVER","ok")')
    for j in range(3, 8): sp.cell(rr, j).number_format = '0.0'
    for j in range(1, 9): sp.cell(rr, j).border = BD
sp['J3'] = 'Weeks over capacity'; sp['J3'].font = Font(bold=True); sp['K3'] = '=COUNTIF(H4:H55,"OVER")'
sp['J4'] = 'Peak weekly use'; sp['J4'].font = Font(bold=True); sp['K4'] = '=MAX(E4:E55)'; sp['K4'].number_format = '0.0'
sp['J5'] = 'First OVER week'; sp['J5'].font = Font(bold=True); sp['K5'] = '=IFERROR(INDEX(A4:A55,MATCH("OVER",H4:H55,0)),"none")'; sp['K5'].number_format = 'yyyy-mm-dd'
red = PatternFill('solid', bgColor='FECACA', fgColor='FECACA'); grn = PatternFill('solid', bgColor='DCFCE7', fgColor='DCFCE7')
sp.conditional_formatting.add('A4:H55', FormulaRule(formula=['$H4="OVER"'], fill=red, font=Font(color='991B1B', bold=True)))
sp.conditional_formatting.add('H4:H55', CellIsRule(operator='equal', formula=['"ok"'], fill=grn))
for col, w in zip('ABCDEFGHIJK', [16, 9, 14, 14, 12, 11, 10, 9, 3, 22, 14]): sp.column_dimensions[col].width = w
sp.freeze_panes = 'A4'
bar = BarChart(); bar.type = 'col'; bar.grouping = 'stacked'; bar.overlap = 100; bar.title = 'Bench space used per week vs capacity'; bar.y_axis.title = 'Space units'; bar.x_axis.title = 'Week starting'
bar.add_data(Reference(sp, min_col=3, max_col=4, min_row=3, max_row=55), titles_from_data=True); bar.set_categories(Reference(sp, min_col=1, min_row=4, max_row=55))
ln = LineChart(); ln.add_data(Reference(sp, min_col=6, min_row=3, max_row=55), titles_from_data=True)
ln.series[0].graphicalProperties.line.solidFill = 'B91C1C'; ln.series[0].graphicalProperties.line.width = 28000; ln.series[0].smooth = False
bar.series[0].graphicalProperties.solidFill = '86EFAC'; bar.series[1].graphicalProperties.solidFill = '166534'
bar.x_axis.number_format = 'dd mmm'; bar.x_axis.delete = False; bar.y_axis.delete = False; bar.height = 9; bar.width = 24
bar += ln; sp.add_chart(bar, 'J8')
# ---- Calendar
cal = wb.create_sheet('Calendar'); cal['A1'] = 'Calendar: SOW / POT / SELL by month'; cal['A1'].font = Font(bold=True, size=14, color=G)
hdr(cal, 3, ['Crop'] + [''] * 12)
for k in range(12):
    col = 2 + k; L = cal.cell(3, col); L.value = f'=EDATE(DATE(YEAR(Settings!$B$4),MONTH(Settings!$B$4),1),{k})'; L.number_format = 'mmm yyyy'
for i in range(20):
    rr = 4 + i; cr = 5 + i
    cal.cell(rr, 1, f'=IF(Crops!$A{cr}="","",Crops!$A{cr})')
    for k in range(12):
        col = 2 + k; m = f'{cal.cell(3, col).coordinate.replace("3", "$3")}'
        mc = cal.cell(3, col).coordinate[0] + '$3'
        def mk(src, word): return f'IF(AND(Crops!${src}{cr}>={mc},Crops!${src}{cr}<EDATE({mc},1)),"{word} ","")'
        cal.cell(rr, col, f'=IF(Crops!$C{cr}="","",TRIM({mk("L","SOW")}&{mk("K","POT")}&{mk("J","SELL")}))')
        cal.cell(rr, col).alignment = Alignment(horizontal='center', wrap_text=True)
    for j in range(1, 14): cal.cell(rr, j).border = BD
cal.conditional_formatting.add('B4:M23', FormulaRule(formula=['ISNUMBER(SEARCH("SELL",B4))'], fill=PatternFill('solid', bgColor='BBF7D0', fgColor='BBF7D0')))
cal.conditional_formatting.add('B4:M23', FormulaRule(formula=['OR(ISNUMBER(SEARCH("SOW",B4)),ISNUMBER(SEARCH("POT",B4)))'], fill=PatternFill('solid', bgColor='FEF3C7', fgColor='FEF3C7')))
cal.column_dimensions['A'].width = 30
for k in range(12): cal.column_dimensions[cal.cell(3, 2 + k).column_letter].width = 13
cal.page_setup.orientation = 'landscape'; cal.page_setup.fitToWidth = 1; cal.sheet_properties.pageSetUpPr.fitToPage = True; cal.page_setup.fitToHeight = 0
wb.move_sheet('Settings', offset=0)
wb.save(out)
