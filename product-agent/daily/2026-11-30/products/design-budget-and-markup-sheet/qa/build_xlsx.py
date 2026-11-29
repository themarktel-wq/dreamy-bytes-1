"""Builds Design-Budget-and-Markup-Sheet.xlsx with the shared sheets framework (tools/sheets/xl.py).  Run: python3 build_xlsx.py"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '../../../../../tools/sheets')))
from xl import *

OUT = os.path.abspath(os.path.join(HERE, '..'))
FILE = os.path.join(OUT, 'Design-Budget-and-Markup-Sheet.xlsx')
b = Book('design-budget-markup', 'Design Budget and Markup Sheet', '#9d174d', 24,
         'Trade cost, discount, markup, client price and margin for every item, plus project totals and a payment schedule')
b.start('A workbook for solo interior designers who buy items at trade prices and resell them to clients. List every item with its list price, your trade discount, shipping and the markup YOU choose. It shows your cost, the client price, profit and margin for each item, totals per category compared with the client budget, the project total, and a payment schedule (deposit and balances) based on percentages you enter.',
        ['On the Categories sheet list your categories and, if the client gave you one, a budget for each. Optionally enter an overall client budget on the Inputs sheet.',
         'On the Items sheet enter one line per item: room, category, item, vendor, quantity, list price each, your trade discount %, shipping or freight cost for the whole line, and your markup % on cost.',
         'Check the grey columns: net cost each, line cost, client price, profit and margin. The last column flags lines where you left the markup blank.',
         'Read the Summary sheet for project totals, the spread between your best and worst line margin, and the variance against the client budget. Read the Categories sheet for the same by category.',
         'On the Schedule sheet enter your payment milestones as percentages of the client total and the due dates. It shows the amount for each.'],
        ['There are no default markup percentages. Every markup, discount and schedule percentage in the sample is a fictional example, not a recommendation or an industry average: enter your own.',
         'Markup is a percentage of your cost (net cost plus shipping). Margin is profit as a percentage of the client price. A 40% markup is a 28.6% margin, so the two are shown separately.',
         'One sample line (the entry mirror) has its markup left blank on purpose to show the flag: a blank markup is treated as 0%, which means the item is priced at cost.',
         'Client price here is before sales tax, delivery you do not mark up, and your design fees. Taxes and fees depend on where you work: handle them separately.',
         'Prices and costs are what you type: nothing is looked up from vendors.'])

# ---------------- Inputs
I = b.sheet('Inputs', '6B7280'); b.banner(I, 'Inputs', 'Yellow cells are yours to change. Sample entries are fictional', 2)
I.column_dimensions['A'].width = 3; I.column_dimensions['B'].width = 44; I.column_dimensions['C'].width = 34; I.column_dimensions['D'].width = 60
for r, lab, v, fmt, note in [(5, 'Project name', 'Maple Street living and dining (sample)', None, ''), (6, 'Client', 'Sample client', None, ''),
                             (7, 'Overall client budget (optional)', 36000, MONEY0, 'If left blank, the sum of the category budgets is used')]:
    b.label(I, r, 2, lab, bold=False); b.inp(I, r, 3, v, fmt); I.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')

# ---------------- Categories
CATS = [['Furniture', 23000], ['Lighting', 4500], ['Rugs and textiles', 4000], ['Window treatments', 1500], ['Art and accessories', 2500], ['Other', None]]
C = b.sheet('Categories'); b.banner(C, 'Categories', 'Totals per category compared with the client budget', 1)
cf = {2: '=IF(A{r}="","",SUMIF(Items!$B$6:$B$45,A{r},Items!$K$6:$K$45))', 3: '=IF(A{r}="","",SUMIF(Items!$B$6:$B$45,A{r},Items!$L$6:$L$45))', 4: '=IF(A{r}="","",D{r}-C{r})',
      5: '=IF(A{r}="","",IF(D{r}=0,"",E{r}/D{r}))', 6: '=IF(OR(A{r}="",B{r}=""),"",B{r}-D{r})', 7: '=IF(A{r}="","",IF(B{r}="","No budget",IF(D{r}>B{r},"Over budget",IF(D{r}=B{r},"On budget","Under budget"))))',
      8: '=IF(A{r}="","",COUNTIFS(Items!$B$6:$B$45,A{r},Items!$L$6:$L$45,"<>"))'}
c0, c1 = b.table(C, 5, 0 + 1, ['Category', 'Client budget', 'Your cost', 'Client price', 'Profit', 'Margin on price', 'Budget minus client price', 'Status', 'Lines'], CATS, [26, 14, 14, 14, 14, 12, 16, 14, 8],
                 {1: MONEY0, 2: MONEY, 3: MONEY, 4: MONEY, 5: PCT, 6: MONEY, 8: '0'}, cf, extra=2)
assert (c0, c1) == (6, 13)
C.row_dimensions[5].height = 40
b.label(C, 14, 1, 'Total', size=11)
for col, f, fmt in [(2, '=SUM(B6:B13)', MONEY0), (3, '=SUM(C6:C13)', MONEY), (4, '=SUM(D6:D13)', MONEY), (5, '=D14-C14', MONEY), (6, '=IF(D14=0,"",E14/D14)', PCT), (9, '=SUM(I6:I13)', '0')]:
    b.calc(C, 14, col, f, fmt, bold=True)
for txt, col, font in (('Over budget', 'FEE2E2', 'B91C1C'), ('Under budget', 'DCFCE7', '15803D'), ('On budget', 'DCFCE7', '15803D')):
    C.conditional_formatting.add('H6:H13', FormulaRule(formula=['$H6="%s"' % txt], fill=fill(col), font=Font(color=font, bold=True)))
b.bar(C, 'A17', 'Your cost and client price by category', Reference(C, min_col=1, min_row=6, max_row=13), [Reference(C, min_col=3, min_row=5, max_row=13), Reference(C, min_col=4, min_row=5, max_row=13)], w=22, h=8)

# ---------------- Items
ITEMS = [  # room, category, item, vendor, qty, list, discount, shipping, markup
    ['Living room', 'Furniture', 'Sofa, 84 in', 'Harbor Furniture (sample)', 1, 4200, 0.35, 180, 0.40],
    ['Living room', 'Furniture', 'Accent chair', 'Harbor Furniture (sample)', 2, 1450, 0.35, 120, 0.40],
    ['Living room', 'Furniture', 'Coffee table', 'Oak and Co (sample)', 1, 1800, 0.30, 95, 0.35],
    ['Living room', 'Lighting', 'Floor lamp', 'Lumen Supply (sample)', 2, 640, 0.25, 40, 0.30],
    ['Living room', 'Rugs and textiles', 'Rug 8x10', 'Loomwork (sample)', 1, 2400, 0.30, 0, 0.35],
    ['Living room', 'Window treatments', 'Drapery panels (pair)', 'Textile House (sample)', 3, 520, 0.20, 25, 0.50],
    ['Dining room', 'Furniture', 'Dining table', 'Oak and Co (sample)', 1, 3900, 0.30, 210, 0.35],
    ['Dining room', 'Furniture', 'Dining chairs', 'Oak and Co (sample)', 6, 480, 0.30, 150, 0.35],
    ['Dining room', 'Lighting', 'Chandelier', 'Lumen Supply (sample)', 1, 1900, 0.25, 60, 0.30],
    ['Dining room', 'Art and accessories', 'Wall art set', 'Studio Nine (sample)', 1, 950, 0.15, 0, 0.45],
    ['Entry', 'Art and accessories', 'Entry mirror', 'Studio Nine (sample)', 1, 700, 0.15, 30, None]]
H = ['Room', 'Category', 'Item', 'Vendor', 'Qty', 'List price each', 'Trade discount %', 'Shipping cost (whole line)', 'Your markup % on cost', 'Net cost each', 'Line cost (incl. shipping)', 'Client price (line)', 'Profit', 'Margin on price', 'Client price each', 'Flag']
f = {9: '=IF(OR(E{r}="",F{r}=""),"",F{r}*(1-N(G{r})))', 10: '=IF(J{r}="","",E{r}*J{r}+N(H{r}))', 11: '=IF(K{r}="","",K{r}*(1+N(I{r})))', 12: '=IF(L{r}="","",L{r}-K{r})',
     13: '=IF(L{r}="","",IF(L{r}=0,"",M{r}/L{r}))', 14: '=IF(OR(L{r}="",N(E{r})=0),"",L{r}/E{r})', 15: '=IF(L{r}="","",IF(I{r}="","Markup blank",""))'}
IT = b.sheet('Items'); b.banner(IT, 'Items', 'One line per item. Markup is on your cost (net price plus shipping). All percentages are yours', 1)
i0, i1 = b.table(IT, 5, 1, H, ITEMS, [14, 20, 26, 26, 6, 12, 11, 13, 12, 12, 14, 14, 12, 11, 13, 14],
                 {4: '0', 5: MONEY, 6: PCT, 7: MONEY, 8: PCT, 9: MONEY, 10: MONEY, 11: MONEY, 12: MONEY, 13: PCT, 14: MONEY}, f, extra=29, validations={1: '=Categories!$A$6:$A$13'})
assert (i0, i1) == (6, 45)
IT.row_dimensions[5].height = 48; IT.freeze_panes = 'D6'
IT.conditional_formatting.add('P6:P45', FormulaRule(formula=['$P6="Markup blank"'], fill=fill('FEF3C7'), font=Font(color='B45309', bold=True)))
b.cf_neg(IT, 'M6:M45')

# ---------------- Schedule
SCH = [['Deposit at design approval', 0.50, d(2026, 7, 1)], ['Before furnishings ship', 0.30, d(2026, 8, 15)], ['Final at installation', 0.20, d(2026, 9, 30)]]
S = b.sheet('Schedule'); b.banner(S, 'Payment schedule', 'Milestones as a percentage of the client total (sample percentages are fictional examples)', 1)
s0, s1 = b.table(S, 5, 1, ['Milestone', '% of client total', 'Due date', 'Amount due', 'Cumulative'], SCH, [34, 16, 16, 16, 16], {1: PCT, 2: DATE, 3: MONEY, 4: MONEY},
                 {3: '=IF(B{r}="","",B{r}*Summary!$B$6)', 4: '=IF(D{r}="","",SUM(D$6:D{r}))'}, extra=3)
assert (s0, s1) == (6, 11)
b.label(S, 12, 1, 'Total')
b.calc(S, 12, 2, '=SUM(B6:B11)', PCT, bold=True); b.calc(S, 12, 4, '=SUM(D6:D11)', MONEY, bold=True)
b.calc(S, 13, 1, '=IF(ABS(B12-1)<0.00005,"Schedule adds up to 100%",IF(B12<1,"Schedule is under 100%: part of the total is not scheduled","Schedule is over 100%: you would bill more than the total"))', None, bold=True)
S.merge_cells('A13:E13')
b.cf_formula(S, 'A13:E13', 'ABS($B$12-1)>=0.00005')

# ---------------- Summary
R = b.sheet('Summary'); b.banner(R, 'Summary', 'Everything updates from Items, Categories and Inputs', 1)
R.column_dimensions['A'].width = 62; R.column_dimensions['B'].width = 20
rows = [
 (5, 'Total cost (net price plus shipping)', '=SUM(Items!K6:K45)', MONEY), (6, 'Total client price', '=SUM(Items!L6:L45)', MONEY), (7, 'Total profit', '=B6-B5', MONEY),
 (8, 'Margin on client price', '=IF(B6>0,B7/B6,"")', PCT), (9, 'Markup on cost (profit / cost)', '=IF(B5>0,B7/B5,"")', PCT), (10, 'Priced lines', '=COUNT(Items!L6:L45)', '0'),
 (11, 'Lines with a blank markup (priced at cost)', '=COUNTIF(Items!P6:P45,"Markup blank")', '0'),
 (12, 'Lowest line margin', '=IF(COUNT(Items!N6:N45)>0,MIN(Items!N6:N45),"")', PCT), (13, 'Highest line margin', '=IF(COUNT(Items!N6:N45)>0,MAX(Items!N6:N45),"")', PCT),
 (14, 'Spread between highest and lowest line margin (points)', '=IF(AND(ISNUMBER(B12),ISNUMBER(B13)),B13-B12,"")', PCT),
 (15, 'Client budget used', '=IF(ISNUMBER(Inputs!C7),Inputs!C7,IF(Categories!B14>0,Categories!B14,""))', MONEY),
 (16, 'Budget minus client price (positive = under budget)', '=IF(ISNUMBER(B15),B15-B6,"")', MONEY),
 (17, 'Budget status', '=IF(ISNUMBER(B16),IF(B16<0,"Over budget",IF(B16=0,"On budget","Under budget")),"No budget entered")', None),
 (18, 'Client price not in any listed category (should be 0)', '=B6-Categories!D14', MONEY),
 (19, 'Total of the payment schedule', '=Schedule!D12', MONEY), (20, 'Client price not covered by the schedule', '=B6-B19', MONEY)]
for r, lab, fm, fmt in rows:
    key = r in (6, 7, 8, 16)
    b.label(R, r, 1, lab, bold=key); b.calc(R, r, 2, fm, fmt, bold=key)
b.cf_neg(R, 'B7:B7'); b.cf_neg(R, 'B16:B16'); b.cf_formula(R, 'B18:B18', 'ABS($B$18)>0.005'); b.cf_formula(R, 'B20:B20', 'ABS($B$20)>0.005')
for txt, col, font in (('Over budget', 'FEE2E2', 'B91C1C'), ('Under budget', 'DCFCE7', '15803D'), ('On budget', 'DCFCE7', '15803D')):
    R.conditional_formatting.add('B17:B17', FormulaRule(formula=['$B$17="%s"' % txt], fill=fill(col), font=Font(color=font, bold=True)))
R['A22'] = 'Sample entries are fictional examples. Replace them with your own numbers.'; R['A22'].font = Font(name=FONT, size=9, italic=True, color='6B7280')

# ---------------- independent expected values (plain Python, no spreadsheet engine)
checks = []; cat_cost = {}; cat_price = {}; cat_n = {}; tot_cost = tot_price = 0; margins = []; blank = 0
for i, (room, cat, item, vend, q, lp, disc, ship, mk) in enumerate(ITEMS):
    r = 6 + i; net = lp * (1 - disc); cost = q * net + ship; price = cost * (1 + (mk or 0)); prof = price - cost
    checks += [('Items', 'J%d' % r, net, 1e-9, 'net each'), ('Items', 'K%d' % r, cost, 1e-9, 'line cost'), ('Items', 'L%d' % r, price, 1e-9, 'client price'), ('Items', 'M%d' % r, prof, 1e-9, 'profit'),
               ('Items', 'N%d' % r, prof / price, 1e-9, 'margin'), ('Items', 'O%d' % r, price / q, 1e-9, 'price each'), ('Items', 'P%d' % r, 'Markup blank' if mk is None else '', 0, 'flag')]
    cat_cost[cat] = cat_cost.get(cat, 0) + cost; cat_price[cat] = cat_price.get(cat, 0) + price; cat_n[cat] = cat_n.get(cat, 0) + 1
    tot_cost += cost; tot_price += price; margins.append(prof / price); blank += mk is None
for i, (cat, bud) in enumerate(CATS):
    r = 6 + i; c_, p_ = cat_cost.get(cat, 0), cat_price.get(cat, 0)
    checks += [('Categories', 'C%d' % r, c_, 1e-9, 'cat cost'), ('Categories', 'D%d' % r, p_, 1e-9, 'cat price'), ('Categories', 'E%d' % r, p_ - c_, 1e-9, 'cat profit'), ('Categories', 'I%d' % r, cat_n.get(cat, 0), 0, 'cat lines')]
    if p_: checks.append(('Categories', 'F%d' % r, (p_ - c_) / p_, 1e-9, 'cat margin'))
    if bud is not None: checks += [('Categories', 'G%d' % r, bud - p_, 1e-9, 'cat variance'), ('Categories', 'H%d' % r, 'Over budget' if p_ > bud else ('On budget' if p_ == bud else 'Under budget'), 0, 'cat status')]
    else: checks.append(('Categories', 'H%d' % r, 'No budget', 0, 'cat status'))
tot_budget = sum(x for _, x in CATS if x is not None)
checks += [('Categories', 'B14', tot_budget, 0, 'budget total'), ('Categories', 'C14', tot_cost, 1e-9, 'total cost'), ('Categories', 'D14', tot_price, 1e-9, 'total price'), ('Categories', 'F14', (tot_price - tot_cost) / tot_price, 1e-9, 'total margin')]
budget = 36000
checks += [('Summary', 'B5', tot_cost, 1e-9, 'cost'), ('Summary', 'B6', tot_price, 1e-9, 'price'), ('Summary', 'B7', tot_price - tot_cost, 1e-9, 'profit'), ('Summary', 'B8', (tot_price - tot_cost) / tot_price, 1e-9, 'margin'),
           ('Summary', 'B9', (tot_price - tot_cost) / tot_cost, 1e-9, 'markup'), ('Summary', 'B10', len(ITEMS), 0, 'lines'), ('Summary', 'B11', blank, 0, 'blank markups'), ('Summary', 'B12', min(margins), 1e-9, 'low margin'),
           ('Summary', 'B13', max(margins), 1e-9, 'high margin'), ('Summary', 'B14', max(margins) - min(margins), 1e-9, 'spread'), ('Summary', 'B15', budget, 0, 'budget'), ('Summary', 'B16', budget - tot_price, 1e-9, 'variance'),
           ('Summary', 'B17', 'Over budget' if tot_price > budget else 'Under budget', 0, 'status'), ('Summary', 'B18', 0, 1e-9, 'unallocated')]
sched_total = sum(p for _, p, _ in SCH) * tot_price; cum = 0
for i, (name, pct, dd) in enumerate(SCH):
    r = 6 + i; amt = pct * tot_price; cum += amt; checks += [('Schedule', 'D%d' % r, amt, 1e-9, 'amount'), ('Schedule', 'E%d' % r, cum, 1e-9, 'cumulative')]
checks += [('Schedule', 'B12', 1.0, 1e-9, 'pct total'), ('Schedule', 'D12', sched_total, 1e-9, 'sched total'), ('Schedule', 'A13', 'Schedule adds up to 100%', 0, 'check text'), ('Summary', 'B19', sched_total, 1e-9, 'sched'), ('Summary', 'B20', tot_price - sched_total, 1e-9, 'uncovered')]
for ws in b.wb.worksheets:
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
b.wb.active = 4
b.wb.save(FILE)
json.dump({'file': FILE, 'checks': checks, 'tot_cost': tot_cost, 'tot_price': tot_price, 'cat_price': cat_price, 'cat_cost': cat_cost}, open(os.path.join(HERE, 'checks.json'), 'w'), indent=1)
print('built', FILE, len(checks), 'checks; cost %.2f price %.2f profit %.2f margin %.3f' % (tot_cost, tot_price, tot_price - tot_cost, (tot_price - tot_cost) / tot_price))
