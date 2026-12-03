"""Builds Material-Price-Shock-Sheet.xlsx with the shared sheets framework (tools/sheets/xl.py).  Run: python3 build_xlsx.py"""
import os, sys, json, datetime as dtm
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '../../../../../../tools/sheets')))
from xl import *

OUT = os.path.abspath(os.path.join(HERE, '..'))
FILE = os.path.join(OUT, 'Material-Price-Shock-Sheet.xlsx')
b = Book('material-price-shock', 'Material Price Shock Sheet', '#b45309', 24,
         'Change one supplier price and see every product re-costed, with the list of products that fall below your target margin')
b.start('A workbook for makers (candles, soap, jewellery, textiles and similar) with 10 to 60 products and up to 100 materials. List your materials with pack price, pack quantity and waste, write each product\'s recipe, and enter labour, overhead, packaging and prices. The Costing sheet gives the full cost of goods per unit and the margin at retail and wholesale price. On the Shock sheet you type a material and a new pack price (or a percentage rise) and every product that uses it is re-costed at once, with a reprice list showing which products drop below your target margin and the price each would need.',
        ['On the Materials sheet list each material: an ID you choose (for example M01), name, unit, pack price, pack quantity and waste %. The unit cost (price / (quantity x (1 - waste))) fills itself.',
         'On the Products sheet list each product with batch yield (units per batch), labour minutes per batch, wage per hour, overhead (an amount per unit, a percent of materials, or both), packaging per unit, retail price, wholesale price and your target margin.',
         'On the Recipes sheet write one line per material used by a product: the product name (exactly as on Products), the material ID and the quantity per batch.',
         'Read the Costing sheet: materials, labour, overhead and packaging per unit, total cost, retail and wholesale margin, the price needed for your target and a flag.',
         'On the Shock sheet enter up to three materials with a new pack price or a percentage rise. Read the reprice list and the table of every product before and after. Clear the shock cells to go back to today\'s prices.'],
        ['Sample data is fictional (marked SAMPLE) and the sample shock is a 20% rise in soy wax so you can see the effect: clear it to start.',
         'Total cost per unit = materials per unit + labour per unit + overhead per unit + packaging per unit. Margin = (price - cost) / price. Price needed for a target margin = cost / (1 - target).',
         'The wholesale "at least 2 x cost" column is only a reference check against the common keystone rule of thumb: it is not a recommendation.',
         'No dynamic-array functions are used (works in Excel 2016 and later, Google Sheets and LibreOffice). Capacity: 100 materials, 300 recipe lines, 60 products.'])

NM, NR, NP = 100, 300, 60
M0, M1 = 6, 6 + NM - 1
R0, R1 = 6, 6 + NR - 1
P0, P1 = 6, 6 + NP - 1

# ---------------- sample data
MATS = [  # id, name, unit, pack price, pack qty, waste, supplier, updated
    ['M01', 'Soy wax (SAMPLE)', 'kg', 38, 5, 0.05, 'Supplier A (SAMPLE)', dtm.date(2026, 11, 3)], ['M02', 'Cotton wick (SAMPLE)', 'pcs', 30, 100, 0, 'Supplier A (SAMPLE)', dtm.date(2026, 11, 3)],
    ['M03', 'Glass jar 8oz (SAMPLE)', 'pcs', 90, 60, 0, 'Supplier B (SAMPLE)', dtm.date(2026, 10, 20)], ['M04', 'Fragrance oil (SAMPLE)', 'ml', 24, 250, 0.02, 'Supplier A (SAMPLE)', dtm.date(2026, 11, 3)],
    ['M05', 'Travel tin (SAMPLE)', 'pcs', 45, 50, 0, 'Supplier B (SAMPLE)', dtm.date(2026, 10, 20)], ['M06', 'Soap base (SAMPLE)', 'kg', 28, 2, 0.03, 'Supplier C (SAMPLE)', dtm.date(2026, 9, 14)],
    ['M07', 'Essential oil (SAMPLE)', 'ml', 12, 30, 0, 'Supplier C (SAMPLE)', dtm.date(2026, 9, 14)], ['M08', 'Paper wrap (SAMPLE)', 'pcs', 8, 100, 0, 'Supplier D (SAMPLE)', dtm.date(2026, 8, 2)],
    ['M09', 'Gift box (SAMPLE)', 'pcs', 36, 20, 0, 'Supplier D (SAMPLE)', dtm.date(2026, 8, 2)], ['M10', 'Silver wire (SAMPLE)', 'm', 40, 10, 0.08, 'Supplier E (SAMPLE)', dtm.date(2026, 11, 10)],
    ['M11', 'Ear backs (SAMPLE)', 'pcs', 12, 200, 0, 'Supplier E (SAMPLE)', dtm.date(2026, 11, 10)], ['M12', 'Glass beads (SAMPLE)', 'pcs', 18, 500, 0, 'Supplier E (SAMPLE)', dtm.date(2026, 11, 10)]]
PRODS = [  # name, yield, labour min, wage, overhead per unit, overhead %, packaging, retail, wholesale, target
    ['Soy candle 8oz (SAMPLE)', 10, 100, 18, 0.50, None, 0.70, 24, 12, 0.60], ['Scented candle 8oz (SAMPLE)', 10, 110, 18, 0.50, None, 0.70, 28, 14, 0.64],
    ['Travel tin candle (SAMPLE)', 12, 80, 18, 0.30, None, 0.40, 14, 7, 0.66], ['Soap bar (SAMPLE)', 12, 60, 18, None, 0.10, 0.20, 8, 4, 0.55],
    ['Soap gift set (SAMPLE)', 6, 50, 18, None, 0.10, 0.40, 18, 9, 0.55], ['Silver stud earrings (SAMPLE)', 8, 80, 18, 0.25, None, 0.50, 22, 11, 0.60],
    ['Beaded bracelet (SAMPLE)', 10, 90, 18, 0.25, None, 0.50, 20, 10, 0.60], ['Candle and soap gift set (SAMPLE)', 6, 75, 18, 0.40, None, 0.60, 32, 16, 0.55]]
REC = {0: [('M01', 2.5), ('M02', 10), ('M03', 10)], 1: [('M01', 2.5), ('M02', 10), ('M03', 10), ('M04', 150)], 2: [('M01', 1.2), ('M02', 12), ('M05', 12)], 3: [('M06', 1.8), ('M07', 20), ('M08', 12)],
       4: [('M06', 1.5), ('M07', 15), ('M09', 6), ('M08', 18)], 5: [('M10', 0.8), ('M11', 16)], 6: [('M12', 300), ('M10', 1.5)], 7: [('M01', 1.0), ('M02', 6), ('M03', 6), ('M06', 0.6), ('M09', 6)]}
RECIPES = [[PRODS[i][0], mid, q] for i in sorted(REC) for mid, q in REC[i]]
SHOCK = [['M01', None, 0.20], [None, None, None], [None, None, None]]

# ---------------- Materials
MT = b.sheet('Materials'); b.banner(MT, 'Materials', 'One line per material. The unit cost includes waste', 1)
mf = {6: '=IF(OR(A{r}="",D{r}="",E{r}=""),"",IF(E{r}*(1-N(F{r}))>0,D{r}/(E{r}*(1-N(F{r}))),""))'}
m0, m1 = b.table(MT, 5, 1, ['ID', 'Material', 'Unit', 'Pack price', 'Pack quantity', 'Waste %', 'Unit cost (with waste)', 'Supplier', 'Last updated'], MATS[:0] + [[x[0], x[1], x[2], x[3], x[4], x[5], None, x[6], x[7]] for x in MATS],
                 [8, 28, 8, 11, 11, 9, 14, 22, 13], {3: MONEY, 4: '#,##0.##', 5: PCT, 6: '$#,##0.0000', 8: DATE}, mf, extra=NM - len(MATS))
assert (m0, m1) == (M0, M1)
MT.row_dimensions[5].height = 40; MT.freeze_panes = 'C6'

# ---------------- Recipes
RC = b.sheet('Recipes'); b.banner(RC, 'Recipes', 'One line per material used by a product. The product name must match the Products sheet', 1)
rf = {3: '=IF(OR(B{r}="",C{r}=""),"",IFERROR(C{r}*INDEX(Materials!$G$%d:$G$%d,MATCH(B{r},Materials!$A$%d:$A$%d,0)),"Check material ID"))' % (M0, M1, M0, M1),
      4: '=IF(ISNUMBER(D{r}),IFERROR(IF(COUNTIF(Shock!$A$6:$A$8,B{r})>0,C{r}*INDEX(Shock!$E$6:$E$8,MATCH(B{r},Shock!$A$6:$A$8,0)),D{r}),D{r}),"")'}
r0, r1 = b.table(RC, 5, 1, ['Product', 'Material ID', 'Quantity per batch', 'Material cost per batch', 'Cost per batch after the shock'], RECIPES, [34, 12, 14, 16, 18], {2: '#,##0.##', 3: MONEY, 4: MONEY}, rf, extra=NR - len(RECIPES),
                 validations={1: '=Materials!$A$%d:$A$%d' % (M0, M1)})
assert (r0, r1) == (R0, R1)
RC.row_dimensions[5].height = 40; RC.freeze_panes = 'A6'

# ---------------- Products
PR = b.sheet('Products'); b.banner(PR, 'Products', 'Batch yield, labour, overhead, packaging, prices and your target margin', 1)
p0, p1 = b.table(PR, 5, 1, ['Product', 'Batch yield (units)', 'Labour minutes per batch', 'Wage per hour', 'Overhead per unit', 'Overhead % of materials', 'Packaging per unit', 'Retail price', 'Wholesale price', 'Target margin (retail)'], PRODS,
                 [34, 10, 12, 10, 11, 12, 11, 10, 11, 11], {1: '0', 2: '0', 3: MONEY, 4: MONEY, 5: PCT, 6: MONEY, 7: MONEY, 8: MONEY, 9: PCT}, None, extra=NP - len(PRODS))
assert (p0, p1) == (P0, P1)
PR.row_dimensions[5].height = 48; PR.freeze_panes = 'B6'

# ---------------- Costing
CS = b.sheet('Costing'); b.banner(CS, 'Costing', 'Cost of goods per unit, margins and the price each product needs', 1)
RECA, RECD, RECE = 'Recipes!$A$%d:$A$%d' % (R0, R1), 'Recipes!$D$%d:$D$%d' % (R0, R1), 'Recipes!$E$%d:$E$%d' % (R0, R1)
cf = {0: '=IF(Products!A{r}="","",Products!A{r})', 1: '=IF(A{r}="","",SUMIFS(%s,%s,A{r}))' % (RECD, RECA), 2: '=IF(A{r}="","",IF(N(Products!B{r})>0,B{r}/Products!B{r},""))',
      3: '=IF(A{r}="","",IF(N(Products!B{r})>0,N(Products!C{r})/60*N(Products!D{r})/Products!B{r},""))', 4: '=IF(A{r}="","",IF(ISNUMBER(C{r}),N(Products!E{r})+N(Products!F{r})*C{r},""))',
      5: '=IF(A{r}="","",N(Products!G{r}))', 6: '=IF(A{r}="","",IF(ISNUMBER(C{r}),C{r}+D{r}+E{r}+F{r},""))', 7: '=IF(A{r}="","",IF(AND(ISNUMBER(G{r}),N(Products!H{r})>0),(Products!H{r}-G{r})/Products!H{r},""))',
      8: '=IF(A{r}="","",IF(AND(ISNUMBER(G{r}),N(Products!I{r})>0),(Products!I{r}-G{r})/Products!I{r},""))', 9: '=IF(A{r}="","",IF(AND(ISNUMBER(G{r}),ISNUMBER(Products!J{r}),N(Products!J{r})<1),G{r}/(1-Products!J{r}),""))',
      10: '=IF(A{r}="","",IF(NOT(ISNUMBER(H{r})),"",IF(H{r}<0,"Loss",IF(AND(ISNUMBER(Products!J{r}),H{r}<Products!J{r}),"Below target","OK"))))',
      11: '=IF(A{r}="","",IF(AND(ISNUMBER(G{r}),N(Products!I{r})>0),IF(Products!I{r}>=2*G{r},"At least 2 x cost","Under 2 x cost"),""))'}
CS.column_dimensions['A'].width = 34
c0, c1 = b.table(CS, 5, 1, ['Product', 'Materials per batch', 'Materials per unit', 'Labour per unit', 'Overhead per unit', 'Packaging per unit', 'Total cost per unit', 'Retail margin', 'Wholesale margin', 'Retail price needed for target', 'Flag', 'Wholesale vs 2 x cost (reference)'],
                 [], [34, 12, 11, 10, 11, 11, 12, 10, 11, 14, 13, 18], {1: MONEY, 2: MONEY, 3: MONEY, 4: MONEY, 5: MONEY, 6: MONEY, 7: PCT, 8: PCT, 9: MONEY}, cf, extra=NP)
assert (c0, c1) == (P0, P1)
CS.row_dimensions[5].height = 48; CS.freeze_panes = 'B6'
for txt, col, font in (('Loss', 'FEE2E2', 'B91C1C'), ('Below target', 'FEF3C7', 'B45309'), ('OK', 'DCFCE7', '15803D')):
    CS.conditional_formatting.add('K6:K65', FormulaRule(formula=['$K6="%s"' % txt], fill=fill(col), font=Font(color=font, bold=True)))

# ---------------- Shock
SK = b.sheet('Shock'); b.banner(SK, 'Shock a material price', 'Type a material ID and a new pack price OR a percentage rise. Clear the cells to go back to today\'s prices', 1)
SK.column_dimensions['A'].width = 34
sh0, sh1 = b.table(SK, 5, 1, ['Material ID', 'New pack price (optional)', 'Or price rise % (optional)', 'Material today (unit cost)', 'Unit cost after the shock', 'Change in unit cost'], SHOCK, [34, 14, 14, 14, 14, 12], {1: MONEY, 2: PCT, 3: '$#,##0.0000', 4: '$#,##0.0000', 5: PCT},
                   {3: '=IF(A{r}="","",IFERROR(INDEX(Materials!$G$%d:$G$%d,MATCH(A{r},Materials!$A$%d:$A$%d,0)),""))' % (M0, M1, M0, M1),
                    4: '=IF(OR(A{r}="",D{r}=""),"",IF(B{r}<>"",B{r}/(INDEX(Materials!$E$%d:$E$%d,MATCH(A{r},Materials!$A$%d:$A$%d,0))*(1-N(INDEX(Materials!$F$%d:$F$%d,MATCH(A{r},Materials!$A$%d:$A$%d,0))))),D{r}*(1+N(C{r}))))' % ((M0, M1) * 4),
                    5: '=IF(AND(ISNUMBER(D{r}),ISNUMBER(E{r}),N(D{r})>0),E{r}/D{r}-1,"")'}, extra=0, freeze=False, validations={0: '=Materials!$A$%d:$A$%d' % (M0, M1)})
assert (sh0, sh1) == (6, 8)
SK.row_dimensions[5].height = 48
b.label(SK, 10, 1, 'Products that use a shocked material', bold=False); b.calc(SK, 10, 2, '=COUNTIF(B33:B92,"Yes")', '0', bold=True)
b.label(SK, 11, 1, 'Products below target margin after the shock', bold=False); b.calc(SK, 11, 2, '=COUNTIF(K33:K92,"Reprice")', '0', bold=True)
b.label(SK, 12, 1, 'Of which were at or above target before', bold=False); b.calc(SK, 12, 2, '=COUNTIFS(K33:K92,"Reprice",M33:M92,"OK")', '0', bold=True)
b.label(SK, 13, 1, 'Reprice list (every product below its target margin after the shock)', size=12, color=b.accent)
RLN = 15
b.head(SK, 14, 1, ['Product', '#', 'Current retail price', 'New cost per unit', 'New retail margin', 'Retail price needed', 'Increase needed', 'Increase needed %'], None)
for k in range(RLN):
    r = 15 + k; idx = 'MATCH(%d,$L$33:$L$92,0)' % (k + 1)
    b.calc(SK, r, 1, '=IFERROR(INDEX($A$33:$A$92,%s),"")' % idx, None); b.calc(SK, r, 2, '=IF(A%d="","",%d)' % (r, k + 1), '0')
    b.calc(SK, r, 3, '=IF(A%d="","",INDEX(Products!$H$%d:$H$%d,%s))' % (r, P0, P1, idx), MONEY); b.calc(SK, r, 4, '=IF(A%d="","",INDEX($D$33:$D$92,%s))' % (r, idx), MONEY)
    b.calc(SK, r, 5, '=IF(A%d="","",INDEX($G$33:$G$92,%s))' % (r, idx), PCT); b.calc(SK, r, 6, '=IF(A%d="","",INDEX($I$33:$I$92,%s))' % (r, idx), MONEY)
    b.calc(SK, r, 7, '=IF(A%d="","",F%d-C%d)' % (r, r, r), MONEY); b.calc(SK, r, 8, '=IF(OR(A%d="",N(C%d)<=0),"",G%d/C%d)' % (r, r, r, r), PCT)
b.label(SK, 31, 1, 'Every product, before and after the shock', size=12, color=b.accent)
hh = ['Product', 'Uses a shocked material?', 'Total cost per unit today', 'Total cost per unit after', 'Change in cost per unit', 'Retail margin today', 'Retail margin after', 'Change in margin (points)', 'Retail price needed for target after', 'Increase vs current retail', 'Flag after the shock', 'Reprice rank', 'Flag today']
b.head(SK, 32, 1, hh, [34, 14, 14, 14, 14, 13, 13, 13, 16, 14, 14, 10, 11])
for i in range(NP):
    r = 33 + i; cr = P0 + i
    fm = {1: '=IF(A{r}="","",IF(ABS(SUMIFS(%s,%s,A{r})-SUMIFS(%s,%s,A{r}))>0.0000001,"Yes",""))' % (RECE, RECA, RECD, RECA),
          2: '=IF(A{r}="","",Costing!G%d)' % cr, 3: '=IF(OR(A{r}="",NOT(ISNUMBER(C{r}))),"",C{r}+(SUMIFS(%s,%s,A{r})-SUMIFS(%s,%s,A{r}))/Products!B%d)' % (RECE, RECA, RECD, RECA, cr), 4: '=IF(ISNUMBER(D{r}),D{r}-C{r},"")',
          5: '=IF(A{r}="","",Costing!H%d)' % cr, 6: '=IF(AND(ISNUMBER(D{r}),N(Products!H%d)>0),(Products!H%d-D{r})/Products!H%d,"")' % (cr, cr, cr), 7: '=IF(AND(ISNUMBER(G{r}),ISNUMBER(F{r})),G{r}-F{r},"")',
          8: '=IF(AND(ISNUMBER(D{r}),ISNUMBER(Products!J%d),N(Products!J%d)<1),D{r}/(1-Products!J%d),"")' % (cr, cr, cr), 9: '=IF(AND(ISNUMBER(I{r}),N(Products!H%d)>0),I{r}-Products!H%d,"")' % (cr, cr),
          10: '=IF(NOT(ISNUMBER(G{r})),"",IF(AND(ISNUMBER(Products!J%d),G{r}<Products!J%d),"Reprice","OK"))' % (cr, cr), 11: '=IF(K{r}="Reprice",COUNTIF(K$33:K{r},"Reprice"),"")', 12: '=IF(A{r}="","",Costing!K%d)' % cr}
    SK.cell(r, 1, '=IF(Products!A%d="","",Products!A%d)' % (cr, cr))
    for j in range(13):
        cell = SK.cell(r, 1 + j); cell.border = BOX; cell.font = Font(name=FONT, size=10); cell.fill = fill('F3F4F6')
        if j in fm: cell.value = fm[j].replace('{r}', str(r))
        cell.number_format = {2: MONEY, 3: MONEY, 4: MONEY, 5: PCT, 6: PCT, 7: PCT, 8: MONEY, 9: MONEY, 11: '0'}.get(j, 'General')
SK.freeze_panes = 'B6'; SK.column_dimensions['A'].width = 46
SK.conditional_formatting.add('K33:K92', FormulaRule(formula=['$K33="Reprice"'], fill=fill('FEE2E2'), font=Font(color='B91C1C', bold=True)))
SK.conditional_formatting.add('E33:E92', CellIsRule(operator='greaterThan', formula=['0'], font=Font(color='B91C1C', bold=True)))

# ---------------- independent expected values (plain Python, no spreadsheet engine)
mats = {m[0]: m for m in MATS}
def unit(mid, newprice=None, pct=None):
    m = mats[mid]; pack, qty, waste = m[3], m[4], m[5]
    if newprice is not None: return newprice / (qty * (1 - waste))
    u = pack / (qty * (1 - waste)); return u * (1 + (pct or 0))
base_unit = {k: unit(k) for k in mats}
shock_unit = dict(base_unit); shock_unit['M01'] = unit('M01', pct=0.20)
def cost(i, uc):
    name, yld, mins, wage, ovu, ovp, pack, retail, whole, tgt = PRODS[i]
    mat_batch = sum(q * uc[mid] for mid, q in REC[i]); mat_unit = mat_batch / yld
    lab = mins / 60 * wage / yld; ov = (ovu or 0) + (ovp or 0) * mat_unit; cogs = mat_unit + lab + ov + pack
    return dict(batch=mat_batch, mat=mat_unit, lab=lab, ov=ov, pack=pack, cogs=cogs, rm=(retail - cogs) / retail, wm=(whole - cogs) / whole, need=cogs / (1 - tgt))
checks = []
for k in mats:
    r = 6 + list(mats).index(k); checks.append(('Materials', 'G%d' % r, base_unit[k], 1e-12, 'unit cost'))
for i, pr in enumerate(PRODS):
    r = 6 + i; a = cost(i, base_unit); retail, whole, tgt = pr[7], pr[8], pr[9]
    checks += [('Costing', 'B%d' % r, a['batch'], 1e-12, 'batch'), ('Costing', 'C%d' % r, a['mat'], 1e-12, 'mat/unit'), ('Costing', 'D%d' % r, a['lab'], 1e-12, 'labour'), ('Costing', 'E%d' % r, a['ov'], 1e-12, 'overhead'), ('Costing', 'F%d' % r, a['pack'], 1e-12, 'pack'),
               ('Costing', 'G%d' % r, a['cogs'], 1e-12, 'COGS'), ('Costing', 'H%d' % r, a['rm'], 1e-12, 'retail margin'), ('Costing', 'I%d' % r, a['wm'], 1e-12, 'wholesale margin'), ('Costing', 'J%d' % r, a['need'], 1e-12, 'price needed'),
               ('Costing', 'K%d' % r, 'OK' if a['rm'] >= tgt else 'Below target', 0, 'flag'), ('Costing', 'L%d' % r, 'At least 2 x cost' if whole >= 2 * a['cogs'] else 'Under 2 x cost', 0, 'keystone')]
    s = cost(i, shock_unit); uses = any(mid == 'M01' for mid, _ in REC[i]); rr = 33 + i
    checks += [('Shock', 'B%d' % rr, 'Yes' if uses else '', 0, 'uses'), ('Shock', 'C%d' % rr, a['cogs'], 1e-12, 'cogs today'), ('Shock', 'D%d' % rr, s['cogs'], 1e-12, 'cogs after'), ('Shock', 'E%d' % rr, s['cogs'] - a['cogs'], 1e-12, 'delta'),
               ('Shock', 'F%d' % rr, a['rm'], 1e-12, 'margin today'), ('Shock', 'G%d' % rr, s['rm'], 1e-12, 'margin after'), ('Shock', 'H%d' % rr, s['rm'] - a['rm'], 1e-12, 'margin change'), ('Shock', 'I%d' % rr, s['need'], 1e-12, 'needed after'),
               ('Shock', 'J%d' % rr, s['need'] - retail, 1e-12, 'increase'), ('Shock', 'K%d' % rr, 'OK' if s['rm'] >= tgt else 'Reprice', 0, 'flag after'), ('Shock', 'M%d' % rr, 'OK' if a['rm'] >= tgt else 'Below target', 0, 'flag today')]
checks += [('Shock', 'D6', base_unit['M01'], 1e-12, 'shock today'), ('Shock', 'E6', shock_unit['M01'], 1e-12, 'shock after'), ('Shock', 'F6', 0.2, 1e-12, 'shock change')]
reprice = [i for i in range(len(PRODS)) if cost(i, shock_unit)['rm'] < PRODS[i][9]]
affected = [i for i in range(len(PRODS)) if any(mid == 'M01' for mid, _ in REC[i])]
checks += [('Shock', 'B10', len(affected), 0, 'affected n'), ('Shock', 'B11', len(reprice), 0, 'reprice n'), ('Shock', 'B12', len([i for i in reprice if cost(i, base_unit)['rm'] >= PRODS[i][9]]), 0, 'newly below')]
for k, i in enumerate(reprice):
    r = 15 + k; s = cost(i, shock_unit)
    checks += [('Shock', 'A%d' % r, PRODS[i][0], 0, 'reprice name'), ('Shock', 'C%d' % r, PRODS[i][7], 1e-12, 'reprice price'), ('Shock', 'D%d' % r, s['cogs'], 1e-12, 'reprice cogs'), ('Shock', 'E%d' % r, s['rm'], 1e-12, 'reprice margin'),
               ('Shock', 'F%d' % r, s['need'], 1e-12, 'reprice needed'), ('Shock', 'G%d' % r, s['need'] - PRODS[i][7], 1e-12, 'reprice increase'), ('Shock', 'H%d' % r, (s['need'] - PRODS[i][7]) / PRODS[i][7], 1e-12, 'reprice %')]
for r in (6,):
    checks += [('Recipes', 'D%d' % (r + 0), 2.5 * base_unit['M01'], 1e-12, 'recipe line'), ('Recipes', 'E%d' % r, 2.5 * shock_unit['M01'], 1e-12, 'recipe shocked line'), ('Recipes', 'E7', 10 * base_unit['M02'], 1e-12, 'unshocked line')]
for ws in b.wb.worksheets:
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
b.wb.active = 5
b.wb.save(FILE)
json.dump({'file': FILE, 'checks': checks, 'reprice': reprice, 'candle': cost(0, base_unit)}, open(os.path.join(HERE, 'checks.json'), 'w'), indent=1)
print('built', FILE, len(checks), 'checks; candle cogs %.4f; affected %d; reprice %s' % (cost(0, base_unit)['cogs'], len(affected), [PRODS[i][0] for i in reprice]))
