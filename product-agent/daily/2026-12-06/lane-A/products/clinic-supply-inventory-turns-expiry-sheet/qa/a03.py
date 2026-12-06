import sys; from lib import *
OUT = sys.argv[1]; N0, N1 = 5, 204
wb = Workbook(); s = wb.active; s.title = 'Settings'
title(s, 'Clinic Supply Inventory Turns and Expiry Sheet: Settings', 'Yellow = yours to edit. Grey = formulas. Admin and stock management only; no clinical content. Sample items are labelled SAMPLE: delete them before you enter your own.')
rows = [('As-of date override', dt.date(2026, 12, 6), 'Sample data is dated 2026-12-06. CLEAR this cell to use today (TODAY()).'), ('As-of date used', '=IF(B4="",TODAY(),B4)', ''), ('Expiry watch window (days)', 90, 'Example value, change it. Items expiring within this many days are flagged.'), ('Overstock threshold (days on hand)', 180, 'Example value, change it. Items with more days on hand than this are flagged.')]
for i, (a, b, c) in enumerate(rows, 4):
    s.cell(i, 1, a); s.cell(i, 2, b); s.cell(i, 3, c)
s['B4'].number_format = s['B5'].number_format = 'yyyy-mm-dd'
for r in (4, 6, 7): s.cell(r, 2).fill = INP
s['B5'].fill = CALC
s['A9'] = 'Categories (used in the drop-down and the Categories sheet)'; s['A9'].font = Font(bold=True)
for i, c in enumerate(['Pharmacy', 'Retail food', 'Supplies', '', ''], 10): s.cell(i, 1, c or None).fill = INP
s['A16'] = 'Benchmark context (unverified): some vendor blogs quote about 4 to 6 inventory turns for pharmacy and 6 to 8 for retail food. They are not targets. Compare against your own history.'; s['A16'].font = Font(italic=True, color='666666')
s['A17'] = 'Turns = annual cost of goods used / current inventory value (current value stands in for the average). Days on hand = on hand / (monthly usage / 30).'; s['A17'].font = Font(italic=True, color='666666')
s.column_dimensions['A'].width = 42; s.column_dimensions['B'].width = 16; s.column_dimensions['C'].width = 90
AS = 'Settings!$B$5'; WIN = 'Settings!$B$6'; OVR = 'Settings!$B$7'
it = wb.create_sheet('Items'); title(it, 'Items', 'Enter one row per stock item in the yellow columns. Capacity 200 rows.')
H = ['SKU', 'Item', 'Category', 'Unit cost', 'Unit price', 'On hand', 'Monthly usage', 'Reorder point', 'Order qty', 'Expiry date', 'Inventory value', 'Annual cost used', 'Days on hand', 'Reorder?', 'Days to expiry', 'Expiry flag', 'Overstock?', 'Margin %', 'Expiry key', 'Expiry rank', 'Overstock key', 'Overstock rank', 'Reorder key', 'Reorder rank']
header(it, 4, H, [10, 28, 13, 10, 10, 9, 10, 10, 9, 12, 12, 12, 10, 10, 10, 11, 11, 9, 9, 8, 9, 8, 9, 8], 44)
for r in range(N0, N1 + 1):
    f = {11: f'=IF(OR(F{r}="",D{r}=""),"",F{r}*D{r})', 12: f'=IF(OR(G{r}="",D{r}=""),"",G{r}*12*D{r})', 13: f'=IF(AND(F{r}<>"",N(G{r})>0),F{r}/(G{r}/30),"")',
         14: f'=IF(AND(B{r}<>"",F{r}<>"",H{r}<>""),IF(F{r}<=H{r},"REORDER",""),"")', 15: f'=IF(J{r}="","",J{r}-{AS})', 16: f'=IF(O{r}="","",IF(O{r}<0,"EXPIRED",IF(O{r}<={WIN},"EXPIRING","")))',
         17: f'=IF(M{r}="","",IF(M{r}>{OVR},"OVERSTOCK",""))', 18: f'=IF(AND(N(E{r})>0,D{r}<>""),(E{r}-D{r})/E{r},"")',
         19: f'=IF(OR(P{r}="EXPIRED",P{r}="EXPIRING"),O{r}+ROW()/100000,"")', 20: f'=IF(S{r}="","",RANK(S{r},$S${N0}:$S${N1},1))',
         21: f'=IF(Q{r}="OVERSTOCK",M{r}+ROW()/100000,"")', 22: f'=IF(U{r}="","",RANK(U{r},$U${N0}:$U${N1},0))',
         23: f'=IF(N{r}="REORDER",ROW(),"")', 24: f'=IF(W{r}="","",RANK(W{r},$W${N0}:$W${N1},1))'}
    for c, v in f.items(): it.cell(r, c, v)
style_inputs(it, N0, N1, 1, 10); style_calc(it, N0, N1, 11, 24); datefmt(it, 10, N0, N1)
for r in range(N0, N1 + 1): it.cell(r, 18).number_format = '0%'; it.cell(r, 13).number_format = '0.0'; it.cell(r, 11).number_format = it.cell(r, 12).number_format = '#,##0.00'
dv = DataValidation(type='list', formula1='=Settings!$A$10:$A$14', allow_blank=True); it.add_data_validation(dv); dv.add(f'C{N0}:C{N1}')
it.freeze_panes = 'C5'
it.conditional_formatting.add(f'P{N0}:P{N1}', FormulaRule(formula=[f'P{N0}="EXPIRED"'], fill=RED)); it.conditional_formatting.add(f'P{N0}:P{N1}', FormulaRule(formula=[f'P{N0}="EXPIRING"'], fill=AMB))
it.conditional_formatting.add(f'N{N0}:N{N1}', FormulaRule(formula=[f'N{N0}="REORDER"'], fill=AMB)); it.conditional_formatting.add(f'Q{N0}:Q{N1}', FormulaRule(formula=[f'Q{N0}="OVERSTOCK"'], fill=AMB))
# sample
import random; random.seed(7)
names = [('Pharmacy', ['Antibiotic tablets', 'Anti-inflammatory chews', 'Ear cleaner', 'Flea and tick chews', 'Heartworm preventive', 'Eye ointment', 'Wound spray', 'Probiotic paste', 'Dewormer', 'Joint supplement']), ('Retail food', ['Adult dog food 12kg', 'Puppy food 6kg', 'Cat food 4kg', 'Senior cat food 2kg', 'Dental diet 8kg', 'Weight diet 6kg', 'Treats pouch', 'Chew sticks']), ('Supplies', ['Syringes 3ml (box)', 'Gloves M (box)', 'Gauze rolls', 'Bandage tape', 'Collars', 'Leashes', 'Litter 10kg', 'Cleaning wipes', 'Towels', 'Specimen pots'])]
k = 0
for cat, lst in names:
    for nm in lst:
        r = N0 + k; cost = round(random.uniform(3, 60), 2); usage = random.choice([2, 4, 6, 10, 20, 30])
        onh = random.choice([usage // 2 or 1, usage, usage * 2, usage * 5, usage * 9]); rp = max(1, usage // 2)
        exp = dt.date(2026, 12, 6) + dt.timedelta(days=random.choice([-20, 15, 45, 80, 120, 200, 300, 400])) if cat != 'Supplies' or k % 3 == 0 else None
        vals = ['SAMPLE-%03d' % (k + 1), 'SAMPLE ' + nm, cat, cost, round(cost * random.uniform(1.4, 2.2), 2), onh, usage, rp, usage * 2, exp]
        for c, v in enumerate(vals, 1):
            if v is not None: it.cell(r, c, v)
        k += 1
# categories
ct = wb.create_sheet('Categories'); title(ct, 'By category', 'Value, turns and days on hand per category, from the Items sheet.')
header(ct, 4, ['Category', 'Items', 'Inventory value', 'Annual cost used', 'Turns per year', 'Days on hand', 'Items to reorder', 'Expired / expiring'], [20, 9, 16, 16, 14, 13, 14, 16])
IR = lambda col: f'Items!${col}${N0}:${col}${N1}'
for i in range(5):
    r = 5 + i; a = f'Settings!A{10+i}'
    ct.cell(r, 1, f'=IF({a}="","",{a})')
    ct.cell(r, 2, f'=IF(A{r}="","",COUNTIFS({IR("C")},A{r},{IR("B")},"<>"))'); ct.cell(r, 3, f'=IF(A{r}="","",SUMIFS({IR("K")},{IR("C")},A{r}))'); ct.cell(r, 4, f'=IF(A{r}="","",SUMIFS({IR("L")},{IR("C")},A{r}))')
    ct.cell(r, 5, f'=IF(OR(A{r}="",N(C{r})<=0),"",D{r}/C{r})'); ct.cell(r, 6, f'=IF(OR(A{r}="",N(D{r})<=0),"",C{r}/(D{r}/365))')
    ct.cell(r, 7, f'=IF(A{r}="","",COUNTIFS({IR("C")},A{r},{IR("N")},"REORDER"))'); ct.cell(r, 8, f'=IF(A{r}="","",COUNTIFS({IR("C")},A{r},{IR("P")},"EXPIR*"))')
ct['A10'] = 'All items'; ct['B10'] = f'=COUNTIFS({IR("B")},"<>")'; ct['C10'] = f'=SUM({IR("K")})'; ct['D10'] = f'=SUM({IR("L")})'; ct['E10'] = '=IF(N(C10)<=0,"",D10/C10)'; ct['F10'] = '=IF(N(D10)<=0,"",C10/(D10/365))'; ct['G10'] = f'=COUNTIF({IR("N")},"REORDER")'; ct['H10'] = f'=COUNTIF({IR("P")},"EXPIR*")'
for c in 'ABCDEFGH': ct[c + '10'].font = Font(bold=True)
style_calc(ct, 5, 10, 1, 8)
for r in range(5, 11): ct.cell(r, 3).number_format = ct.cell(r, 4).number_format = '#,##0.00'; ct.cell(r, 5).number_format = '0.0'; ct.cell(r, 6).number_format = '0'
# watch
w = wb.create_sheet('Watch'); title(w, 'Watch lists', 'Sorted lists built with helper ranks (no dynamic arrays), so they work in Excel and Google Sheets.')
header(w, 4, ['#', 'Expiring or expired', 'Days to expiry', 'On hand', '', 'Most overstocked', 'Days on hand', 'Value tied up', '', 'To reorder', 'On hand', 'Order qty'], [5, 30, 12, 9, 3, 30, 12, 12, 3, 30, 9, 10])
def pick(rank_col, col, n, r): return f'=IFERROR(INDEX({IR(col)},MATCH($A{r},{IR(rank_col)},0)),"")'
for n in range(1, 31):
    r = 4 + n; w.cell(r, 1, n)
    w.cell(r, 2, pick('T', 'B', n, r)); w.cell(r, 3, pick('T', 'O', n, r)); w.cell(r, 4, pick('T', 'F', n, r))
    w.cell(r, 6, pick('V', 'B', n, r)); w.cell(r, 7, pick('V', 'M', n, r)); w.cell(r, 8, pick('V', 'K', n, r))
    w.cell(r, 10, pick('X', 'B', n, r)); w.cell(r, 11, pick('X', 'F', n, r)); w.cell(r, 12, pick('X', 'I', n, r))
    w.cell(r, 7).number_format = '0'; w.cell(r, 8).number_format = '#,##0.00'
ins = wb.create_sheet('Instructions'); title(ins, 'How to use')
for i, t in enumerate(['1. Settings: clear the as-of override cell to use today, set the expiry window, the overstock threshold and your categories.', '2. Items: delete the SAMPLE rows, then enter your items (cost, price, on hand, monthly usage, reorder point, order quantity, expiry date).', '3. Categories shows value, turns and days on hand. Watch lists the items to act on this week.', '4. Turns use current inventory value as the average. For a better figure, use average stock over the year.', '5. Benchmarks are unverified context only. This is a stock-management aid, not clinical, legal or accounting advice. Check expiry dates on the physical product.'], 3): ins.cell(i, 1, t)
ins.column_dimensions['A'].width = 140
wb._sheets = [wb['Instructions'], wb['Items'], wb['Categories'], wb['Watch'], wb['Settings']]; wb.active = 1
wb.save(OUT); print('saved', OUT)
