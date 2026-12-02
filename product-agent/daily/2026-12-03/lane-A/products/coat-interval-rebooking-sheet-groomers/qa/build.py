import datetime as dt, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule, CellIsRule
from openpyxl.utils import get_column_letter as L

OUT = sys.argv[1] if len(sys.argv) > 1 else 'Coat-Interval-Rebooking-Sheet.xlsx'
ASOF_DEFAULT = dt.date(2026, 12, 3) if (len(sys.argv) < 3 or sys.argv[2] != 'blank') else None
NCL = 300                # client capacity
C0, C1 = 5, 5 + NCL - 1  # client rows
NLOG = 500
G0, G1 = 5, 5 + NLOG - 1

COATS = [('Continuously growing (poodle, doodle types)', 5, 'Example default, edit for your salon'),
         ('Double coat (shedding)', 8, 'Example default, edit'),
         ('Typical / medium coat', 7, 'Example default, edit'),
         ('Short smooth coat', 8, 'Example default, edit'),
         ('Wire / hand-stripped', 6, 'Example default, edit'),
         ('Long silky coat', 5, 'Example default, edit')]

hdr = PatternFill('solid', fgColor='1F5FBF'); hf = Font(bold=True, color='FFFFFF')
inp = PatternFill('solid', fgColor='FFF8DC'); calc = PatternFill('solid', fgColor='EEF2F8')
thin = Side(style='thin', color='CCCCCC'); box = Border(left=thin, right=thin, top=thin, bottom=thin)
wb = Workbook()

# ---------------- Settings
s = wb.active; s.title = 'Settings'
s['A1'] = 'Coat-Interval Rebooking Sheet: Settings'; s['A1'].font = Font(bold=True, size=14)
s['A2'] = 'Yellow cells are yours to edit. Grey cells are formulas. Sample data is labelled SAMPLE: delete it before you enter your own clients.'
s['A3'] = 'As-of date override'; s['B3'] = ASOF_DEFAULT; s['C3'] = 'The sample data is set to 2026-12-03. CLEAR this cell to use today\'s date (TODAY()).'
s['A4'] = 'As-of date used'; s['B4'] = '=IF(B3="",TODAY(),B3)'
s['A5'] = 'Grace weeks after due date'; s['B5'] = 1; s['C5'] = 'Up to this many weeks late shows "Due now"; beyond it shows "Overdue".'
s['A6'] = 'Look-ahead days for "Due this week"'; s['B6'] = 7
s['A7'] = 'Rebooking target % (yours to set)'; s['B7'] = 60; s['C7'] = 'Example only. Some vendor pages quote 60 to 70 percent for rebooking at checkout; this is unverified, set your own goal.'
for r in (3, 5, 6, 7): s.cell(r, 2).fill = inp
s['B4'].fill = calc
s['B3'].number_format = s['B4'].number_format = 'yyyy-mm-dd'
s['A9'] = 'Coat types and visit interval (weeks)'; s['A9'].font = Font(bold=True)
for c, t in enumerate(['Coat type', 'Interval (weeks)', 'Note'], 1):
    x = s.cell(10, c, t); x.fill = hdr; x.font = hf
COAT0 = 11; COAT1 = 11 + 19
for i in range(20):
    r = COAT0 + i
    if i < len(COATS):
        s.cell(r, 1, COATS[i][0]); s.cell(r, 2, COATS[i][1]); s.cell(r, 3, COATS[i][2])
    for c in (1, 2, 3): s.cell(r, c).fill = inp; s.cell(r, c).border = box
s.column_dimensions['A'].width = 44; s.column_dimensions['B'].width = 18; s.column_dimensions['C'].width = 90
s['A32'] = 'Intervals are salon-set examples (continuously growing coats are often groomed every 4 to 6 weeks, typical coats every 6 to 8). They are not veterinary advice.'
s['A32'].font = Font(italic=True, color='666666')

# ---------------- Clients
c = wb.create_sheet('Clients')
c['A1'] = 'Clients and dogs'; c['A1'].font = Font(bold=True, size=14)
c['A2'] = 'Enter one row per dog in the yellow columns. Next due = last visit + interval. Delete the SAMPLE rows first. Capacity %d rows.' % NCL
heads = ['Client', 'Dog', 'Breed', 'Coat type', 'Phone', 'Last visit', 'Next booked date', 'Override interval (wks, optional)', 'Interval used (wks)', 'Next due', 'Weeks overdue (negative = not yet due)', 'Status', 'Sort key', 'Rank']
for i, h in enumerate(heads, 1):
    x = c.cell(4, i, h); x.fill = hdr; x.font = hf; x.alignment = Alignment(wrap_text=True, vertical='center')
c.row_dimensions[4].height = 48
ASOF = 'Settings!$B$4'; GR = 'Settings!$B$5'; LA = 'Settings!$B$6'
for r in range(C0, C1 + 1):
    c.cell(r, 9, f'=IF(H{r}<>"",H{r},IF(D{r}="","",IFERROR(VLOOKUP(D{r},Settings!$A${COAT0}:$B${COAT1},2,FALSE),"")))')
    c.cell(r, 10, f'=IF(OR(F{r}="",I{r}=""),"",F{r}+7*I{r})')
    c.cell(r, 11, f'=IF(J{r}="","",ROUND(({ASOF}-J{r})/7,1))')
    c.cell(r, 12, f'=IF(F{r}="","",IF(AND(G{r}<>"",G{r}>={ASOF}),"Booked",IF(J{r}="","Set coat type",IF({ASOF}>J{r}+7*{GR},"Overdue",IF({ASOF}>=J{r},"Due now",IF(J{r}<={ASOF}+{LA},"Due this week","OK"))))))')
    c.cell(r, 13, f'=IF(OR(L{r}="Overdue",L{r}="Due now",L{r}="Due this week"),({ASOF}-J{r})-ROW()/100000,"")')
    c.cell(r, 14, f'=IF(M{r}="","",RANK(M{r},$M${C0}:$M${C1}))')
    for col in range(1, 9): c.cell(r, col).fill = inp; c.cell(r, col).border = box
    for col in range(9, 15): c.cell(r, col).fill = calc; c.cell(r, col).border = box
    c.cell(r, 6).number_format = c.cell(r, 7).number_format = c.cell(r, 10).number_format = 'yyyy-mm-dd'
widths = [22, 14, 16, 40, 14, 12, 14, 16, 12, 12, 16, 14, 11, 7]
for i, w in enumerate(widths, 1): c.column_dimensions[L(i)].width = w
c.freeze_panes = 'C5'
dv = DataValidation(type='list', formula1=f'=Settings!$A${COAT0}:$A${COAT1}', allow_blank=True); c.add_data_validation(dv); dv.add(f'D{C0}:D{C1}')
red = PatternFill('solid', bgColor='F8C9C4'); amb = PatternFill('solid', bgColor='FFE9A8'); grn = PatternFill('solid', bgColor='CDEBD3')
rng = f'L{C0}:L{C1}'
c.conditional_formatting.add(rng, FormulaRule(formula=[f'L{C0}="Overdue"'], fill=red))
c.conditional_formatting.add(rng, FormulaRule(formula=[f'OR(L{C0}="Due now",L{C0}="Due this week")'], fill=amb))
c.conditional_formatting.add(rng, FormulaRule(formula=[f'L{C0}="Booked"'], fill=grn))

# sample data (deterministic)
asof = dt.date(2026, 12, 3)
first = ['Alex', 'Sam', 'Jo', 'Pat', 'Kim', 'Lee', 'Max', 'Ria', 'Tom', 'Zoe']
breeds = [('Poodle', 0), ('Labradoodle', 0), ('Husky', 1), ('Beagle', 3), ('Cocker spaniel', 5), ('Shih tzu', 5), ('Terrier (wire)', 4), ('Golden retriever', 2), ('Maltese', 5), ('Bichon', 0)]
SAMPLE = []
for i in range(40):
    b, ci = breeds[i % len(breeds)]
    coat = COATS[ci][0]
    interval = COATS[ci][1]
    due_off = ((i * 7) % 23) - 14
    last = asof - dt.timedelta(days=7 * (interval + due_off) + (i % 5))
    booked = None
    if i % 6 == 0: booked = asof + dt.timedelta(days=3 + (i % 4) * 5)
    SAMPLE.append(('SAMPLE %s %02d' % (first[i % 10], i + 1), 'SAMPLE dog %02d' % (i + 1), b, coat, '555-01%02d' % i, last, booked, None))
for k, row in enumerate(SAMPLE):
    r = C0 + k
    for col, v in enumerate(row, 1):
        if v is not None: c.cell(r, col, v)

# ---------------- Due list
d = wb.create_sheet('Due list')
d['A1'] = 'Who to message this week'; d['A1'].font = Font(bold=True, size=14)
d['A2'] = '="As of "&TEXT(Settings!B4,"yyyy-mm-dd")&"  |  Overdue: "&COUNTIF(Clients!L%d:L%d,"Overdue")&"  |  Due now: "&COUNTIF(Clients!L%d:L%d,"Due now")&"  |  Due this week: "&COUNTIF(Clients!L%d:L%d,"Due this week")&"  |  Booked: "&COUNTIF(Clients!L%d:L%d,"Booked")' % ((C0, C1) * 4)
d['A3'] = 'Sorted by how late they are (most overdue first). Clients who already have a future booking are left off. Copy the message, edit it and send it yourself; nothing is sent from this file.'
hh = ['#', 'Client', 'Dog', 'Phone', 'Last visit', 'Next due', 'Weeks overdue', 'Status', 'Suggested message']
for i, h in enumerate(hh, 1):
    x = d.cell(5, i, h); x.fill = hdr; x.font = hf
D0 = 6
for n in range(1, NCL + 1):
    r = D0 + n - 1
    d.cell(r, 1, f'=IF(ISNUMBER(MATCH({n},Clients!$N${C0}:$N${C1},0)),{n},"")')
    def look(col): return f'=IF($A{r}="","",INDEX(Clients!${col}${C0}:${col}${C1},MATCH($A{r},Clients!$N${C0}:$N${C1},0)))'
    d.cell(r, 2, look('A')); d.cell(r, 3, look('B')); d.cell(r, 4, look('E')); d.cell(r, 5, look('F')); d.cell(r, 6, look('J')); d.cell(r, 7, look('K')); d.cell(r, 8, look('L'))
    d.cell(r, 9, f'=IF($A{r}="","","Hi "&B{r}&", "&C{r}&" is due for a groom (last visit "&TEXT(E{r},"d mmm")&"). Would you like to book "&IF(H{r}="Overdue","this week","the next available slot")&"?")')
    for col in (5, 6): d.cell(r, col).number_format = 'yyyy-mm-dd'
for i, w in enumerate([5, 24, 18, 14, 12, 12, 16, 14, 90], 1): d.column_dimensions[L(i)].width = w
d.freeze_panes = 'A6'
d.conditional_formatting.add(f'H{D0}:H{D0+NCL-1}', FormulaRule(formula=[f'H{D0}="Overdue"'], fill=red))
d.conditional_formatting.add(f'H{D0}:H{D0+NCL-1}', FormulaRule(formula=[f'OR(H{D0}="Due now",H{D0}="Due this week")'], fill=amb))

# ---------------- Rebooking
g = wb.create_sheet('Rebooking')
g['A1'] = 'Rebooking at checkout'; g['A1'].font = Font(bold=True, size=14)
g['A2'] = 'Log every visit: date, dog, and Y if the owner booked the next visit before leaving, N if not. The monthly table compares your rate with the target on Settings.'
for i, h in enumerate(['Visit date', 'Dog / client (optional)', 'Rebooked at checkout (Y/N)', 'Note'], 1):
    x = g.cell(4, i, h); x.fill = hdr; x.font = hf
dvyn = DataValidation(type='list', formula1='"Y,N"', allow_blank=True); g.add_data_validation(dvyn); dvyn.add(f'C{G0}:C{G1}')
for r in range(G0, G1 + 1):
    for col in range(1, 5): g.cell(r, col).fill = inp; g.cell(r, col).border = box
    g.cell(r, 1).number_format = 'yyyy-mm-dd'
for i, w in enumerate([13, 26, 18, 30], 1): g.column_dimensions[L(i)].width = w
# sample visits (62% Y pattern)
k = 0
for m in range(0, 5):
    for j in range(12):
        day = dt.date(2026, 12, 1) - dt.timedelta(days=30 * m + j * 2 + 1)
        g.cell(G0 + k, 1, day); g.cell(G0 + k, 2, 'SAMPLE dog %02d' % (j + 1)); g.cell(G0 + k, 3, 'Y' if (k * 5) % 8 < 5 else 'N'); g.cell(G0 + k, 4, 'SAMPLE'); k += 1
# monthly summary in columns F:J
for i, h in enumerate(['Month starting', 'Visits', 'Rebooked', 'Rebook %', 'vs target'], 6):
    x = g.cell(4, i, h); x.fill = hdr; x.font = hf
LOGA = f'$A${G0}:$A${G1}'; LOGC = f'$C${G0}:$C${G1}'
for k2 in range(12):
    r = 5 + k2
    g.cell(r, 6, f'=DATE(YEAR(Settings!$B$4),MONTH(Settings!$B$4)-{k2},1)').number_format = 'yyyy-mm'
    g.cell(r, 7, f'=COUNTIFS({LOGA},">="&F{r},{LOGA},"<"&EDATE(F{r},1),{LOGC},"<>")')
    g.cell(r, 8, f'=COUNTIFS({LOGA},">="&F{r},{LOGA},"<"&EDATE(F{r},1),{LOGC},"Y")')
    g.cell(r, 9, f'=IF(G{r}=0,"",H{r}/G{r})').number_format = '0%'
    g.cell(r, 10, f'=IF(I{r}="","",IF(I{r}*100>=Settings!$B$7,"On target","Below target"))')
g['F18'] = 'All logged visits'; g['G18'] = f'=COUNTIFS({LOGC},"<>")'; g['H18'] = f'=COUNTIF({LOGC},"Y")'; g['I18'] = '=IF(G18=0,"",H18/G18)'; g['I18'].number_format = '0%'
g['F18'].font = Font(bold=True)
for col, w in zip('FGHIJ', [16, 9, 11, 11, 14]): g.column_dimensions[col].width = w
g.conditional_formatting.add('J5:J16', FormulaRule(formula=['J5="Below target"'], fill=red))
g.conditional_formatting.add('J5:J16', FormulaRule(formula=['J5="On target"'], fill=grn))

wb.move_sheet('Due list', offset=-1)  # Settings, Due list, Clients, Rebooking
wb._sheets = [wb['Due list'], wb['Clients'], wb['Rebooking'], wb['Settings']]
wb.active = 0
wb.save(OUT)
print('saved', OUT)
