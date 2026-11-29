from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
ACC = '2F7D6B'; FONT = 'Arial'
thin = Side(style='thin', color='D1D5DB'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
YEL = PatternFill('solid', fgColor='FFF4C2'); GRY = PatternFill('solid', fgColor='F3F4F6'); HEAD = PatternFill('solid', fgColor=ACC)
def f(**k): return Font(name=FONT, **k)
M = '#,##0.00;[Red]-#,##0.00'; P = '0.0%;[Red]-0.0%'
wb = Workbook(); wb.remove(wb.active)
def title(ws, t, sub): ws['B2'] = t; ws['B2'].font = f(bold=True, size=20, color=ACC); ws['B3'] = sub; ws['B3'].font = f(italic=True, size=10, color='6B7280')
def hdr(ws, row, col, labels, h=40):
    for i, t in enumerate(labels):
        c = ws.cell(row, col + i, t); c.font = f(bold=True, color='FFFFFF', size=10); c.fill = HEAD; c.border = BOX; c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    ws.row_dimensions[row].height = h
def inp(c, fmt='General'): c.fill = YEL; c.border = BOX; c.font = f(size=11, bold=True); c.number_format = fmt
def calc(c, fmt='General', bold=False): c.fill = GRY; c.border = BOX; c.font = f(size=11, bold=bold); c.number_format = fmt
st = wb.create_sheet('Start Here'); st.sheet_view.showGridLines = False; st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 110
title(st, 'Home Daycare Rate and Income Sheet', 'What your care really costs per child-hour, the weekly rate you need, and what a rate change or an open slot does to your income.')
blocks = [('What this is', ['A planning sheet for home daycare providers. Enter your hours, enrolment, weekly rates and your monthly costs. The sheet shows your cost per child-hour, your yearly income before tax, the weekly rate you would need for the income you want, the number of children you need to break even or hit your target, and two scenario tables: open slots and rate increases.']),
 ('How to use it', ['1. Inputs: fill the yellow cells with your own numbers (the sample numbers are made-up examples).', '2. Results: read your cost per child-hour, yearly income before tax, the weekly rate needed for your target income and the break-even enrolment.', '3. Scenarios: see income for 1 to 12 enrolled children, and the effect of a rate increase (including how many children you could lose and still earn what you earn today). Edit the yellow numbers to test your own cases.']),
 ('How it is calculated', ['Enrolled full-time equivalents (FTE) = full-time children + part-time children x the part-time fraction. Revenue = (full-time children x full-time weekly rate + part-time children x part-time weekly rate) x weeks open x (1 - uncollected %).', 'Costs = fixed monthly costs x 12 + (food + supplies per child per month) x 12 x FTE. Income before tax = revenue - costs. Cost per child-hour = yearly costs / (FTE x hours per day x days per week x weeks open).', 'Weekly rate needed = (yearly costs + target income) / (FTE x weeks open x (1 - uncollected %)), assuming part-time children pay in proportion. Break-even enrolment = fixed yearly costs / (full-time weekly rate x weeks x (1 - uncollected %) - variable cost per child per year).']),
 ('Good to know', ['Income here is profit before income tax. It is not tax advice: home-use deductions, self-employment tax and licensing or subsidy rules are not modelled, and rules differ by country and state; ask an accountant.', 'Every number in the sample is an EXAMPLE. Nothing here is a typical rate or cost. Enter your own costs; if your costs rose, update them and see the rate you now need.', 'Works in Excel 2016+, Excel Online, Google Sheets and LibreOffice. No macros. Any currency.'])]
r = 5
for h, ls in blocks:
    st.cell(r, 2, h).font = f(bold=True, size=13, color=ACC); r += 1
    for l in ls:
        c = st.cell(r, 2, l); c.alignment = Alignment(wrap_text=True, vertical='top'); c.font = f(size=11); st.row_dimensions[r].height = 16 * (1 + len(l) // 105); r += 1
    r += 1
i_ = wb.create_sheet('Inputs'); i_.sheet_view.showGridLines = False
for col, w in zip('ABCD', (3, 54, 16, 66)): i_.column_dimensions[col].width = w
title(i_, 'Inputs', 'Yellow = you type here. Sample values are examples only.')
hdr(i_, 4, 2, ['Your daycare', 'Value', 'Note'], 22)
rows = [(5, 'Licensed capacity (children)', 6, '0', 'The most children you may care for at once'), (6, 'Hours open per day', 10, '0.0', ''), (7, 'Days open per week', 5, '0', ''), (8, 'Weeks open per year', 50, '0', 'After holidays, vacation and closures'),
        (9, 'Full-time children enrolled', 4, '0', ''), (10, 'Part-time children enrolled', 1, '0', ''), (11, 'A part-time child uses this share of a full-time place', 0.5, '0%', 'For example 50%'), (12, 'Full-time weekly rate (per child)', 230, M, 'What you charge now. Example value'), (13, 'Part-time weekly rate (per child)', 120, M, 'What you charge now. Example value'),
        (14, 'Uncollected or unpaid share of revenue', 0.02, '0.0%', 'Late payments, unpaid absences, bad debt. Your own estimate')]
for rr, lab, v, fm, note in rows:
    i_.cell(rr, 2, lab).border = BOX; i_.cell(rr, 2).font = f(size=11); inp(i_.cell(rr, 3, v), fm); n = i_.cell(rr, 4, note); n.font = f(size=10, color='6B7280'); n.border = BOX
hdr(i_, 16, 2, ['Your costs', 'Value', 'Note'], 22)
crow = [(17, 'Insurance (per month)', 90, M, 'Example value'), (18, 'Utilities share for the daycare (per month)', 150, M, 'The part of home utilities you attribute to the daycare'), (19, 'Maintenance and equipment (per month)', 60, M, ''), (20, 'Licensing and training (per month)', 40, M, 'Spread the yearly cost over 12 months'), (21, 'Helper or substitute pay (per month)', 200, M, ''), (22, 'Software and other fixed costs (per month)', 30, M, ''),
        (23, 'Food per child per month', 140, M, 'Variable cost per full-time child'), (24, 'Supplies and activities per child per month', 40, M, 'Variable cost per full-time child'), (25, 'Target yearly income before tax', 36000, M, 'What you want to take home before tax')]
for rr, lab, v, fm, note in crow:
    i_.cell(rr, 2, lab).border = BOX; i_.cell(rr, 2).font = f(size=11); inp(i_.cell(rr, 3, v), fm); n = i_.cell(rr, 4, note); n.font = f(size=10, color='6B7280'); n.border = BOX
dv = DataValidation(type='decimal', operator='greaterThanOrEqual', formula1='0', showErrorMessage=True, error='Enter a number, zero or more.'); i_.add_data_validation(dv); dv.add('C5:C14'); dv.add('C17:C25')
R = wb.create_sheet('Results'); R.sheet_view.showGridLines = False
for col, w in zip('ABCD', (3, 62, 30, 70)): R.column_dimensions[col].width = w
title(R, 'Results', 'All formulas. Reads Inputs.')
hdr(R, 4, 2, ['Measure', 'Value', 'How it is calculated'], 22)
I = lambda c: 'Inputs!$C$%d' % c
items = [
 (5, 'Enrolled full-time equivalents (FTE)', '=%s+%s*%s' % (I(9), I(10), I(11)), '0.00', 'Full-time + part-time x part-time share'),
 (6, 'Child-hours per week at full capacity', '=%s*%s*%s' % (I(5), I(6), I(7)), '#,##0', 'Capacity x hours per day x days per week'),
 (7, 'Enrolled child-hours per year', '=C5*%s*%s*%s' % (I(6), I(7), I(8)), '#,##0', 'FTE x hours x days x weeks'),
 (8, 'Share of capacity filled', '=IF(%s>0,C5/%s,0)' % (I(5), I(5)), '0.0%', 'FTE / licensed capacity'),
 (9, 'Open places (FTE)', '=%s-C5' % I(5), '0.00', 'Capacity - FTE'),
 (10, 'Revenue per year', '=(%s*%s+%s*%s)*%s*(1-%s)' % (I(9), I(12), I(10), I(13), I(8), I(14)), M, '(Full-time x rate + part-time x rate) x weeks x (1 - uncollected %)'),
 (11, 'Fixed costs per year', '=SUM(Inputs!$C$17:$C$22)*12', M, 'Fixed monthly costs x 12'),
 (12, 'Variable costs per year', '=(%s+%s)*12*C5' % (I(23), I(24)), M, '(Food + supplies per child per month) x 12 x FTE'),
 (13, 'Total costs per year', '=C11+C12', M, 'Fixed + variable'),
 (14, 'Income before tax per year', '=C10-C13', M, 'Revenue - costs. Not tax advice'),
 (15, 'Income before tax per month', '=C14/12', M, 'Yearly / 12'),
 (16, 'Cost per child-hour', '=IF(C7>0,C13/C7,"n/a")', M, 'Total costs / enrolled child-hours'),
 (17, 'Revenue per child-hour', '=IF(C7>0,C10/C7,"n/a")', M, 'Revenue / enrolled child-hours'),
 (18, 'Profit per child-hour', '=IF(C7>0,C14/C7,"n/a")', M, 'Income before tax / enrolled child-hours'),
 (19, 'Break-even full-time weekly rate at today\'s enrolment', '=IF(AND(C5>0,%s*(1-%s)>0),C13/(C5*%s*(1-%s)),"n/a")' % (I(8), I(14), I(8), I(14)), M, 'Costs / (FTE x weeks x (1 - uncollected %)); part-time priced in proportion'),
 (20, 'Full-time weekly rate needed for your target income', '=IF(AND(C5>0,%s*(1-%s)>0),(C13+%s)/(C5*%s*(1-%s)),"n/a")' % (I(8), I(14), I(25), I(8), I(14)), M, '(Costs + target income) / (FTE x weeks x (1 - uncollected %))'),
 (21, 'Change needed from your current full-time rate', '=IF(ISNUMBER(C20),C20-%s,"n/a")' % I(12), M, 'Needed rate - current rate (negative = you already charge enough)'),
 (22, 'Variable cost per full-time child per year', '=(%s+%s)*12' % (I(23), I(24)), M, 'Food + supplies x 12'),
 (23, 'Contribution per full-time child per year', '=%s*%s*(1-%s)-C22' % (I(12), I(8), I(14)), M, 'Full-time rate x weeks x (1 - uncollected %) - variable cost'),
 (24, 'Break-even enrolment (FTE) at today\'s rate', '=IF(C23>0,C11/C23,"Rate does not cover variable cost")', '0.00', 'Fixed yearly costs / contribution per child'),
 (25, 'Enrolment (FTE) needed for your target income', '=IF(C23>0,(C11+%s)/C23,"Rate does not cover variable cost")' % I(25), '0.00', '(Fixed costs + target income) / contribution per child'),
 (26, 'Income before tax if every place were filled full-time', '=%s*C23-C11' % I(5), M, 'Capacity x contribution per child - fixed costs'),
 (27, 'Your target', '=IF(C14>=%s,"Target met","Below target by "&TEXT(%s-C14,"#,##0.00"))' % (I(25), I(25)), 'General', 'Income before tax vs target income')]
for rr, lab, fo, fm, note in items:
    R.cell(rr, 2, lab).border = BOX; R.cell(rr, 2).font = f(size=11, bold=(rr in (14, 16, 20, 24, 25))); calc(R.cell(rr, 3, fo), fm, True); n = R.cell(rr, 4, note); n.font = f(size=10, color='6B7280'); n.border = BOX
S = wb.create_sheet('Scenarios'); S.sheet_view.showGridLines = False; S.column_dimensions['A'].width = 3; S.column_dimensions['B'].width = 30
for col in 'CDEFGH': S.column_dimensions[col].width = 17
title(S, 'Scenarios', 'Open slots and rate increases. Edit the yellow numbers. Enrolment scenarios assume full-time children at your current rate.')
hdr(S, 5, 2, ['Children enrolled (FTE)', 'Revenue per year', 'Variable costs', 'Fixed costs', 'Income before tax', 'Profit per child-hour', 'Versus your target'], 40)
for k in range(12):
    r = 6 + k; inp(S.cell(r, 2, k + 1), '0.0')
    fm = {'C': '=B%d*%s*%s*(1-%s)' % (r, I(12), I(8), I(14)), 'D': '=B%d*Results!$C$22' % r, 'E': '=Results!$C$11', 'F': '=C%d-D%d-E%d' % (r, r, r), 'G': '=IF(AND(B%d>0,%s*%s*%s>0),F%d/(B%d*%s*%s*%s),"n/a")' % (r, I(6), I(7), I(8), r, r, I(6), I(7), I(8)), 'H': '=F%d-%s' % (r, I(25))}
    for col, fo in fm.items(): calc(S['%s%d' % (col, r)], M); S['%s%d' % (col, r)].value = fo
S.conditional_formatting.add('F6:F17', CellIsRule(operator='lessThan', formula=['0'], fill=PatternFill('solid', bgColor='F8C9C4', fgColor='F8C9C4')))
hdr(S, 20, 2, ['Rate increase', 'New full-time weekly rate', 'Income before tax per year', 'Change vs today', 'Children (FTE) you could lose and still earn today\'s income'], 54)
for k, v in enumerate([0, .03, .05, .08, .10, .15]):
    r = 21 + k; inp(S.cell(r, 2, v), '0%')
    fm = {'C': '=%s*(1+B%d)' % (I(12), r), 'D': '=(%s*C%d+%s*%s*(1+B%d))*%s*(1-%s)-Results!$C$11-Results!$C$22*Results!$C$5' % (I(9), r, I(10), I(13), r, I(8), I(14)), 'E': '=D%d-Results!$C$14' % r,
          'F': '=IF(C%d*%s*(1-%s)-Results!$C$22>0,MAX(0,Results!$C$5-(Results!$C$11+Results!$C$14)/(C%d*%s*(1-%s)-Results!$C$22)),"n/a")' % (r, I(8), I(14), r, I(8), I(14))}
    for col, fo in fm.items(): calc(S['%s%d' % (col, r)], '0.00' if col == 'F' else M); S['%s%d' % (col, r)].value = fo
S['B28'] = 'Children you could lose = today\'s FTE minus the enrolment at which income at the new rate equals your income today (full-time children assumed). It ignores that families may leave for reasons other than price.'; S['B28'].font = f(italic=True, size=10, color='6B7280'); S['B28'].alignment = Alignment(wrap_text=True); S.merge_cells('B28:H29')
ch = BarChart(); ch.type = 'col'; ch.title = 'Income before tax by enrolment (FTE)'; ch.height = 8; ch.width = 18; ch.legend = None
ch.add_data(Reference(S, min_col=6, min_row=5, max_row=17), titles_from_data=True); ch.set_categories(Reference(S, min_col=2, min_row=6, max_row=17)); S.add_chart(ch, 'B32')
sn = wb.create_sheet('Sources and Notes'); sn.sheet_view.showGridLines = False; sn.column_dimensions['A'].width = 3; sn.column_dimensions['B'].width = 120
sn['B2'] = 'Sources and notes'; sn['B2'].font = f(bold=True, size=20, color=ACC)
lines = ['Context: reports describe a long decline in small family child care homes (for example, the US ACF reported small family child care homes falling from about 190,000 in 2005 to about 100,000 in 2017), and providers say costs keep rising. This is background only; no figure from it is used in the sheet.',
 'Every number in the sample (enrolment, rates, costs, target) is an EXAMPLE for demonstration, not a typical rate or cost in any area.',
 'Not tax advice. Income here is profit before income tax. Home-use deductions, self-employment tax, subsidies, licensing rules and contracts differ by country and state; ask a qualified accountant.',
 'Formulas are listed on the Start Here sheet. Planning tool only.']
r = 4
for l in lines:
    x = sn.cell(r, 2, l); x.alignment = Alignment(wrap_text=True, vertical='top'); x.font = f(size=11); sn.row_dimensions[r].height = 16 * (1 + len(l) // 110); r += 1
for w in wb.worksheets:
    w.sheet_properties.tabColor = ACC; w.page_setup.orientation = 'landscape'; w.page_setup.fitToWidth = 1; w.page_setup.fitToHeight = 0; w.sheet_properties.pageSetUpPr.fitToPage = True
    ft = w.oddFooter.center; ft.text = 'Planning tool only, not tax advice'; ft.size = 8
wb.save('Home-Daycare-Rate-and-Income-Sheet.xlsx'); print('saved')
