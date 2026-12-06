# Lane C 2026-12-04 build2: C07 Box Curation and Order Planner. usage: python3 lanec2.py <outdir>  (run from tools/sheets/d20261204)
import sys, os, json, math
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); META = []
def c07():
    bk = Book('BoxOrderPlanner', 'Box Curation and Order Planner', '#5b3fb5', 24, 'Plan each month\'s box: how many to order, what it costs, what is left over.')
    bk.start('A planning workbook for subscription box makers. For each month you enter the theme, the subscriber forecast and a safety buffer; for each item you enter the supplier, unit cost, minimum order quantity (MOQ) and pack size. The workbook rounds every order up to the MOQ and the pack size, then shows order cost, leftover units and their value, and the real cost per box once leftovers are included.',
      ['Months tab: one row per month (up to 12). Type a label such as "Jan 2027", the theme, the forecast subscribers, a buffer % for cancellations, late sign-ups and damaged boxes, the price per box and the other cost per box (packaging, shipping, payment fees).',
       'Months tab, right side: list your suppliers (up to 10).',
       'Items tab: one row per item per month: pick the month, then type item, supplier, unit cost, MOQ, pack size and how many of the item go in one box.',
       'Read the grey columns: order quantity, order cost, leftover units and value, and the flag for high leftovers.',
       'Summary tab: cost per box, margin per box and leftover value by month, totals by supplier and two charts.',
       'Delete the sample rows (yellow cells) before entering your own data.'],
      ['Boxes to build = forecast x (1 + buffer), rounded up. Order quantity = the larger of units needed and the MOQ, rounded up to a whole number of packs.',
       'Effective cost per box = total order cost / boxes to build. It is higher than the sum of item costs whenever you must buy more than you use. Leftover units may be usable next month: the sheet counts them as a cost for the month they were bought.',
       'Sample data (themes, suppliers, prices, MOQs) is made up. Replace it with your own supplier quotes.'])
    mo = bk.sheet('Months'); bk.banner(mo, 'Months', 'One row per box month. Yellow = you type.', 1)
    months = [('Jan 2027', 'Cozy Winter', 180, 0.05, 34.99, 10.5), ('Feb 2027', 'Self-Care Sunday', 195, 0.05, 34.99, 10.5), ('Mar 2027', 'Spring Reset', 210, 0.06, 34.99, 10.6), ('Apr 2027', 'Garden Party', 225, 0.06, 34.99, 10.6), ('May 2027', 'Picnic Season', 240, 0.05, 36.99, 10.8), ('Jun 2027', 'Beach Day', 255, 0.05, 36.99, 10.8)]
    rows = [[m, t, f, b, None, p, o, None] for (m, t, f, b, p, o) in months]
    bk.table(mo, 6, 1, ['Month', 'Theme', 'Subscriber forecast', 'Buffer %', 'Boxes to build', 'Price per box', 'Other cost per box', 'Notes'], rows, widths=[12, 22, 14, 10, 12, 12, 14, 28],
             fmts={2: '0', 3: '0%', 4: '0', 5: MONEY, 6: MONEY}, formulas={4: '=IF(A{r}="","",ROUNDUP(ROUND(C{r}*(1+D{r}),6),0))'}, extra=6, freeze=False)
    sups = ['Harbor Candle Co', 'Leaf & Kettle Tea', 'Sweet Crate Foods', 'Print Pals', 'Mugworks']
    bk.head(mo, 6, 10, ['Suppliers'], [24])
    for i in range(10):
        c = bk.inp(mo, 7 + i, 10, sups[i] if i < len(sups) else None)
    it = bk.sheet('Items'); bk.banner(it, 'Items and orders', 'One row per item per month. Grey columns are calculated.', 1)
    bk.label(it, 3, 12, 'Flag leftovers above', bold=False); bk.inp(it, 3, 13, 0.20, '0%')
    base = [('Soy candle', 'Harbor Candle Co', 3.90, 100, 12, 1), ('Tea sampler', 'Leaf & Kettle Tea', 2.10, 200, 50, 1), ('Snack bar', 'Sweet Crate Foods', 1.70, 150, 25, 1), ('Art card', 'Print Pals', 0.35, 500, 100, 1), ('Themed mug', 'Mugworks', 4.50, 120, 6, 1)]
    data = []
    for mi, (m, *_r) in enumerate(months):
        for (nm, su, uc, moq, pk, q) in base:
            data.append([m, nm, su, round(uc * (1 + 0.02 * mi), 2), moq, pk, q])
    N = 150; E0, E1 = 7, 7 + N - 1
    hd = ['Month', 'Item', 'Supplier', 'Unit cost', 'MOQ', 'Pack size', 'Qty per box', 'Boxes to build', 'Units needed', 'Order qty', 'Order cost', 'Leftover units', 'Leftover value', 'Item cost per box', 'Flag']
    F = {7: '=IF(A{r}="","",IFERROR(INDEX(Months!$E$7:$E$18,MATCH(A{r},Months!$A$7:$A$18,0)),0))', 8: '=IF(A{r}="","",H{r}*G{r})',
         9: '=IF(A{r}="","",IF(I{r}=0,0,ROUNDUP(MAX(I{r},E{r})/MAX(F{r},1),0)*MAX(F{r},1)))', 10: '=IF(A{r}="","",J{r}*D{r})', 11: '=IF(A{r}="","",J{r}-I{r})', 12: '=IF(A{r}="","",L{r}*D{r})',
         13: '=IF(A{r}="","",G{r}*D{r})', 14: '=IF(A{r}="","",IF(AND(J{r}>0,L{r}/J{r}>$M$3),"HIGH LEFTOVER",IF(H{r}=0,"month not found","")))'}
    bk.table(it, 6, 1, hd, data, widths=[12, 20, 20, 10, 8, 10, 11, 12, 12, 11, 12, 12, 13, 13, 18], fmts={3: MONEY, 4: '0', 5: '0', 6: '0', 7: '0', 8: '0', 9: '0', 10: MONEY, 11: '0', 12: MONEY, 13: MONEY},
             formulas=F, extra=N - len(data), validations={0: 'Months!$A$7:$A$18', 2: 'Months!$J$7:$J$16'})
    it.conditional_formatting.add('O%d:O%d' % (E0, E1), FormulaRule(formula=['LEN(O7)>0'], fill=fill('FEE2E2'), font=Font(color='B91C1C', bold=True)))
    sm = bk.sheet('Summary'); bk.banner(sm, 'Summary', 'Cost per box, margin and leftovers by month.', 1)
    IR = lambda c: 'Items!$%s$%d:$%s$%d' % (c, E0, c, E1)
    bk.head(sm, 12, 1, ['Month', 'Theme', 'Boxes to build', 'Order cost', 'Leftover value', 'Leftover % of order', 'Effective item cost per box', 'Other cost per box', 'Total cost per box', 'Price per box', 'Margin per box', 'Margin %'], [12, 22, 12, 13, 13, 12, 14, 12, 12, 12, 12, 10])
    for k in range(12):
        r = 13 + k; m = 7 + k
        f = ['=IF(Months!A%d="","",Months!A%d)' % (m, m), '=IF(A%d="","",Months!B%d&"")' % (r, m), '=IF(A%d="","",Months!E%d)' % (r, m), '=IF(A%d="","",SUMIFS(%s,%s,A%d))' % (r, IR('K'), IR('A'), r),
             '=IF(A%d="","",SUMIFS(%s,%s,A%d))' % (r, IR('M'), IR('A'), r), '=IF(A%d="","",IF(D%d=0,0,E%d/D%d))' % (r, r, r, r), '=IF(A%d="","",IF(C%d=0,0,D%d/C%d))' % (r, r, r, r), '=IF(A%d="","",Months!G%d)' % (r, m),
             '=IF(A%d="","",G%d+H%d)' % (r, r, r), '=IF(A%d="","",Months!F%d)' % (r, m), '=IF(A%d="","",J%d-I%d)' % (r, r, r), '=IF(A%d="","",IF(J%d=0,0,K%d/J%d))' % (r, r, r, r)]
        fm = [None, None, '0', MONEY0, MONEY0, '0%', MONEY, MONEY, MONEY, MONEY, MONEY, '0.0%']
        for j, x in enumerate(f): bk.calc(sm, r, 1 + j, x, fm[j])
    bk.cf_neg(sm, 'K13:K24')
    kp = [('Total order cost', '=SUM(D13:D24)', MONEY0), ('Total leftover value', '=SUM(E13:E24)', MONEY0), ('Boxes to build (all months)', '=SUM(C13:C24)', '0'),
          ('Average effective item cost per box', '=IFERROR(SUM(D13:D24)/SUM(C13:C24),0)', MONEY), ('Lowest margin %', '=IFERROR(MIN(L13:L24),0)', '0.0%'), ('Items flagged HIGH LEFTOVER', '=COUNTIF(%s,"HIGH LEFTOVER")' % IR('O'), '0')]
    for i, (lab, fx, fmt) in enumerate(kp): bk.kpi(sm, 5 + 3 * (i // 3), 1 + 3 * (i % 3), lab, fx, fmt, span=2)
    bk.head(sm, 28, 1, ['Supplier', 'Order lines', 'Order cost', 'Leftover value'], None)
    for k in range(10):
        r = 29 + k; m = 7 + k
        bk.calc(sm, r, 1, '=IF(Months!J%d="","",Months!J%d)' % (m, m)); bk.calc(sm, r, 2, '=IF(A%d="","",COUNTIFS(%s,A%d,%s,"<>"))' % (r, IR('C'), r, IR('A')), '0')
        bk.calc(sm, r, 3, '=IF(A%d="","",SUMIFS(%s,%s,A%d))' % (r, IR('K'), IR('C'), r), MONEY0); bk.calc(sm, r, 4, '=IF(A%d="","",SUMIFS(%s,%s,A%d))' % (r, IR('M'), IR('C'), r), MONEY0)
    bk.bar(sm, 'F28', 'Order cost and leftover value by month', Reference(sm, min_col=1, min_row=13, max_row=18), [Reference(sm, min_col=4, min_row=12, max_row=18), Reference(sm, min_col=5, min_row=12, max_row=18)], w=17, h=8.5)
    bk.bar(sm, 'F46', 'Total cost per box vs price (first 6 months)', Reference(sm, min_col=1, min_row=13, max_row=18), [Reference(sm, min_col=9, min_row=12, max_row=18), Reference(sm, min_col=10, min_row=12, max_row=18)], w=17, h=8.5)
    # ---- independent checks
    bx = {}
    for (m, t, f, b, p, o) in months: bx[m] = math.ceil(round(f * (1 + b), 6))
    ord_ = {}; tot = {}; left = {}; sup = {}
    for mi, (m, *_r) in enumerate(months):
        for (nm, su, uc, moq, pk, q) in base:
            uc2 = round(uc * (1 + 0.02 * mi), 2); need = bx[m] * q; qty = math.ceil(max(need, moq) / pk) * pk
            tot[m] = tot.get(m, 0) + qty * uc2; left[m] = left.get(m, 0) + (qty - need) * uc2; sup[su] = sup.get(su, 0) + qty * uc2
    bk.check('Months', 'E7', bx['Jan 2027']); bk.check('Months', 'E8', bx['Feb 2027']); bk.check('Months', 'E10', bx['Apr 2027'])
    # first item row (Jan, soy candle): units needed 189 -> qty 192 (pack 12)
    bk.check('Items', 'I7', 189); bk.check('Items', 'J7', 192); bk.check('Items', 'K7', 192 * 3.90); bk.check('Items', 'L7', 3); bk.check('Items', 'M7', 3 * 3.90)
    bk.check('Items', 'J8', 200); bk.check('Items', 'L8', 200 - 189)  # tea: MOQ 200 > 189 needed
    bk.check('Items', 'J10', 500); bk.check('Items', 'O10', 'HIGH LEFTOVER')   # card: MOQ 500, need 189
    bk.check('Summary', 'D13', tot['Jan 2027']); bk.check('Summary', 'E13', left['Jan 2027']); bk.check('Summary', 'G13', tot['Jan 2027'] / bx['Jan 2027'])
    bk.check('Summary', 'I13', tot['Jan 2027'] / bx['Jan 2027'] + 10.5); bk.check('Summary', 'K13', 34.99 - tot['Jan 2027'] / bx['Jan 2027'] - 10.5)
    bk.check('Summary', 'D18', tot['Jun 2027']); bk.check('Summary', 'A5', 'Total order cost') if False else None
    bk.check('Summary', 'A6', sum(tot.values())); bk.check('Summary', 'D6', sum(left.values())); bk.check('Summary', 'G6', sum(bx.values()))
    bk.check('Summary', 'A9', sum(tot.values()) / sum(bx.values()))
    for r_, s_ in ((29, 'Harbor Candle Co'), (31, 'Sweet Crate Foods')): bk.check('Summary', 'C%d' % r_, sup[s_]); bk.check('Summary', 'B%d' % r_, 6)
    p = bk.save(OUT); META.append(dict(id='BoxOrderPlanner', file=p, checks=bk.checks, na_ok=[]))
c07(); json.dump(META, open('meta_lanec2.json', 'w')); print('built')
