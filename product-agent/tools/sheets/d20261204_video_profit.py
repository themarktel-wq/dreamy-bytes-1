# python3 d20261204_video_profit.py <out.xlsx>   Per-Video Profit and Outsourcing Sheet (live formulas + chart, openpyxl)
import sys, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import FormulaRule
out = sys.argv[1]; G = 'DC2626'
wb = Workbook(); H = Font(bold=True, color='FFFFFF'); HF = PatternFill('solid', fgColor=G); INP = PatternFill('solid', fgColor='FEF9C3'); CALC = PatternFill('solid', fgColor='F3F4F6')
thin = Side(style='thin', color='D1D5DB'); BD = Border(left=thin, right=thin, top=thin, bottom=thin)
def hdr(ws, row, labels, col0=1):
    for i, t in enumerate(labels, col0):
        c = ws.cell(row, i, t); c.font = H; c.fill = HF; c.alignment = Alignment(wrap_text=True, vertical='center', horizontal='center'); c.border = BD
    ws.row_dimensions[row].height = 46
def title(ws, t, sub=None):
    ws['A1'] = t; ws['A1'].font = Font(bold=True, size=14, color=G)
    if sub: ws['A2'] = sub; ws['A2'].font = Font(italic=True, color='6B7280')
V0, V1 = 5, 104
# README
r = wb.active; r.title = 'README'
L = ['Per-Video Profit and Outsourcing Sheet', '',
 'Log what each video really cost you (editor, thumbnail, tools, other) and what it earned (ads, sponsor, affiliate, memberships or other), enter the hours you spent, and see profit per video, profit per hour and whether hiring an editor pays off.', '',
 'How to use (yellow cells are yours, grey cells are formulas)',
 '1. Settings: your hourly value (what an hour of your time is worth to you), the first month for the monthly summary, and the outsourcing scenario numbers.',
 '2. Videos: one row per video, up to 100. Enter income after enough time has passed to be meaningful (for example 30 or 90 days). Costs and income are whatever you type.',
 '3. Summary: monthly totals with a chart, and averages by format or series (type your own format names).',
 '4. Hire or not: compares the value of the hours an editor would save you with what the editor costs, and works out how many extra videos a month you would need, or how much more each video would have to earn, to break even.', '',
 'Rules used',
 '- Cash profit = total income - cash costs. Profit after your time = cash profit - hours x your hourly value.',
 '- Profit per hour = cash profit / your hours for that video.',
 '- Hire or not: value of time saved per video = hours saved x hourly value. Net gain per video = that - outsourced cost per video. Break-even extra videos per month = monthly outsourcing cost / average cash profit per video in your data.', '',
 'Honest notes',
 '- The 8 sample videos are made up for illustration. Replace them with your own.',
 '- Outsourcing prices vary widely (research found examples from about $15 to $200+ per thumbnail and $10 to $1,000 per edit). Those are labelled examples only; enter your own quotes.',
 '- The hire scenario is simple arithmetic on your numbers. It does not predict how views or income would change.',
 '- Tested by recalculating in LibreOffice and comparing with an independent calculation. Not opened in every version of Excel or Google Sheets.']
for i, t in enumerate(L, 1):
    c = r.cell(i, 1, t); c.alignment = Alignment(wrap_text=True, vertical='top')
r['A1'].font = Font(bold=True, size=16, color=G); r.column_dimensions['A'].width = 115
for i in (5, 10, 16): r.cell(i, 1).font = Font(bold=True)
# Settings
s = wb.create_sheet('Settings'); title(s, 'Settings and hire scenario inputs')
S = [('Your hourly value ($ per hour)', 25, '0.00'), ('First month of the monthly summary (any date in it)', dt.date(2026, 9, 1), 'yyyy-mm-dd'), ('Outsourced editing cost per video ($)  (enter your own quote)', 120, '0.00'),
     ('Hours the editor would save you per video', 6, '0.0'), ('Videos you plan to make per month', 4, '0')]
for i, (lab, v, nf) in enumerate(S, 3):
    s.cell(i, 1, lab); c = s.cell(i, 2, v); c.fill = INP; c.number_format = nf
s['B4'].number_format = 'yyyy-mm-dd'; s.column_dimensions['A'].width = 62; s.column_dimensions['B'].width = 16
# Videos
v = wb.create_sheet('Videos'); title(v, 'Videos: what each one cost and earned', 'Up to 100 rows. Hours = your own hours. Income entered after 30 or 90 days.')
hdr(v, 4, ['Title', 'Publish date', 'Series / format', 'Your hours', 'Editor $', 'Thumbnail $', 'Tools $', 'Other cost $', 'Ads $', 'Sponsor $', 'Affiliate $', 'Memberships / other $', 'Total income', 'Cash cost', 'Cash profit', 'Profit per hour', 'Value of your time', 'Profit after your time', 'ROI (profit / cost)'])
fm = ['Tutorial', 'Review', 'Vlog']
for k in range(V1 - V0 + 1):
    rr = V0 + k
    if k < 8:
        row = [f'Sample video {k+1} (made up)', dt.date(2026, 9, 5) + dt.timedelta(days=k * 14), fm[k % 3], 10 + (k * 3) % 7, 0 if k < 4 else 120, 0 if k < 4 else 25, 5, 0 if k % 2 else 10, 40 + k * 25, 300 if k % 4 == 3 else 0, 10 * (k % 3), 20]
        for j, val in enumerate(row, 1): v.cell(rr, j, val)
    for j in range(1, 13): v.cell(rr, j).fill = INP; v.cell(rr, j).border = BD
    v.cell(rr, 2).number_format = 'yyyy-mm-dd'
    v.cell(rr, 13, f'=IF(A{rr}="","",SUM(I{rr}:L{rr}))'); v.cell(rr, 14, f'=IF(A{rr}="","",SUM(E{rr}:H{rr}))'); v.cell(rr, 15, f'=IF(A{rr}="","",M{rr}-N{rr})')
    v.cell(rr, 16, f'=IF(OR(A{rr}="",NOT(D{rr}>0)),"",O{rr}/D{rr})'); v.cell(rr, 17, f'=IF(A{rr}="","",D{rr}*Settings!$B$3)'); v.cell(rr, 18, f'=IF(A{rr}="","",O{rr}-Q{rr})'); v.cell(rr, 19, f'=IF(OR(A{rr}="",N{rr}=0),"",O{rr}/N{rr})')
    for j in range(13, 19): v.cell(rr, j).number_format = '0.00'
    v.cell(rr, 19).number_format = '0.0%'
    for j in range(13, 20): v.cell(rr, j).fill = CALC; v.cell(rr, j).border = BD
for col, w in zip('ABCDEFGHIJKLMNOPQRS', [28, 12, 14, 9, 9, 10, 9, 10, 9, 10, 10, 13, 11, 10, 11, 10, 11, 12, 11]): v.column_dimensions[col].width = w
v.freeze_panes = 'B5'
v.conditional_formatting.add(f'R{V0}:R{V1}', FormulaRule(formula=[f'AND(ISNUMBER(R{V0}),R{V0}<0)'], fill=PatternFill('solid', bgColor='FECACA', fgColor='FECACA')))
# Summary
m = wb.create_sheet('Summary'); title(m, 'Monthly summary and averages by format')
hdr(m, 4, ['Month', 'Videos', 'Income', 'Cash cost', 'Cash profit', 'Your hours', 'Profit per hour'])
for k in range(12):
    rr = 5 + k
    m.cell(rr, 1, '=DATE(YEAR(Settings!$B$4),MONTH(Settings!$B$4),1)' if k == 0 else f'=EDATE(A{rr-1},1)').number_format = 'mmm yyyy'
    crit = f'Videos!$B${V0}:$B${V1},">="&$A{rr},Videos!$B${V0}:$B${V1},"<"&EDATE($A{rr},1)'
    m.cell(rr, 2, f'=COUNTIFS({crit})'); m.cell(rr, 3, f'=SUMIFS(Videos!$M${V0}:$M${V1},{crit})'); m.cell(rr, 4, f'=SUMIFS(Videos!$N${V0}:$N${V1},{crit})')
    m.cell(rr, 5, f'=C{rr}-D{rr}'); m.cell(rr, 6, f'=SUMIFS(Videos!$D${V0}:$D${V1},{crit})'); m.cell(rr, 7, f'=IF(F{rr}>0,E{rr}/F{rr},"")')
    for j in (3, 4, 5, 7): m.cell(rr, j).number_format = '0.00'
    for j in range(1, 8): m.cell(rr, j).border = BD
m['A17'] = 'Total'; m['A17'].font = Font(bold=True)
for j, col in ((2, 'B'), (3, 'C'), (4, 'D'), (5, 'E'), (6, 'F')): m.cell(17, j, f'=SUM({col}5:{col}16)').number_format = '0.00'
m['G17'] = '=IF(F17>0,E17/F17,"")'; m['G17'].number_format = '0.00'
m['A20'] = 'By format or series (type your own names)'; m['A20'].font = Font(bold=True, color=G)
hdr(m, 21, ['Format', 'Videos', 'Avg cash profit', 'Profit per hour (total profit / total hours)', 'Avg income'])
for k in range(6):
    rr = 22 + k
    if k < 3: m.cell(rr, 1, fm[k])
    m.cell(rr, 1).fill = INP; m.cell(rr, 1).border = BD
    m.cell(rr, 2, f'=IF(A{rr}="","",COUNTIF(Videos!$C${V0}:$C${V1},A{rr}))'); m.cell(rr, 3, f'=IF(OR(A{rr}="",B{rr}=0),"",AVERAGEIF(Videos!$C${V0}:$C${V1},A{rr},Videos!$O${V0}:$O${V1}))')
    m.cell(rr, 4, f'=IF(OR(A{rr}="",B{rr}=0),"",IFERROR(SUMIF(Videos!$C${V0}:$C${V1},A{rr},Videos!$O${V0}:$O${V1})/SUMIF(Videos!$C${V0}:$C${V1},A{rr},Videos!$D${V0}:$D${V1}),""))')
    m.cell(rr, 5, f'=IF(OR(A{rr}="",B{rr}=0),"",AVERAGEIF(Videos!$C${V0}:$C${V1},A{rr},Videos!$M${V0}:$M${V1}))')
    for j in (3, 4, 5): m.cell(rr, j).number_format = '0.00'
    for j in range(2, 6): m.cell(rr, j).border = BD
for col, w in zip('ABCDEFG', [18, 10, 14, 24, 12, 12, 14]): m.column_dimensions[col].width = w
ch = BarChart(); ch.type = 'col'; ch.title = 'Cash profit per month'; ch.y_axis.title = '$'; ch.x_axis.number_format = 'mmm yy'
ch.add_data(Reference(m, min_col=5, min_row=4, max_row=16), titles_from_data=True); ch.set_categories(Reference(m, min_col=1, min_row=5, max_row=16))
ch.series[0].graphicalProperties.solidFill = 'DC2626'; ch.legend = None; ch.x_axis.delete = False; ch.y_axis.delete = False; ch.height = 8; ch.width = 16
m.add_chart(ch, 'I4')
# Hire
h = wb.create_sheet('Hire or not'); title(h, 'Does hiring an editor pay off?', 'Uses the scenario numbers on Settings and the averages from your Videos. Nothing to type here.')
rows = [('Average cash profit per video (your data)', f'=IFERROR(AVERAGE(Videos!O{V0}:O{V1}),0)', '0.00'),
 ('Average income per video (your data)', f'=IFERROR(AVERAGE(Videos!M{V0}:M{V1}),0)', '0.00'),
 ('Average hours per video (your data)', f'=IFERROR(AVERAGE(Videos!D{V0}:D{V1}),0)', '0.0'),
 ('Value of the time an editor saves, per video', '=Settings!B6*Settings!B3', '0.00'),
 ('Outsourced cost per video', '=Settings!B5', '0.00'),
 ('Net gain (+) or loss (-) per video from hiring', '=B6-B7', '0.00'),
 ('Verdict on time value alone', '=IF(B8>=0,"Hiring pays off on time value alone","Hiring does not pay off on time value alone")', '@'),
 ('Monthly outsourcing cost', '=Settings!B5*Settings!B7', '0.00'),
 ('Hours freed per month', '=Settings!B6*Settings!B7', '0.0'),
 ('Hours per video after outsourcing', '=B5-Settings!B6', '0.0'),
 ('Extra videos per month you could make with the freed hours', '=IF(B12>0,B11/B12,"n/a")', '0.00'),
 ('Break-even extra videos per month (monthly cost / avg cash profit per video)', '=IF(B3>0,B10/B3,"n/a (no cash profit per video yet)")', '0.00'),
 ('Can the freed hours cover that?', '=IF(OR(NOT(ISNUMBER(B13)),NOT(ISNUMBER(B14))),"n/a",IF(B13>=B14,"Yes: freed hours could produce enough extra videos","No: not enough freed hours at your current pace"))', '@'),
 ('If you make no extra videos: income uplift needed per video to cover the cost', '=IF(B4>0,B7/B4,"n/a")', '0.0%')]
for i, (lab, f, nf) in enumerate(rows, 3):
    h.cell(i, 1, lab).alignment = Alignment(wrap_text=True); c = h.cell(i, 2, f); c.number_format = nf; c.alignment = Alignment(wrap_text=True)
    h.cell(i, 1).border = BD; c.border = BD
h.column_dimensions['A'].width = 70; h.column_dimensions['B'].width = 46
wb.move_sheet('Summary', offset=-1)
wb.save(out)
