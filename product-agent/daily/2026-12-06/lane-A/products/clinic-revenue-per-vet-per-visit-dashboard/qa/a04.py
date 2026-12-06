import sys, random; from lib import *
OUT = sys.argv[1]; N0, N1 = 5, 64   # 60 months capacity
wb = Workbook(); s = wb.active; s.title = 'Targets'
title(s, 'Targets and settings', 'Yellow = yours to edit. Targets are YOUR goals, not industry standards. Business admin only.')
T = [('Dashboard month override (first day of a month; blank = latest month with revenue)', None), ('Target: revenue per vet FTE (annualised)', 600000), ('Target: average transaction', 120), ('Target: revenue per square foot (annualised)', 400), ('Target: new clients per month', 60), ('Target: year-over-year revenue growth %', 5)]
for i, (a, b) in enumerate(T, 4): s.cell(i, 1, a); s.cell(i, 2, b); s.cell(i, 2).fill = INP
s['B4'].number_format = 'yyyy-mm-dd'; s['B5'].number_format = s['B6'].number_format = s['B7'].number_format = '#,##0'
s['A11'] = 'The target numbers above are examples only. Change them to the goals you set for your own clinic.'; s['A11'].font = Font(italic=True)
s.column_dimensions['A'].width = 80; s.column_dimensions['B'].width = 16
inp = wb.create_sheet('Inputs'); title(inp, 'Monthly inputs', 'One row per month (type the first day of the month). Annualised figures multiply the month by 12. Capacity 60 months. Leave future months blank.')
H = ['Month', 'Total revenue', 'Visits (appointments)', 'Invoices (transactions)', 'New clients', 'Vet FTE', 'Support staff FTE', 'Floor area (sq ft)', 'Hours open', 'Revenue per vet FTE (annualised)', 'Average transaction', 'Revenue per visit', 'Revenue per sq ft (annualised)', 'Revenue per open hour', 'New clients per vet FTE', 'Revenue same month last year', 'YoY %', '3-month average revenue', 'Month with data']
header(inp, 4, H, [11, 13, 11, 11, 9, 8, 9, 10, 9, 15, 11, 11, 14, 11, 11, 14, 9, 14, 11], 58)
for r in range(N0, N1 + 1):
    f = {10: f'=IF(OR(B{r}="",N(F{r})<=0),"",B{r}*12/F{r})', 11: f'=IF(OR(B{r}="",N(D{r})<=0),"",B{r}/D{r})', 12: f'=IF(OR(B{r}="",N(C{r})<=0),"",B{r}/C{r})', 13: f'=IF(OR(B{r}="",N(H{r})<=0),"",B{r}*12/H{r})', 14: f'=IF(OR(B{r}="",N(I{r})<=0),"",B{r}/I{r})', 15: f'=IF(OR(E{r}="",N(F{r})<=0),"",E{r}/F{r})',
         16: f'=IF(A{r}="","",IFERROR(INDEX($B${N0}:$B${N1},MATCH(EDATE(A{r},-12),$A${N0}:$A${N1},0)),""))', 17: f'=IF(OR(B{r}="",N(P{r})<=0),"",B{r}/P{r}-1)',
         18: f'=IF(B{r}="","",IF(COUNT(B{max(N0,r-2)}:B{r})=3,AVERAGE(B{max(N0,r-2)}:B{r}),""))', 19: f'=IF(AND(A{r}<>"",N(B{r})>0),A{r},"")'}
    for c, v in f.items(): inp.cell(r, c, v)
    inp.cell(r, 1).number_format = 'yyyy-mm'; inp.cell(r, 17).number_format = '0.0%'
    for c in (2, 10, 11, 12, 13, 14, 16, 18): inp.cell(r, c).number_format = '#,##0.00' if c in (11, 12, 14, 15) else '#,##0'
    inp.cell(r, 15).number_format = '0.0'; inp.cell(r, 19).number_format = 'yyyy-mm'
style_inputs(inp, N0, N1, 1, 9); style_calc(inp, N0, N1, 10, 19); inp.freeze_panes = 'B5'
# sample 24 months Dec 2024..Nov 2026
random.seed(5); base = 180000
for k in range(24):
    r = N0 + k; m = dt.date(2024, 12, 1); y = m.year + (m.month - 1 + k) // 12; mo = (m.month - 1 + k) % 12 + 1; d = dt.date(y, mo, 1)
    season = 1 + 0.06 * (1 if mo in (6, 7, 8) else -0.5 if mo in (1, 2) else 0); rev = round(base * season * (1 + 0.004 * k) * random.uniform(0.95, 1.05), -2)
    visits = int(rev / 105 * random.uniform(0.9, 1.1)); inv = int(visits * 0.93)
    for c, v in enumerate([d, rev, visits, inv, int(48 + random.randint(-8, 14)), 3.0 if k < 14 else 3.5, 6.0, 6000, 270], 1): inp.cell(r, c, v)
    inp.cell(r, 2).value = rev
# dashboard
d = wb.create_sheet('Dashboard'); title(d, 'Clinic KPI dashboard', 'Latest month against your own targets, plus a 12-month trend. Own numbers only.')
IR = lambda col: f'Inputs!${col}${N0}:${col}${N1}'
d['A4'] = 'Dashboard month'; d['B4'] = f'=IF(Targets!B4<>"",Targets!B4,IF(MAX({IR("S")})=0,"",MAX({IR("S")})))'; d['B4'].number_format = 'mmmm yyyy'
d['A5'] = 'Row in Inputs'; d['B5'] = f'=IFERROR(MATCH(B4,{IR("A")},0),"")'
header(d, 7, ['Metric', 'This month', 'Your target', 'vs target (% of target; points for growth)', 'Status', 'Same month last year', 'Change'], [38, 16, 14, 12, 14, 18, 12])
M = [('Total revenue', 'B', None, '#,##0', 'P'), ('Revenue per vet FTE (annualised)', 'J', 'Targets!B5', '#,##0', None), ('Average transaction', 'K', 'Targets!B6', '#,##0.00', None), ('Revenue per square foot (annualised)', 'M', 'Targets!B7', '#,##0.00', None), ('New clients', 'E', 'Targets!B8', '0', None), ('Revenue year-over-year %', 'Q', 'Targets!B9/100', '0.0%', None)]
for i, (nm, col, tg, fmt, ly) in enumerate(M, 8):
    d.cell(i, 1, nm); d.cell(i, 2, f'=IF($B$5="","",INDEX({IR(col)},$B$5))'); d.cell(i, 2).number_format = fmt
    if tg:
        d.cell(i, 3, f'={tg}'); d.cell(i, 3).number_format = fmt; d.cell(i, 4, (f'=IF(B{i}="","",B{i}-C{i})' if col == 'Q' else f'=IF(OR(B{i}="",N(C{i})=0),"",B{i}/C{i}-1)')); d.cell(i, 4).number_format = '0.0%'
        d.cell(i, 5, f'=IF(D{i}="","",IF(B{i}>=C{i},"On target","Below target"))')
    if ly: d.cell(i, 6, f'=IF($B$5="","",INDEX({IR(ly)},$B$5))'); d.cell(i, 6).number_format = fmt; d.cell(i, 7, f'=IF(OR(B{i}="",N(F{i})<=0),"",B{i}/F{i}-1)'); d.cell(i, 7).number_format = '0.0%'
style_calc(d, 8, 13, 1, 7)
d.conditional_formatting.add('E8:E13', FormulaRule(formula=['E8="On target"'], fill=GRN)); d.conditional_formatting.add('E8:E13', FormulaRule(formula=['E8="Below target"'], fill=AMB))
d['A16'] = 'Last 12 months'; d['A16'].font = Font(bold=True)
header(d, 17, ['Month', 'Revenue', 'Revenue per vet FTE (annualised)', 'Average transaction', 'YoY %', '3-month average'], None)
for k in range(12):
    r = 18 + k; d.cell(r, 1, f'=IF($B$4="","",EDATE($B$4,-{11-k}))'); d.cell(r, 1).number_format = 'yyyy-mm'
    d.cell(r, 7, f'=IFERROR(MATCH(A{r},{IR("A")},0),"")')
    for col, src, fmt in ((2, 'B', '#,##0'), (3, 'J', '#,##0'), (4, 'K', '#,##0.00'), (5, 'Q', '0.0%'), (6, 'R', '#,##0')): d.cell(r, col, f'=IF($G{r}="","",INDEX({IR(src)},$G{r}))'); d.cell(r, col).number_format = fmt
d['G17'] = '(row)'; style_calc(d, 18, 29, 1, 7)
d['A32'] = 'Context only, not targets: some published figures quote about $424 revenue per square foot for companion-animal-only practices (AVMA, 2024) and a wide range of revenue per veterinarian ($300k to $1.0M) depending on source and practice type. They are unverified here and vary by source, so use your own history and goals.'; d['A32'].font = Font(italic=True, color='666666'); d['A32'].alignment = Alignment(wrap_text=True, vertical='top'); d.merge_cells('A32:G34')
ins = wb.create_sheet('Instructions'); title(ins, 'How to use')
for i, t in enumerate(['1. Targets: set your own goals (the numbers shown are examples).', '2. Inputs: delete the SAMPLE months, then enter one row per month: total revenue, visits, invoices, new clients, vet FTE, support FTE, floor area and hours open. Months must be the first day of the month.', '3. Dashboard shows the latest month with revenue (or the month you pick on Targets) against your targets, the same month last year, and a 12-month trend.', '4. Annualised = the month x 12. FTE means full-time equivalent. Year-over-year needs the same month last year in the table.', '5. Clinic management information only: not financial, tax or valuation advice. Published benchmarks differ by source and are context only.'], 3): ins.cell(i, 1, t)
ins.column_dimensions['A'].width = 150
wb._sheets = [wb['Instructions'], wb['Dashboard'], wb['Inputs'], wb['Targets']]; wb.active = 1
wb.save(OUT); print('saved', OUT)
