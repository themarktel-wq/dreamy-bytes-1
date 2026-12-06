import sys; from lib import *
OUT = sys.argv[1]; V0, V1 = 5, 304; NCG = 25; NW = 6
wb = Workbook(); s = wb.active; s.title = 'Settings'
title(s, 'Caregiver Payroll Week Check Sheet: Settings', 'Yellow = yours to edit. Office payroll-prep aid only: not payroll, tax, legal or labour-law advice. Rules differ by state and country. Visit rows are labelled SAMPLE.')
s['A4'] = 'Workweek starts on (1 = Monday ... 7 = Sunday)'; s['B4'] = 1; s['A5'] = 'Overtime threshold (hours per workweek)'; s['B5'] = 40; s['C5'] = 'Example value. Set the threshold that applies to you.'
s['A6'] = 'Pay period start'; s['B6'] = dt.date(2026, 11, 23); s['A7'] = 'Pay period end'; s['B7'] = dt.date(2026, 12, 6); s['C6'] = 'Visits dated outside the pay period are flagged.'
s['A8'] = 'Hours difference tolerance (worked vs billed or paid)'; s['B8'] = 0.25; s['C8'] = 'Hours. Differences above this are flagged.'
s['A9'] = 'First week shown on the Weekly sheet starts'; s['B9'] = '=B6-MOD(WEEKDAY(B6,2)-B4,7)'
for r in (4, 5, 6, 7, 8): s.cell(r, 2).fill = INP
s['B9'].fill = CALC; datefmt(s, 2, 6, 7); s['B9'].number_format = 'yyyy-mm-dd'
s.column_dimensions['A'].width = 54; s.column_dimensions['B'].width = 14; s.column_dimensions['C'].width = 70
SD, OT, PS, PE, TOL, W0 = 'Settings!$B$4', 'Settings!$B$5', 'Settings!$B$6', 'Settings!$B$7', 'Settings!$B$8', 'Settings!$B$9'
v = wb.create_sheet('Visits'); title(v, 'Visits', 'One row per visit. Clock in/out as times (for example 08:00). A visit that ends after midnight is handled. Capacity 300 visits.')
H = ['Visit ID', 'Date', 'Caregiver', 'Client label', 'Clock in', 'Clock out', 'Billed hours', 'Paid hours', 'Notes', 'Worked hours', 'Workweek start', 'Check', 'First-caregiver #', 'First-client #']
header(v, 4, H, [10, 12, 16, 16, 9, 9, 9, 9, 22, 10, 13, 34, 9, 9], 32)
for r in range(V0, V1 + 1):
    v.cell(r, 10, f'=IF(OR(E{r}="",F{r}=""),"",ROUND(MOD(F{r}-E{r},1)*24,2))')
    v.cell(r, 11, f'=IF(B{r}="","",B{r}-MOD(WEEKDAY(B{r},2)-{SD},7))')
    v.cell(r, 12, f'=IF(B{r}="","",IF(AND(E{r}<>"",F{r}=""),"MISSING CLOCK-OUT",IF(AND(E{r}="",F{r}<>""),"MISSING CLOCK-IN",IF(OR(B{r}<{PS},B{r}>{PE}),"OUTSIDE PAY PERIOD",IF(AND(E{r}<>"",F{r}<>"",F{r}<E{r},B{r}+1-MOD(WEEKDAY(B{r}+1,2)-{SD},7)<>K{r}),"ENDS NEXT WEEK: split hours",IF(AND(J{r}<>"",H{r}<>"",ABS(J{r}-H{r})>{TOL}),"PAID HOURS DIFFER FROM WORKED",IF(AND(J{r}<>"",G{r}<>"",ABS(J{r}-G{r})>{TOL}),"BILLED HOURS DIFFER FROM WORKED","")))))))')
    v.cell(r, 13, f'=IF(C{r}="","",IF(COUNTIF($C${V0}:C{r},C{r})=1,MAX($M${V0-1}:M{r-1})+1,""))' if r > V0 else f'=IF(C{r}="","",1)')
    v.cell(r, 14, f'=IF(D{r}="","",IF(COUNTIF($D${V0}:D{r},D{r})=1,MAX($N${V0-1}:N{r-1})+1,""))' if r > V0 else f'=IF(D{r}="","",1)')
style_inputs(v, V0, V1, 1, 9); style_calc(v, V0, V1, 10, 14); datefmt(v, 2, V0, V1); datefmt(v, 11, V0, V1)
for r in range(V0, V1 + 1): v.cell(r, 5).number_format = v.cell(r, 6).number_format = 'hh:mm'
v.freeze_panes = 'C5'; v.conditional_formatting.add(f'L{V0}:L{V1}', FormulaRule(formula=[f'L{V0}<>""'], fill=AMB))
# sample
def T(h, m=0): return dt.time(h, m)
D = lambda n: dt.date(2026, 11, 23) + dt.timedelta(days=n)
smp = []; k = 1
def add(day, cg, cl, i, o, billed, paid, note='', date=None):
    global k; smp.append(['SAMPLE-%03d' % k, date or D(day), cg, cl, i, o, billed, paid, note]); k += 1
for d in range(11): add(d % 7, 'SAMPLE CG-A', 'SAMPLE Client %d' % (1 + d % 3), T(8), T(12), 4, 4)               # wk1: 11 x 4 = 44h
for d in range(3): add(7 + d, 'SAMPLE CG-A', 'SAMPLE Client 1', T(9), T(14), 5, 5)
for d in range(6): add(d, 'SAMPLE CG-B', 'SAMPLE Client 4', T(10), T(14), 4, 4)
for d in range(6): add(7 + d, 'SAMPLE CG-B', 'SAMPLE Client 4', T(10), T(14), 4, 5 if d == 2 else 4, 'paid more than worked' if d == 2 else '')
for d in range(4): add(d, 'SAMPLE CG-C', 'SAMPLE Client 5', T(13), T(19), 6, 6)
add(6, 'SAMPLE CG-C', 'SAMPLE Client 5', T(22), T(2), 4, 4, 'ends after midnight on the last day of the week')
for d in range(2): add(8 + d, 'SAMPLE CG-C', 'SAMPLE Client 5', T(13), T(19), 6, 6)
add(11, 'SAMPLE CG-C', 'SAMPLE Client 5', T(13), None, 6, 6, 'forgot to clock out')
add(1, 'SAMPLE CG-C', 'SAMPLE Client 5', T(13), T(19), 6, 6)
for d in range(3): add(d, 'SAMPLE CG-D', 'SAMPLE Client 2', T(9), T(13), 4, 4)
add(0, 'SAMPLE CG-D', 'SAMPLE Client 2', T(9), T(13), 4, 4, 'recorded in the wrong period', date=dt.date(2026, 11, 20))
add(9, 'SAMPLE CG-D', 'SAMPLE Client 2', T(9), T(13), 4, 4)
for i, row in enumerate(smp):
    for c, val in enumerate(row, 1):
        if val is not None: v.cell(V0 + i, c, val)
# weekly
w = wb.create_sheet('Weekly'); title(w, 'Weekly hours by caregiver', 'Worked hours, overtime hours above the threshold, and paid minus worked hours, for six workweeks from the first week on Settings.')
def block(top, label, cell_formula, fmt='0.00'):
    w.cell(top, 1, label).font = Font(bold=True)
    header(w, top + 1, ['Caregiver'] + [None] * NW + ['Total'])
    for j in range(NW):
        c = w.cell(top + 1, 2 + j, f'={W0}+{7*j}'); c.number_format = 'mm-dd'; c.fill = HDR; c.font = HF
    for i in range(NCG):
        r = top + 2 + i
        w.cell(r, 1, f'=IFERROR(INDEX(Visits!$C${V0}:$C${V1},MATCH({i+1},Visits!$M${V0}:$M${V1},0)),"")')
        for j in range(NW):
            col = L(2 + j); w.cell(r, 2 + j, cell_formula(r, col, top)); w.cell(r, 2 + j).number_format = fmt
        w.cell(r, 2 + NW, f'=IF($A{r}="","",SUM(B{r}:{L(1+NW)}{r}))'); w.cell(r, 2 + NW).number_format = fmt
    style_calc(w, top + 2, top + 1 + NCG, 1, 2 + NW)
t1 = 4; t2 = t1 + NCG + 4; t3 = t2 + NCG + 4
block(t1, 'Worked hours (clock-out minus clock-in)', lambda r, c, top: f'=IF($A{r}="","",SUMIFS(Visits!$J${V0}:$J${V1},Visits!$C${V0}:$C${V1},$A{r},Visits!$K${V0}:$K${V1},{c}${top+1}))')
block(t2, 'Overtime hours above the threshold', lambda r, c, top: f'=IF($A{r}="","",MAX(0,{c}{r-(t2-t1)}-{OT}))')
block(t3, 'Paid hours minus worked hours', lambda r, c, top: f'=IF($A{r}="","",SUMIFS(Visits!$H${V0}:$H${V1},Visits!$C${V0}:$C${V1},$A{r},Visits!$K${V0}:$K${V1},{c}${top+1})-{c}{r-(t3-t1)})')
w.column_dimensions['A'].width = 18
for j in range(NW + 1): w.column_dimensions[L(2 + j)].width = 10
for top in (t2,): w.conditional_formatting.add(f'B{top+2}:{L(1+NW)}{top+1+NCG}', FormulaRule(formula=[f'AND(ISNUMBER(B{top+2}),B{top+2}>0)'], fill=AMB))
# reconciliation
rc = wb.create_sheet('Reconciliation'); title(rc, 'Billed vs worked vs paid', 'All visits on the Visits sheet (not only the pay period). Differences above the tolerance on Settings are flagged.')
header(rc, 4, ['Caregiver', 'Visits', 'Worked hrs', 'Billed hrs', 'Paid hrs', 'Paid - worked', 'Billed - paid', 'Flag'], [22, 8, 12, 12, 12, 13, 13, 22])
header(rc, 4 + NCG + 4, ['Client label', 'Visits', 'Worked hrs', 'Billed hrs', 'Paid hrs', 'Paid - worked', 'Billed - paid', 'Flag'])
for base, key, col in ((4, 'M', 'C'), (4 + NCG + 4, 'N', 'D')):
    for i in range(NCG):
        r = base + 1 + i; rc.cell(r, 1, f'=IFERROR(INDEX(Visits!${col}${V0}:${col}${V1},MATCH({i+1},Visits!${key}${V0}:${key}${V1},0)),"")')
        rng = lambda c: f'Visits!${c}${V0}:${c}${V1}'
        rc.cell(r, 2, f'=IF($A{r}="","",COUNTIF({rng(col)},$A{r}))'); rc.cell(r, 3, f'=IF($A{r}="","",SUMIFS({rng("J")},{rng(col)},$A{r}))'); rc.cell(r, 4, f'=IF($A{r}="","",SUMIFS({rng("G")},{rng(col)},$A{r}))'); rc.cell(r, 5, f'=IF($A{r}="","",SUMIFS({rng("H")},{rng(col)},$A{r}))')
        rc.cell(r, 6, f'=IF($A{r}="","",E{r}-C{r})'); rc.cell(r, 7, f'=IF($A{r}="","",D{r}-E{r})'); rc.cell(r, 8, f'=IF($A{r}="","",IF(OR(ABS(F{r})>{TOL},ABS(G{r})>{TOL}),"CHECK","ok"))')
        for c in (3, 4, 5, 6, 7): rc.cell(r, c).number_format = '0.00'
    style_calc(rc, base + 1, base + NCG, 1, 8)
ins = wb.create_sheet('Instructions'); title(ins, 'How to use')
for i, t in enumerate(['1. Settings: choose the weekday your workweek starts, the overtime threshold, the pay period and the tolerance.', '2. Visits: delete the SAMPLE rows, then enter each visit (date, caregiver, client label, clock in and out, billed and paid hours). Use client labels, not medical details.', '3. The Check column flags missing clock-outs or clock-ins, visits outside the pay period, overnight visits that end in the next workweek (split the hours), and billed or paid hours that differ from worked hours.', '4. Weekly shows worked hours, overtime above your threshold and paid minus worked per caregiver per workweek. Reconciliation compares billed, worked and paid by caregiver and by client label.', '5. Overnight visits that cross the workweek boundary are flagged but their hours are counted on the visit date; split them yourself where your rules require it.', '6. Payroll-prep aid only. Overtime rules, meal breaks, travel time and live-in rules differ by state and country: check yours. Not payroll, tax or legal advice.'], 3): ins.cell(i, 1, t)
ins.column_dimensions['A'].width = 150
wb._sheets = [wb['Instructions'], wb['Visits'], wb['Weekly'], wb['Reconciliation'], wb['Settings']]; wb.active = 1
wb.save(OUT); print('saved', OUT, len(smp), 'sample visits')
