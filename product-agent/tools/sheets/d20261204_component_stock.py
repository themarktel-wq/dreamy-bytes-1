# python3 d20261204_component_stock.py <out.xlsx>   Component Stock and Piece Cost Sheet (live formulas, openpyxl)
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
out = sys.argv[1]; G = '7C3AED'
wb = Workbook(); H = Font(bold=True, color='FFFFFF'); HF = PatternFill('solid', fgColor=G); INP = PatternFill('solid', fgColor='FEF9C3'); CALC = PatternFill('solid', fgColor='F3F4F6')
thin = Side(style='thin', color='D1D5DB'); BD = Border(left=thin, right=thin, top=thin, bottom=thin)
def hdr(ws, row, labels):
    for i, t in enumerate(labels, 1):
        c = ws.cell(row, i, t); c.font = H; c.fill = HF; c.alignment = Alignment(wrap_text=True, vertical='center', horizontal='center'); c.border = BD
    ws.row_dimensions[row].height = 34
def title(ws, t, sub=None):
    ws['A1'] = t; ws['A1'].font = Font(bold=True, size=14, color=G)
    if sub: ws['A2'] = sub; ws['A2'].font = Font(italic=True, color='6B7280')
C0, C1 = 5, 104     # components rows
P0, P1 = 5, 24      # pieces rows
B0, B1 = 5, 204     # bom rows
# ---------- README
r = wb.active; r.title = 'README'
L = ['Component Stock and Piece Cost Sheet', '',
 'Log every bead, finding, chain length and sheet of metal ONCE. Build each piece from those components. Every piece cost, stock value and reorder quantity then comes from that one list.', '',
 'How to use (yellow cells are yours to edit, grey cells are formulas)',
 '1. Components: one row per component. SKU is your own number (C001, C002...). Unit cost = what one unit costs you. Qty on hand = what you counted. Reorder point = the level you want to stay above. Up to 100 components (rows 5-104).',
 '2. Pieces: one row per finished piece with its retail price and, if you want a make plan, the quantity you plan to make. Up to 20 pieces.',
 '3. BOM: one line per component used in a piece: pick the piece, pick the component SKU, type the quantity used per piece. Unit cost, line cost and the make-plan need fill in. Up to 200 lines.',
 '4. Pieces now shows cost per piece and margin. Reorder shows, for the make plan, what you need, what you are short of and how much to order to get back up to your reorder point after making the plan, with cost, supplier and lead days.',
 '5. Summary: total stock value, number of low-stock components, plan order cost and order cost by supplier (type your supplier names in the yellow cells).',
 '6. Stock take: print it, count, write the count in the Counted column and see differences.', '',
 'Rules used',
 '- Order quantity = reorder point + needed for the plan - qty on hand, never below zero (so you end the plan at or above your reorder point).',
 '- Shortage = needed - qty on hand when positive (what you cannot make without buying).',
 '- A component is LOW when qty on hand is at or below its reorder point.', '',
 'Honest notes',
 '- The 40 sample components, 8 sample pieces, prices and quantities are made up for illustration. Replace them with your own.',
 '- Tested by recalculating in LibreOffice and comparing with an independent calculation. Not opened in every version of Excel or Google Sheets. No macros, no dynamic arrays.',
 '- Costs are only what you type. Labour, packaging and overhead are not added unless you list them as components.']
for i, t in enumerate(L, 1):
    c = r.cell(i, 1, t); c.alignment = Alignment(wrap_text=True, vertical='top')
r['A1'].font = Font(bold=True, size=16, color=G); r.column_dimensions['A'].width = 115
for i in (5, 12, 17): r.cell(i, 1).font = Font(bold=True)
# ---------- data (sample)
cats = ['Beads', 'Findings', 'Chain', 'Metal', 'Stones', 'Packaging']
catn = [10, 10, 6, 4, 6, 4]
comps = []
i = 0
for cat, n in zip(cats, catn):
    for k in range(n):
        comps.append(dict(sku=f'C{i+1:03d}', name=f'{cat[:-1] if cat.endswith("s") else cat} item {k+1} (sample)', cat=cat, bin=f'{cat[0]}{i%5+1}',
                          cost=round(0.05 + ((i * 37) % 23) / 10, 2), qty=(i * 13) % 60 + 5, rp=(i * 7) % 25 + 5, sup=f'Supplier {"ABCD"[i%4]}', lead=5 + (i % 4) * 5)); i += 1
pieces = [(f'Piece {p+1} (sample)', [20, 35, 12, 48, 28, 60, 18, 75][p]) for p in range(8)]
plan = {0: 20, 2: 15, 5: 30}
bom = []
for p in range(8):
    for k in range(3 + p % 3):
        bom.append((p, (p * 5 + k * 3) % 40, 1 + (p + k) % 4))
# ---------- Components
c = wb.create_sheet('Components'); title(c, 'Components (log each one once)', 'Yellow = you type. Up to 100 rows. SKU must be unique.')
hdr(c, 4, ['SKU', 'Name', 'Category', 'Bin', 'Unit cost', 'Qty on hand', 'Reorder point', 'Supplier', 'Lead days', 'Stock value', 'Status'])
for k in range(C1 - C0 + 1):
    rr = C0 + k
    if k < len(comps):
        d = comps[k]
        for j, v in enumerate([d['sku'], d['name'], d['cat'], d['bin'], d['cost'], d['qty'], d['rp'], d['sup'], d['lead']], 1): c.cell(rr, j, v)
    for j in range(1, 10): c.cell(rr, j).fill = INP; c.cell(rr, j).border = BD
    c.cell(rr, 5).number_format = '0.00'
    c.cell(rr, 10, f'=IF(A{rr}="","",E{rr}*F{rr})').number_format = '0.00'
    c.cell(rr, 11, f'=IF(A{rr}="","",IF(F{rr}<=G{rr},"LOW","ok"))')
    for j in (10, 11): c.cell(rr, j).fill = CALC; c.cell(rr, j).border = BD
for col, w in zip('ABCDEFGHIJK', [9, 30, 12, 7, 10, 10, 10, 13, 9, 11, 8]): c.column_dimensions[col].width = w
c.freeze_panes = 'C5'; c.auto_filter.ref = f'A4:K{C1}'
c.conditional_formatting.add(f'A{C0}:K{C1}', FormulaRule(formula=[f'$K{C0}="LOW"'], fill=PatternFill('solid', bgColor='FECACA', fgColor='FECACA')))
# ---------- Pieces
p = wb.create_sheet('Pieces'); title(p, 'Pieces: cost and margin', 'Cost comes from the BOM. Qty to make drives the Reorder sheet. Up to 20 pieces.')
hdr(p, 4, ['Piece', 'Retail price', 'Qty to make (plan)', 'Cost per piece', 'Margin $', 'Margin %', 'BOM lines'])
for k in range(P1 - P0 + 1):
    rr = P0 + k
    if k < len(pieces): p.cell(rr, 1, pieces[k][0]); p.cell(rr, 2, pieces[k][1]); p.cell(rr, 3, plan.get(k, 0))
    for j in (1, 2, 3): p.cell(rr, j).fill = INP; p.cell(rr, j).border = BD
    p.cell(rr, 4, f'=IF(A{rr}="","",ROUND(SUMIF(BOM!$A${B0}:$A${B1},A{rr},BOM!$F${B0}:$F${B1}),2))')
    p.cell(rr, 5, f'=IF(OR(A{rr}="",B{rr}=""),"",B{rr}-D{rr})')
    p.cell(rr, 6, f'=IF(OR(A{rr}="",B{rr}="",B{rr}=0),"",(B{rr}-D{rr})/B{rr})')
    p.cell(rr, 7, f'=IF(A{rr}="","",COUNTIF(BOM!$A${B0}:$A${B1},A{rr}))')
    for j in range(2, 6): p.cell(rr, j).number_format = '0.00'
    p.cell(rr, 6).number_format = '0.0%'
    for j in range(4, 8): p.cell(rr, j).fill = CALC; p.cell(rr, j).border = BD
for col, w in zip('ABCDEFG', [30, 12, 14, 14, 11, 11, 10]): p.column_dimensions[col].width = w
p.conditional_formatting.add(f'F{P0}:F{P1}', FormulaRule(formula=[f'AND(ISNUMBER(F{P0}),F{P0}<0.3)'], fill=PatternFill('solid', bgColor='FEF3C7', fgColor='FEF3C7')))
# ---------- BOM
b = wb.create_sheet('BOM'); title(b, 'Bill of materials: one line per component per piece', 'Pick the piece and the SKU, type the qty per piece. Up to 200 lines.')
hdr(b, 4, ['Piece', 'Component SKU', 'Qty per piece', 'Component', 'Unit cost', 'Line cost', 'Plan qty (pieces)', 'Needed for plan'])
for k in range(B1 - B0 + 1):
    rr = B0 + k
    if k < len(bom):
        pi, ci, q = bom[k]; b.cell(rr, 1, pieces[pi][0]); b.cell(rr, 2, comps[ci]['sku']); b.cell(rr, 3, q)
    for j in (1, 2, 3): b.cell(rr, j).fill = INP; b.cell(rr, j).border = BD
    b.cell(rr, 4, f'=IF(B{rr}="","",IFERROR(INDEX(Components!$B${C0}:$B${C1},MATCH(B{rr},Components!$A${C0}:$A${C1},0)),"? SKU not found"))')
    b.cell(rr, 5, f'=IF(B{rr}="","",IFERROR(INDEX(Components!$E${C0}:$E${C1},MATCH(B{rr},Components!$A${C0}:$A${C1},0)),0))')
    b.cell(rr, 6, f'=IF(B{rr}="","",C{rr}*E{rr})')
    b.cell(rr, 7, f'=IF(A{rr}="","",IFERROR(INDEX(Pieces!$C${P0}:$C${P1},MATCH(A{rr},Pieces!$A${P0}:$A${P1},0)),0))')
    b.cell(rr, 8, f'=IF(B{rr}="","",C{rr}*G{rr})')
    for j in (5, 6): b.cell(rr, j).number_format = '0.00'
    for j in range(4, 9): b.cell(rr, j).fill = CALC; b.cell(rr, j).border = BD
for col, w in zip('ABCDEFGH', [28, 14, 11, 30, 10, 10, 13, 13]): b.column_dimensions[col].width = w
b.freeze_panes = 'A5'
b.conditional_formatting.add(f'D{B0}:D{B1}', FormulaRule(formula=[f'D{B0}="? SKU not found"'], fill=PatternFill('solid', bgColor='FECACA', fgColor='FECACA')))
dv1 = DataValidation(type='list', formula1=f'=Pieces!$A${P0}:$A${P1}', allow_blank=True); b.add_data_validation(dv1); dv1.add(f'A{B0}:A{B1}')
dv2 = DataValidation(type='list', formula1=f'=Components!$A${C0}:$A${C1}', allow_blank=True); b.add_data_validation(dv2); dv2.add(f'B{B0}:B{B1}')
# ---------- Reorder
o = wb.create_sheet('Reorder'); title(o, 'Make plan: needs, shortages and reorder list', 'Filter column H "Order qty" for values above 0, then sort by Supplier. Nothing to type here.')
hdr(o, 4, ['SKU', 'Component', 'Bin', 'Qty on hand', 'Needed for plan', 'Shortage for plan', 'Reorder point', 'Order qty', 'Unit cost', 'Order cost', 'Supplier', 'Lead days', 'Lead if ordering'])
for k in range(C1 - C0 + 1):
    rr = C0 + k; cr = C0 + k
    o.cell(rr, 1, f'=IF(Components!A{cr}="","",Components!A{cr})'); o.cell(rr, 2, f'=IF(A{rr}="","",Components!B{cr})'); o.cell(rr, 3, f'=IF(A{rr}="","",Components!D{cr})')
    o.cell(rr, 4, f'=IF(A{rr}="","",Components!F{cr})')
    o.cell(rr, 5, f'=IF(A{rr}="","",SUMIF(BOM!$B${B0}:$B${B1},A{rr},BOM!$H${B0}:$H${B1}))')
    o.cell(rr, 6, f'=IF(A{rr}="","",MAX(0,E{rr}-D{rr}))'); o.cell(rr, 7, f'=IF(A{rr}="","",Components!G{cr})')
    o.cell(rr, 8, f'=IF(A{rr}="","",MAX(0,G{rr}+E{rr}-D{rr}))'); o.cell(rr, 9, f'=IF(A{rr}="","",Components!E{cr})')
    o.cell(rr, 10, f'=IF(A{rr}="","",H{rr}*I{rr})'); o.cell(rr, 11, f'=IF(A{rr}="","",Components!H{cr})'); o.cell(rr, 12, f'=IF(A{rr}="","",Components!I{cr})'); o.cell(rr, 13, f'=IF(A{rr}="",0,IF(H{rr}>0,L{rr},0))')
    for j in (9, 10): o.cell(rr, j).number_format = '0.00'
    for j in range(1, 14): o.cell(rr, j).border = BD
for col, w in zip('ABCDEFGHIJKLM', [9, 30, 7, 10, 11, 11, 10, 10, 9, 11, 13, 9, 11]): o.column_dimensions[col].width = w
o.freeze_panes = 'C5'; o.auto_filter.ref = f'A4:M{C1}'
o.conditional_formatting.add(f'A{C0}:L{C1}', FormulaRule(formula=[f'AND(ISNUMBER($F{C0}),$F{C0}>0)'], fill=PatternFill('solid', bgColor='FECACA', fgColor='FECACA')))
o.conditional_formatting.add(f'A{C0}:L{C1}', FormulaRule(formula=[f'AND(ISNUMBER($H{C0}),$H{C0}>0,$F{C0}=0)'], fill=PatternFill('solid', bgColor='FEF3C7', fgColor='FEF3C7')))
# ---------- Summary
s = wb.create_sheet('Summary'); title(s, 'Summary')
rows = [('Total stock value', f'=SUM(Components!J{C0}:J{C1})', '0.00'), ('Components counted', f'=COUNTIF(Components!A{C0}:A{C1},"?*")', '0'), ('Components at or below reorder point (LOW)', f'=COUNTIF(Components!K{C0}:K{C1},"LOW")', '0'),
        ('Plan: components you are short of', f'=COUNTIF(Reorder!F{C0}:F{C1},">0")', '0'), ('Plan: components to order (lines)', f'=COUNTIF(Reorder!H{C0}:H{C1},">0")', '0'), ('Plan: total order cost', f'=SUM(Reorder!J{C0}:J{C1})', '0.00'),
        ('Plan: total cost of pieces to make', f'=SUMPRODUCT(Pieces!C{P0}:C{P1},Pieces!D{P0}:D{P1})', '0.00')]
for i, (lab, f, nf) in enumerate(rows, 3):
    s.cell(i, 1, lab).font = Font(bold=True); s.cell(i, 2, f).number_format = nf
s['A12'] = 'Order cost by supplier (type supplier names exactly as in Components)'; s['A12'].font = Font(bold=True, color=G)
for j, t in enumerate(['Supplier', 'Lines to order', 'Order cost', 'Longest lead (days)'], 1):
    cc = s.cell(13, j, t); cc.font = H; cc.fill = HF
for k in range(8):
    rr = 14 + k
    if k < 4: s.cell(rr, 1, f'Supplier {"ABCD"[k]}')
    s.cell(rr, 1).fill = INP
    s.cell(rr, 2, f'=IF(A{rr}="","",COUNTIFS(Reorder!$K${C0}:$K${C1},A{rr},Reorder!$H${C0}:$H${C1},">0"))')
    s.cell(rr, 3, f'=IF(A{rr}="","",SUMIF(Reorder!$K${C0}:$K${C1},A{rr},Reorder!$J${C0}:$J${C1}))').number_format = '0.00'
    s.cell(rr, 4, f'=IF(A{rr}="","",SUMPRODUCT(MAX((Reorder!$K${C0}:$K${C1}=A{rr})*Reorder!$M${C0}:$M${C1})))')
s['A23'] = 'Check: supplier totals match the plan total'; s['B23'] = '=IF(ABS(SUM(C14:C21)-B8)<0.005,"ok","a supplier is missing or misspelled")'
s.column_dimensions['A'].width = 52
for col in 'BCD': s.column_dimensions[col].width = 18
# ---------- Stock take
t = wb.create_sheet('Stock take'); title(t, 'Stock take: print, count, write the count in Counted', 'Counted is yellow. Difference = Counted - Expected.')
hdr(t, 4, ['SKU', 'Component', 'Bin', 'Expected qty', 'Counted', 'Difference'])
for k in range(C1 - C0 + 1):
    rr = C0 + k
    t.cell(rr, 1, f'=IF(Components!A{rr}="","",Components!A{rr})'); t.cell(rr, 2, f'=IF(A{rr}="","",Components!B{rr})'); t.cell(rr, 3, f'=IF(A{rr}="","",Components!D{rr})'); t.cell(rr, 4, f'=IF(A{rr}="","",Components!F{rr})')
    t.cell(rr, 5).fill = INP; t.cell(rr, 6, f'=IF(OR(A{rr}="",E{rr}=""),"",E{rr}-D{rr})')
    for j in range(1, 7): t.cell(rr, j).border = BD
for col, w in zip('ABCDEF', [9, 34, 8, 13, 12, 12]): t.column_dimensions[col].width = w
t.conditional_formatting.add(f'F{C0}:F{C1}', FormulaRule(formula=[f'AND(ISNUMBER(F{C0}),F{C0}<>0)'], fill=PatternFill('solid', bgColor='FECACA', fgColor='FECACA')))
t.page_setup.orientation = 'portrait'; t.page_setup.fitToWidth = 1; t.page_setup.fitToHeight = 0; t.sheet_properties.pageSetUpPr.fitToPage = True; t.print_title_rows = '4:4'
wb.move_sheet('Summary', offset=-5)
wb.save(out)
