import sys; from lib import *
OUT = sys.argv[1]; C0, C1 = 5, 204; R0, R1 = 5, 204; NW = 16
wb = Workbook(); s = wb.active; s.title = 'Settings'
title(s, 'Client Retention and Referral Capacity Sheet: Settings', 'Yellow = yours to edit. Business admin only: use client labels, never medical details. Sample rows are labelled SAMPLE.')
S = [('As-of date override', dt.date(2026, 12, 6), 'Sample data is dated 2026-12-06. CLEAR to use today (TODAY()).'), ('As-of date used', '=IF(B4="",TODAY(),B4)', ''), ('Summary period start', dt.date(2025, 12, 7), 'Turnover and tenure are measured over this period (example: the last 12 months).'), ('Summary period end', '=B5', 'Defaults to the as-of date; type a date to override.'), ('First week on Capacity starts (Monday)', dt.date(2026, 9, 21), 'Pick the Monday of the first week you want to see (16 weeks are shown).')]
for i, (a, b, c) in enumerate(S, 4): s.cell(i, 1, a); s.cell(i, 2, b); s.cell(i, 3, c)
for r in (4, 6, 8): s.cell(r, 2).fill = INP
s['B7'].fill = INP; s['B5'].fill = CALC
for r in range(4, 9): s.cell(r, 2).number_format = 'yyyy-mm-dd'
for col, (head, items) in zip('ABC', [('Referral sources (your own labels)', ['Hospital discharge office', 'Family referral', 'Website', 'Community group', '', '', '', '']), ('Client end reasons (your own labels)', ['Needs changed', 'Moved to another provider', 'Moved away', 'Cost', 'Other', '', '', '']), ('Decline reasons (your own labels)', ['No caregiver available', 'Outside service area', 'Below our minimum hours', 'Outside our services', 'Other', '', '', ''])]):
    s[col + '10'] = head; s[col + '10'].font = Font(bold=True)
    for i, t in enumerate(items): s[col + str(11 + i)] = t or None; s[col + str(11 + i)].fill = INP
s.column_dimensions['A'].width = 44; s.column_dimensions['B'].width = 32; s.column_dimensions['C'].width = 60
AS, PS, PE, W0 = 'Settings!$B$5', 'Settings!$B$6', 'Settings!$B$7', 'Settings!$B$8'
c = wb.create_sheet('Clients'); title(c, 'Clients', 'One row per client label (no medical data). Leave End blank while the client is active. Capacity 200 rows.')
header(c, 4, ['Client label', 'Start', 'End', 'Weekly hours sold', 'Referral source', 'End reason', 'Active now?', 'Tenure (months)', 'Ended in period?', 'Active at period start?', 'Active at period end?'], [18, 12, 12, 12, 24, 24, 10, 12, 12, 13, 13], 44)
for r in range(C0, C1 + 1):
    c.cell(r, 7, f'=IF(B{r}="","",IF(AND(B{r}<={AS},OR(C{r}="",C{r}>{AS})),"Yes","No"))')
    c.cell(r, 8, f'=IF(B{r}="","",ROUND((IF(C{r}="",{AS},MIN(C{r},{AS}))-B{r})/30.4375,1))')
    c.cell(r, 9, f'=IF(B{r}="","",IF(AND(C{r}<>"",C{r}>={PS},C{r}<={PE}),1,0))')
    c.cell(r, 10, f'=IF(B{r}="","",IF(AND(B{r}<={PS},OR(C{r}="",C{r}>{PS})),1,0))')
    c.cell(r, 11, f'=IF(B{r}="","",IF(AND(B{r}<={PE},OR(C{r}="",C{r}>{PE})),1,0))')
style_inputs(c, C0, C1, 1, 6); style_calc(c, C0, C1, 7, 11); datefmt(c, 2, C0, C1); datefmt(c, 3, C0, C1)
d1 = DataValidation(type='list', formula1='=Settings!$A$11:$A$18', allow_blank=True); d2 = DataValidation(type='list', formula1='=Settings!$B$11:$B$18', allow_blank=True)
c.add_data_validation(d1); c.add_data_validation(d2); d1.add(f'E{C0}:E{C1}'); d2.add(f'F{C0}:F{C1}'); c.freeze_panes = 'B5'
rf = wb.create_sheet('Referrals'); title(rf, 'Referrals', 'Log every referral, accepted or declined. Capacity 200 rows.')
header(rf, 4, ['Date', 'Source', 'Weekly hours requested', 'Outcome', 'Decline reason', 'Caregivers available? (Y/N)', 'Declined for staffing?'], [12, 26, 14, 12, 28, 14, 14], 44)
for r in range(R0, R1 + 1): rf.cell(r, 7, f'=IF(D{r}="","",IF(AND(D{r}="Declined",F{r}="N"),"Yes","No"))')
style_inputs(rf, R0, R1, 1, 6); style_calc(rf, R0, R1, 7, 7); datefmt(rf, 1, R0, R1)
d3 = DataValidation(type='list', formula1='=Settings!$A$11:$A$18', allow_blank=True); d4 = DataValidation(type='list', formula1='"Accepted,Declined"', allow_blank=True); d5 = DataValidation(type='list', formula1='=Settings!$C$11:$C$18', allow_blank=True); d6 = DataValidation(type='list', formula1='"Y,N"', allow_blank=True)
for d, col in ((d3, 'B'), (d4, 'D'), (d5, 'E'), (d6, 'F')): rf.add_data_validation(d); d.add(f'{col}{R0}:{col}{R1}')
cp = wb.create_sheet('Capacity'); title(cp, 'Weekly capacity', 'Enter caregiver hours available per week. Hours sold = weekly hours of clients active during that week.')
header(cp, 4, ['Week starts', 'Week ends', 'Caregiver hours available', 'Hours sold', 'Gap (available - sold)', 'Utilisation %', 'Status'], [13, 13, 16, 12, 16, 13, 16], 32)
CR = lambda col: f'Clients!${col}${C0}:${col}${C1}'
for j in range(NW):
    r = 5 + j; cp.cell(r, 1, f'={W0}+{7*j}'); cp.cell(r, 2, f'=A{r}+6')
    cp.cell(r, 4, f'=SUMIFS({CR("D")},{CR("B")},"<="&B{r},{CR("C")},"")+SUMIFS({CR("D")},{CR("B")},"<="&B{r},{CR("C")},">="&A{r})')
    cp.cell(r, 5, f'=IF(C{r}="","",C{r}-D{r})'); cp.cell(r, 6, f'=IF(OR(C{r}="",N(C{r})=0),"",D{r}/C{r})'); cp.cell(r, 7, f'=IF(C{r}="","",IF(E{r}<0,"OVER CAPACITY",IF(E{r}=0,"FULL","room")))')
    cp.cell(r, 6).number_format = '0%'; datefmt(cp, 1, r, r); datefmt(cp, 2, r, r)
style_inputs(cp, 5, 4 + NW, 3, 3); style_calc(cp, 5, 4 + NW, 1, 2); style_calc(cp, 5, 4 + NW, 4, 7)
cp.conditional_formatting.add(f'G5:G{4+NW}', FormulaRule(formula=['G5="OVER CAPACITY"'], fill=RED)); cp.conditional_formatting.add(f'G5:G{4+NW}', FormulaRule(formula=['G5="FULL"'], fill=AMB))
sm = wb.create_sheet('Summary'); title(sm, 'Summary', 'Period and as-of date come from Settings.')
RR = lambda col: f'Referrals!${col}${R0}:${col}${R1}'
L1 = [('Period', f'=TEXT({PS},"yyyy-mm-dd")&" to "&TEXT({PE},"yyyy-mm-dd")'), ('Clients ended in period', f'=SUM({CR("I")})'), ('Active at period start', f'=SUM({CR("J")})'), ('Active at period end', f'=SUM({CR("K")})'), ('Average active clients', '=(B6+B7)/2'), ('Client turnover rate (ended / average active)', '=IF(B8>0,B5/B8,"")'), ('Average tenure (months, all clients)', f'=IF(COUNT({CR("H")})>0,AVERAGE({CR("H")}),"")'), ('Referrals in period', f'=COUNTIFS({RR("A")},">="&{PS},{RR("A")},"<="&{PE})'), ('Declined in period', f'=COUNTIFS({RR("A")},">="&{PS},{RR("A")},"<="&{PE},{RR("D")},"Declined")'), ('Declined for lack of caregivers', f'=COUNTIFS({RR("A")},">="&{PS},{RR("A")},"<="&{PE},{RR("G")},"Yes")'), ('Weekly hours declined for lack of caregivers', f'=SUMIFS({RR("C")},{RR("A")},">="&{PS},{RR("A")},"<="&{PE},{RR("G")},"Yes")')]
for i, (a, b) in enumerate(L1, 4): sm.cell(i, 1, a); sm.cell(i, 2, b)
sm['B9'].number_format = '0.0%'; sm['B10'].number_format = '0.0'; sm['B8'].number_format = '0.0'
style_calc(sm, 4, 14, 2, 2); sm.column_dimensions['A'].width = 46; sm.column_dimensions['B'].width = 30
sm['A17'] = 'Declines by reason (in period)'; sm['A17'].font = Font(bold=True)
for i in range(8):
    r = 18 + i; sm.cell(r, 1, f'=IF(Settings!C{11+i}="","",Settings!C{11+i})'); sm.cell(r, 2, f'=IF(A{r}="","",COUNTIFS({RR("A")},">="&{PS},{RR("A")},"<="&{PE},{RR("E")},A{r}))')
style_calc(sm, 18, 25, 1, 2)
sm['A28'] = 'Sources ranked by accepted weekly hours (in period)'; sm['A28'].font = Font(bold=True)
header(sm, 29, ['Source', 'Accepted hours', 'Referrals', 'Accepted', 'Declined', '(key)', '(rank)'], None)
for c_, w_ in zip('CDEFG', [11, 11, 11, 8, 8]): sm.column_dimensions[c_].width = w_
for i in range(8):
    r = 30 + i
    sm.cell(r, 9, f'=IF(Settings!A{11+i}="","",Settings!A{11+i})')  # helper: source names at I
    sm.cell(r, 10, f'=IF(I{r}="","",SUMIFS({RR("C")},{RR("B")},I{r},{RR("D")},"Accepted",{RR("A")},">="&{PS},{RR("A")},"<="&{PE}))')
    sm.cell(r, 11, f'=IF(I{r}="","",COUNTIFS({RR("B")},I{r},{RR("A")},">="&{PS},{RR("A")},"<="&{PE}))')
    sm.cell(r, 12, f'=IF(I{r}="","",COUNTIFS({RR("B")},I{r},{RR("D")},"Accepted",{RR("A")},">="&{PS},{RR("A")},"<="&{PE}))')
    sm.cell(r, 13, f'=IF(I{r}="","",COUNTIFS({RR("B")},I{r},{RR("D")},"Declined",{RR("A")},">="&{PS},{RR("A")},"<="&{PE}))')
    sm.cell(r, 14, f'=IF(I{r}="","",J{r}-ROW()/100000)'); sm.cell(r, 15, f'=IF(N{r}="","",RANK(N{r},$N$30:$N$37,0))')
for i in range(8):
    r = 30 + i; sm.cell(r, 1, f'=IFERROR(INDEX($I$30:$I$37,MATCH({i+1},$O$30:$O$37,0)),"")')
    for col, src in ((2, 'J'), (3, 'K'), (4, 'L'), (5, 'M')): sm.cell(r, col, f'=IFERROR(INDEX(${src}$30:${src}$37,MATCH({i+1},$O$30:$O$37,0)),"")')
sm['I29'] = 'helper: source'; sm['J29'] = 'accepted hrs'; sm['K29'] = 'referrals'; sm['L29'] = 'accepted'; sm['M29'] = 'declined'; sm['N29'] = 'key'; sm['O29'] = 'rank'
style_calc(sm, 30, 37, 1, 5)
# sample
smp = [('SAMPLE-C%02d' % (i + 1)) for i in range(25)]; import random; random.seed(11)
srcs = ['Hospital discharge office', 'Family referral', 'Website', 'Community group']; rsn = ['Needs changed', 'Moved to another provider', 'Moved away', 'Cost', 'Other']
for i, lab in enumerate(smp):
    st = dt.date(2025, 3, 1) + dt.timedelta(days=int(i * 17 + random.randint(0, 9)))
    en = st + dt.timedelta(days=random.randint(60, 300)) if i % 3 == 1 and st + dt.timedelta(days=60) < dt.date(2026, 12, 6) else None
    c.cell(5 + i, 1, lab); c.cell(5 + i, 2, st); c.cell(5 + i, 4, random.choice([6, 10, 14, 20, 28])); c.cell(5 + i, 5, srcs[i % 4])
    if en and en < dt.date(2026, 12, 6): c.cell(5 + i, 3, en); c.cell(5 + i, 6, rsn[i % 5])
for i in range(20):
    d = dt.date(2026, 1, 5) + dt.timedelta(days=i * 15); out = 'Declined' if i % 3 == 0 else 'Accepted'
    rf.cell(5 + i, 1, d); rf.cell(5 + i, 2, srcs[i % 4]); rf.cell(5 + i, 3, [8, 12, 16, 24][i % 4]); rf.cell(5 + i, 4, out)
    if out == 'Declined': rf.cell(5 + i, 5, 'No caregiver available' if i % 2 == 0 else 'Outside service area'); rf.cell(5 + i, 6, 'N' if i % 2 == 0 else 'Y')
for j in range(NW): cp.cell(5 + j, 3, 270 + (j % 6) * 12)
ins = wb.create_sheet('Instructions'); title(ins, 'How to use')
for i, t in enumerate(['1. Settings: clear the as-of override to use today, set the summary period, the first Capacity week and your own source, end-reason and decline-reason lists.', '2. Clients: delete SAMPLE rows; one row per client label with start date, weekly hours, source and (when they stop) end date and reason. No medical data.', '3. Referrals: log each referral, outcome and, if declined, the reason and whether caregivers were available.', '4. Capacity: type the caregiver hours you can supply each week; hours sold come from active clients. Summary: client turnover, tenure, declines by reason and sources ranked by accepted hours.', '5. Business admin only. Published turnover and decline statistics vary by source and period; compare with your own history, not with someone else\'s number.'], 3): ins.cell(i, 1, t)
ins.column_dimensions['A'].width = 150
wb._sheets = [wb['Instructions'], wb['Clients'], wb['Referrals'], wb['Capacity'], wb['Summary'], wb['Settings']]; wb.active = 4
wb.save(OUT); print('saved', OUT)
