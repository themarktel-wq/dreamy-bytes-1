# Lane D 2026-12-06 backfill spreadsheets: D07 Camp Store Margin and Reorder Sheet, D15 Breakfast Cost and Dietary Planner, D16 Lodging Tax and License Calendar,
# D18 Visa Case Document Checklist and Status Board, D19 Passport and Document Custody Log.  usage: python3 laneD_bf.py <absolute outdir> (writes meta.json in cwd)
import sys, os, json, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from xl import *
from openpyxl.styles import Protection
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); META = []
def dv_num(ws, rng, lo=0, hi=None):
    v = DataValidation(type='decimal', operator='between' if hi is not None else 'greaterThanOrEqual', formula1=str(lo), formula2=str(hi) if hi is not None else None, allow_blank=True)
    v.error = 'Enter a number'; v.showErrorMessage = True; ws.add_data_validation(v); v.add(rng)
def dv_list(ws, rng, src):
    v = DataValidation(type='list', formula1=src, allow_blank=True); v.error = 'Pick a value from the list'; v.showErrorMessage = True; ws.add_data_validation(v); v.add(rng)
def lock(bk):
    for ws in bk.wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if c.fill and c.fill.fgColor and c.fill.fgColor.rgb in ('00FFF4C2', 'FFFFF4C2'): c.protection = Protection(locked=False)
        ws.protection.sheet = True; ws.protection.formatColumns = False; ws.protection.formatRows = False
def widths(ws, w):
    for k, v in w.items(): ws.column_dimensions[k].width = v
def note(ws, r, c, t): ws.cell(r, c, t).font = Font(name=FONT, size=9, italic=True, color='6B7280')
NUM2 = '#,##0.00;[Red]-#,##0.00'
def finish(bk, EXP):
    for (s, c), v in EXP.items(): bk.check(s, c, v if isinstance(v, str) else round(v, 6), 0.001, 'hand-computed in Python from the sample data')
    lock(bk); p = bk.save(OUT); META.append({'id': bk.id, 'file': p, 'checks': bk.checks, 'na_ok': []}); print('built', bk.id, len(bk.checks), 'checks')
def table_rows(ws, r0, n, ncols_inputs, data, fmts, col0=2):
    for k in range(n):
        v = data[k] if k < len(data) else (None,) * ncols_inputs
        for j in range(ncols_inputs): bk_.inp(ws, r0 + k, col0 + j, v[j], fmts[j])
bk_ = None
# ================= D07 CAMP STORE =================
bk = bk_ = Book('d20261206-D07', 'Camp Store Margin and Reorder Sheet', '#B45309', '$15', 'Margin per item, what the store earns per occupied site-night, reorder list and a keep or drop ranking.')
bk.start('List your camp store items with cost, price, stock and reorder points, log weekly sales, and see margin per item, store sales per occupied site-night, a reorder list and a season-end keep or drop ranking.',
  ['Items: one row per product (ice, firewood, propane, snacks): cost, price, on hand, reorder point, reorder quantity and supplier.', 'Sales Log: one row per item per week: the week start date, item and units sold.', 'Season: type your occupied site-nights and your site (rental) revenue for the same period, plus your keep/drop thresholds.',
   'Summary: units, sales, gross profit and rank per item; store sales per occupied site-night and as a share of total revenue. Reorder: items at or below their reorder point.', 'After the season, read the Keep / Drop column: items with few sales or a thin margin are flagged for review.'],
  ['The reference ranges on the Season sheet (store sales 15 to 30 percent of revenue in strong parks, ice as the top seller) come from vendor blogs and a financial-model template. They are directional, not benchmarks for your park.', 'On hand is the count you type. This sheet does not subtract sales from stock: update On hand after each count or delivery.',
   'Prices, costs and quantities are samples. No tax, licensing or food-safety rules are included.'])
it = bk.sheet('Items'); widths(it, {'A': 3, 'B': 24, 'C': 13, 'D': 10, 'E': 10, 'F': 11, 'G': 11, 'H': 10, 'I': 12, 'J': 12, 'K': 18, 'L': 14}); bk.banner(it, 'Items', 'Yellow = you type. Margin and Reorder flag are formulas.', 2, 11)
bk.head(it, 5, 2, ['Item', 'Category', 'Cost', 'Price', 'Margin $', 'Margin %', 'On hand', 'Reorder point', 'Reorder qty', 'Supplier', 'Reorder now?', 'Reorder #'])
ITEMS = [('Ice bag 10 lb', 'Ice', 1.20, 3.50, 40, 30, 100, 'Local ice co'), ('Firewood bundle', 'Firewood', 2.50, 7.00, 60, 50, 80, 'Farm supply'), ('Propane 1 lb cylinder', 'Propane', 2.80, 5.99, 12, 15, 24, 'Propane depot'), ('Marshmallows', 'Snacks', 1.10, 3.49, 25, 20, 40, 'Wholesale club'),
         ('Chocolate bar', 'Snacks', 0.60, 1.99, 30, 24, 48, 'Wholesale club'), ('Bug spray', 'Supplies', 3.20, 8.99, 6, 6, 12, 'Camp supply'), ('Water bottle', 'Drinks', 0.35, 1.50, 48, 24, 96, 'Wholesale club'), ('Camp mug', 'Gifts', 3.80, 9.99, 10, 6, 12, 'Gift supplier')]
N_IT = 30
for k in range(N_IT):
    r = 6 + k; v = ITEMS[k] if k < len(ITEMS) else (None,) * 8
    bk.inp(it, r, 2, v[0]); bk.inp(it, r, 3, v[1]); bk.inp(it, r, 4, v[2], MONEY); bk.inp(it, r, 5, v[3], MONEY)
    bk.calc(it, r, 6, '=IF(B%d="","",E%d-D%d)' % (r, r, r), MONEY); bk.calc(it, r, 7, '=IF(OR(B%d="",E%d=0),"",F%d/E%d)' % (r, r, r, r), PCT)
    bk.inp(it, r, 8, v[4], '0'); bk.inp(it, r, 9, v[5], '0'); bk.inp(it, r, 10, v[6], '0'); bk.inp(it, r, 11, v[7])
    bk.calc(it, r, 12, '=IF(B%d="","",IF(H%d<=I%d,"REORDER","ok"))' % (r, r, r)); bk.calc(it, r, 13, '=IF(L%d="REORDER",COUNTIF($L$6:L%d,"REORDER"),"")' % (r, r), '0')
dv_num(it, 'D6:E%d' % (5 + N_IT), 0); dv_num(it, 'H6:J%d' % (5 + N_IT), 0); bk.cf_formula(it, 'L6:L%d' % (5 + N_IT), 'L6="REORDER"'); it.freeze_panes = 'C6'
sl = bk.sheet('Sales Log'); widths(sl, {'A': 3, 'B': 14, 'C': 24, 'D': 11, 'E': 12}); bk.banner(sl, 'Sales Log', 'One row per item per week.', 2, 4)
bk.head(sl, 5, 2, ['Week start', 'Item', 'Units sold', 'Sales $'])
N_SL = 200
SALES = [(d(2026, 7, 6), 'Ice bag 10 lb', 120), (d(2026, 7, 6), 'Firewood bundle', 90), (d(2026, 7, 6), 'Propane 1 lb cylinder', 15), (d(2026, 7, 6), 'Marshmallows', 40), (d(2026, 7, 6), 'Chocolate bar', 45), (d(2026, 7, 6), 'Bug spray', 6),
         (d(2026, 7, 6), 'Water bottle', 70), (d(2026, 7, 6), 'Camp mug', 3), (d(2026, 7, 13), 'Ice bag 10 lb', 140), (d(2026, 7, 13), 'Firewood bundle', 100), (d(2026, 7, 13), 'Marshmallows', 35), (d(2026, 7, 13), 'Camp mug', 1)]
for k in range(N_SL):
    r = 6 + k; v = SALES[k] if k < len(SALES) else (None,) * 3
    bk.inp(sl, r, 2, v[0], DATE); bk.inp(sl, r, 3, v[1]); bk.inp(sl, r, 4, v[2], '0')
    bk.calc(sl, r, 5, '=IF(C%d="","",D%d*IFERROR(INDEX(Items!$E$6:$E$%d,MATCH(C%d,Items!$B$6:$B$%d,0)),0))' % (r, r, 5 + N_IT, r, 5 + N_IT), MONEY)
dv_list(sl, 'C6:C%d' % (5 + N_SL), '=Items!$B$6:$B$%d' % (5 + N_IT)); dv_num(sl, 'D6:D%d' % (5 + N_SL), 0)
se = bk.sheet('Season'); widths(se, {'A': 3, 'B': 52, 'C': 16, 'D': 56}); bk.banner(se, 'Season inputs', 'Yellow = you type.', 2, 3)
SI = [('Occupied site-nights in the period', 1500, INT), ('Site (rental) revenue in the same period', 52000, MONEY0), ('Drop candidate if units sold are below', 20, '0'), ('Drop candidate if margin % is below', 0.35, '0%')]
for i, (lab, v, f) in enumerate(SI): bk.label(se, 6 + i, 2, lab, bold=False); bk.inp(se, 6 + i, 3, v, f)
bk.label(se, 11, 2, 'Store sales (all items)'); bk.calc(se, 11, 3, '=SUM(\'Sales Log\'!E6:E%d)' % (5 + N_SL), MONEY)
bk.label(se, 12, 2, 'Store gross profit'); bk.calc(se, 12, 3, '=SUM(Summary!F6:F%d)' % (5 + N_IT), MONEY)
bk.label(se, 13, 2, 'Store sales per occupied site-night'); bk.calc(se, 13, 3, '=IF(C6>0,C11/C6,"n/a")', MONEY, bold=True)
bk.label(se, 14, 2, 'Store sales as % of total (store + site) revenue'); bk.calc(se, 14, 3, '=IF(C7+C11>0,C11/(C7+C11),"n/a")', PCT, bold=True)
bk.label(se, 16, 2, 'Reference only (directional, from vendor blogs; not re-verified):', color=bk.accent)
for i, t in enumerate(['Ancillary income is often quoted at about 15 to 30 percent of revenue for strong parks, and as roughly $14 to $48 per occupied site-day at the top.', 'Vendor POS data lists ice as the top seller, then firewood and propane.', 'A financial-model template assumes store cost of goods near 7 percent: that is an illustrative template figure, not audited.']): note(se, 17 + i, 2, t)
dv_num(se, 'C6:C8', 0); dv_num(se, 'C9', 0, 1)
sm = bk.sheet('Summary'); widths(sm, {'A': 3, 'B': 24, 'C': 12, 'D': 13, 'E': 13, 'F': 13, 'G': 10, 'H': 10, 'I': 16}); bk.banner(sm, 'Summary by item', 'All formulas.', 2, 8)
bk.head(sm, 5, 2, ['Item', 'Units sold', 'Sales $', 'Cost of goods', 'Gross profit', 'Share of sales', 'Rank by profit', 'Keep / Drop'])
for k in range(N_IT):
    r = 6 + k; ir = 6 + k
    bk.calc(sm, r, 2, '=IF(Items!B%d="","",Items!B%d)' % (ir, ir)); bk.calc(sm, r, 3, '=IF(B%d="","",SUMIF(\'Sales Log\'!$C$6:$C$%d,B%d,\'Sales Log\'!$D$6:$D$%d))' % (r, 5 + N_SL, r, 5 + N_SL), '0')
    bk.calc(sm, r, 4, '=IF(B%d="","",C%d*Items!E%d)' % (r, r, ir), MONEY); bk.calc(sm, r, 5, '=IF(B%d="","",C%d*Items!D%d)' % (r, r, ir), MONEY); bk.calc(sm, r, 6, '=IF(B%d="","",D%d-E%d)' % (r, r, r), MONEY)
    bk.calc(sm, r, 7, '=IF(OR(B%d="",Season!$C$11=0),"",D%d/Season!$C$11)' % (r, r), PCT); bk.calc(sm, r, 8, '=IF(B%d="","",RANK(F%d,$F$6:$F$%d))' % (r, r, 5 + N_IT), '0')
    bk.calc(sm, r, 9, '=IF(B%d="","",IF(OR(C%d<Season!$C$8,IFERROR(Items!G%d,1)<Season!$C$9),"Review / drop","Keep"))' % (r, r, ir))
bk.cf_formula(sm, 'I6:I%d' % (5 + N_IT), 'I6="Review / drop"', 'FEF3C7', '92400E')
ro = bk.sheet('Reorder'); widths(ro, {'A': 3, 'B': 6, 'C': 24, 'D': 11, 'E': 14, 'F': 12, 'G': 18}); bk.banner(ro, 'Reorder list', 'Items at or below their reorder point. Filled in automatically.', 2, 6)
bk.head(ro, 5, 2, ['#', 'Item', 'On hand', 'Reorder point', 'Order qty', 'Supplier'])
for k in range(1, 21):
    r = 5 + k; ro.cell(r, 2, k).font = Font(name=FONT, size=10, color='6B7280')
    for j, col in enumerate('BHIJK'):
        bk.calc(ro, r, 3 + j, '=IFERROR(INDEX(Items!$%s$6:$%s$%d,MATCH($B%d,Items!$M$6:$M$%d,0)),"")' % (col, col, 5 + N_IT, r, 5 + N_IT), None, shade=False)
# expected (hand computed)
units = {}
for w, n, q in SALES: units[n] = units.get(n, 0) + q
P = {i[0]: i for i in ITEMS}
sales = sum(units[n] * P[n][3] for n in units); prof = {n: units.get(n, 0) * (P[n][3] - P[n][2]) for n in P}
ranks = {n: 1 + sum(1 for m in P if prof[m] > prof[n]) for n in P}
EXP = {('Items', 'F6'): 2.30, ('Items', 'G6'): 2.30 / 3.5, ('Items', 'L8'): 'REORDER', ('Items', 'L6'): 'ok', ('Items', 'M8'): 1, ('Items', 'M11'): 2, ('Sales Log', 'E6'): 120 * 3.5,
       ('Summary', 'C6'): units['Ice bag 10 lb'], ('Summary', 'D7'): units['Firewood bundle'] * 7.0, ('Summary', 'F6'): prof['Ice bag 10 lb'], ('Summary', 'F13'): prof['Camp mug'], ('Summary', 'H6'): ranks['Ice bag 10 lb'], ('Summary', 'H7'): ranks['Firewood bundle'],
       ('Summary', 'I13'): 'Review / drop', ('Summary', 'I6'): 'Keep', ('Season', 'C11'): sales, ('Season', 'C12'): sum(prof.values()), ('Season', 'C13'): sales / 1500, ('Season', 'C14'): sales / (sales + 52000),
       ('Reorder', 'C6'): 'Propane 1 lb cylinder', ('Reorder', 'D6'): 12, ('Reorder', 'F6'): 24, ('Reorder', 'C7'): 'Bug spray', ('Reorder', 'C8'): ''}
EXP.pop(('Reorder', 'C8'))
finish(bk, EXP)

# ================= D15 BREAKFAST COST AND DIETARY PLANNER =================
bk = bk_ = Book('d20261206-D15', 'Breakfast Cost and Dietary Planner', '#9A3412', '$19', 'Cost per guest by dietary plan, shrinkage allowance and breakfast as a share of room revenue.')
bk.start('Enter what a breakfast costs per guest for each dietary plan, list your menu dishes and who they suit, then log guests per day with their dietary needs to see the daily cost, the cost per guest and breakfast as a share of your room revenue.',
  ['Costs: type your cost per guest for each plan (standard, gluten-free, vegetarian, vegan, dairy-free), shared items per guest, a spoilage allowance and your average room rate.', 'Menu: list your dishes, their portion cost and tick (Yes) which dietary needs each one suits. The sheet counts the options per need.', 'Days: one row per day: guests, how many have each dietary need (each guest in one group), and rooms occupied.', 'Read Days for the cost, cost per guest and breakfast as a % of room revenue, and Summary for the period totals.'],
  ['Special diets can cost more. The sample uses about 1.6 times the standard cost for gluten-free; your own costs matter. One guide suggests 2 to 3 solid options per restriction: the Menu sheet warns if you have fewer than 2.', 'Allergy and food-safety rules are not covered. Always ask guests about allergies and follow your local food rules.', 'Sample costs are examples only.'])
co = bk.sheet('Costs'); widths(co, {'A': 3, 'B': 46, 'C': 16, 'D': 50}); bk.banner(co, 'Costs', 'Yellow = you type.', 2, 3)
CI = [('Standard breakfast cost per guest', 5.50, MONEY), ('Gluten-free cost per guest', 8.80, MONEY), ('Vegetarian cost per guest', 5.20, MONEY), ('Vegan cost per guest', 6.40, MONEY), ('Dairy-free cost per guest', 5.90, MONEY), ('Shared items per guest (coffee, jam, milk)', 1.20, MONEY), ('Spoilage and waste allowance (%)', 0.08, '0%'), ('Average room rate per night', 140, MONEY), ('Flag if breakfast is more than this % of room revenue', 0.12, '0%')]
for i, (lab, v, f) in enumerate(CI): bk.label(co, 6 + i, 2, lab, bold=False); bk.inp(co, 6 + i, 3, v, f)
dv_num(co, 'C6:C13', 0); dv_num(co, 'C12', 0, 1); dv_num(co, 'C14', 0, 1)
mn = bk.sheet('Menu'); widths(mn, {'A': 3, 'B': 30, 'C': 13, 'D': 13, 'E': 13, 'F': 13, 'G': 13}); bk.banner(mn, 'Menu', 'Type Yes where a dish suits the need.', 2, 6)
bk.head(mn, 5, 2, ['Dish', 'Portion cost', 'Gluten-free', 'Vegetarian', 'Vegan', 'Dairy-free'])
DISH = [('Full cooked breakfast', 4.20, '', '', '', ''), ('Eggs and toast', 2.10, '', 'Yes', '', ''), ('Porridge with fruit', 1.40, 'Yes', 'Yes', 'Yes', 'Yes'), ('Yoghurt, granola and fruit', 2.20, '', 'Yes', '', ''), ('Fruit plate and nuts', 2.60, 'Yes', 'Yes', 'Yes', 'Yes'), ('Gluten-free toast and eggs', 3.40, 'Yes', 'Yes', '', ''), ('Vegan pancakes', 2.80, '', 'Yes', 'Yes', 'Yes'), ('Smoked salmon and bagel', 4.80, '', '', '', '')]
for k in range(20):
    r = 6 + k; v = DISH[k] if k < len(DISH) else (None,) * 6
    bk.inp(mn, r, 2, v[0]); bk.inp(mn, r, 3, v[1], MONEY)
    for j in range(4): bk.inp(mn, r, 4 + j, v[2 + j] or None)
bk.label(mn, 27, 2, 'OPTIONS PER NEED', color=bk.accent, size=12)
for j, nm in enumerate(['Gluten-free', 'Vegetarian', 'Vegan', 'Dairy-free']):
    c = CL(4 + j); bk.label(mn, 28, 4 + j, nm, bold=True, size=9); bk.calc(mn, 29, 4 + j, '=COUNTIF(%s6:%s25,"Yes")' % (c, c), '0'); bk.calc(mn, 30, 4 + j, '=IF(%s29<2,"Add options","OK")' % c)
bk.label(mn, 29, 2, 'Dishes that suit', bold=False); bk.label(mn, 30, 2, 'Check (at least 2)', bold=False); bk.cf_formula(mn, 'D30:G30', 'D30="Add options"', 'FEF3C7', '92400E')
dv_list(mn, 'D6:G25', '"Yes"'); dv_num(mn, 'C6:C25', 0)
dy = bk.sheet('Days'); widths(dy, {'A': 3, 'B': 13, 'C': 9, 'D': 8, 'E': 8, 'F': 8, 'G': 8, 'H': 9, 'I': 11, 'J': 11, 'K': 12, 'L': 13, 'M': 12, 'N': 22}); bk.banner(dy, 'Days', 'One row per breakfast day.', 2, 13)
bk.head(dy, 5, 2, ['Date', 'Guests', 'Gluten-free', 'Vegetarian', 'Vegan', 'Dairy-free', 'Rooms occupied', 'Standard guests', 'Breakfast cost', 'Cost per guest', 'Room revenue', 'Breakfast % of room revenue', 'Check'])
DAYS = [(d(2026, 12, 1), 6, 1, 1, 0, 0, 3), (d(2026, 12, 2), 8, 0, 2, 1, 1, 4), (d(2026, 12, 3), 4, 0, 0, 0, 0, 2), (d(2026, 12, 4), 10, 2, 1, 1, 0, 5), (d(2026, 12, 5), 7, 1, 0, 0, 1, 4)]
ND = 60
for k in range(ND):
    r = 6 + k; v = DAYS[k] if k < len(DAYS) else (None,) * 7
    bk.inp(dy, r, 2, v[0], DATE)
    for j in range(6): bk.inp(dy, r, 3 + j, v[1 + j], '0')
    bk.calc(dy, r, 9, '=IF(C%d="","",C%d-D%d-E%d-F%d-G%d)' % (r, r, r, r, r, r), '0')
    bk.calc(dy, r, 10, '=IF(C%d="","",ROUND((I%d*Costs!$C$6+D%d*Costs!$C$7+E%d*Costs!$C$8+F%d*Costs!$C$9+G%d*Costs!$C$10+C%d*Costs!$C$11)*(1+Costs!$C$12),2))' % (r, r, r, r, r, r, r), MONEY)
    bk.calc(dy, r, 11, '=IF(OR(C%d="",C%d=0),"",J%d/C%d)' % (r, r, r, r), MONEY)
    bk.calc(dy, r, 12, '=IF(H%d="","",H%d*Costs!$C$13)' % (r, r), MONEY)
    bk.calc(dy, r, 13, '=IF(OR(C%d="",N(L%d)=0),"",J%d/L%d)' % (r, r, r, r), PCT)
    bk.calc(dy, r, 14, '=IF(C%d="","",IF(I%d<0,"Special needs exceed guests",IF(M%d="","",IF(M%d>Costs!$C$14,"Over your limit","OK"))))' % (r, r, r, r))
dv_num(dy, 'C6:H%d' % (5 + ND), 0); bk.cf_formula(dy, 'N6:N%d' % (5 + ND), 'AND(N6<>"",N6<>"OK")')
sm = bk.sheet('Summary'); widths(sm, {'A': 3, 'B': 40, 'C': 16}); bk.banner(sm, 'Summary', 'Totals for all rows on Days.', 2, 2)
SMR = [('Breakfast days', '=COUNT(Days!C6:C%d)' % (5 + ND), '0'), ('Total guests', '=SUM(Days!C6:C%d)' % (5 + ND), '0'), ('Total breakfast cost', '=SUM(Days!J6:J%d)' % (5 + ND), MONEY), ('Average cost per guest', '=IF(C6>0,C7/C6,"n/a")', MONEY),
       ('Guests with a special diet', '=SUM(Days!D6:G%d)' % (5 + ND), '0'), ('Share of guests with a special diet', '=IF(C6>0,C9/C6,"n/a")', PCT), ('Total room revenue (rooms x rate)', '=SUM(Days!L6:L%d)' % (5 + ND), MONEY), ('Breakfast as % of room revenue', '=IF(C11>0,C7/C11,"n/a")', PCT)]
for i, (lab, fx, f) in enumerate(SMR): bk.label(sm, 5 + i, 2, lab, bold=lab.startswith('Total breakfast') or lab.startswith('Breakfast as')); bk.calc(sm, 5 + i, 3, fx, f)
# fix row offsets: rows start at 5
cst = dict(std=5.5, gf=8.8, veg=5.2, vegan=6.4, df=5.9, shared=1.2, spoil=.08, rate=140)
tot = 0; guests = 0; revs = 0; sp = 0; dcost = []
for (dd_, g, gf, v_, vg, df, rooms) in DAYS:
    std = g - gf - v_ - vg - df; c = round((std * cst['std'] + gf * cst['gf'] + v_ * cst['veg'] + vg * cst['vegan'] + df * cst['df'] + g * cst['shared']) * (1 + cst['spoil']), 2)
    dcost.append(c); tot += c; guests += g; revs += rooms * cst['rate']; sp += gf + v_ + vg + df
EXP = {('Days', 'I6'): 4, ('Days', 'J6'): dcost[0], ('Days', 'K6'): dcost[0] / 6, ('Days', 'L6'): 420, ('Days', 'M6'): dcost[0] / 420, ('Days', 'J9'): dcost[3], ('Days', 'N6'): 'OK', ('Days', 'J8'): dcost[2],
       ('Menu', 'D29'): 3, ('Menu', 'E29'): 6, ('Menu', 'F29'): 3, ('Menu', 'G29'): 3, ('Menu', 'D30'): 'OK', ('Summary', 'C5'): 5, ('Summary', 'C6'): guests, ('Summary', 'C7'): tot, ('Summary', 'C8'): tot / guests, ('Summary', 'C9'): sp, ('Summary', 'C11'): revs, ('Summary', 'C12'): tot / revs}
EXP[('Summary', 'C10')] = sp / guests
finish(bk, EXP)

# ================= D16 LODGING TAX AND LICENSE CALENDAR =================
bk = bk_ = Book('d20261206-D16', 'Lodging Tax and License Calendar', '#1E3A8A', '$25', 'Every filing and renewal in one list, with due-soon and overdue warnings, a tax worksheet and a filing log.')
bk.start('Keep every lodging tax filing, licence renewal and certificate in one list with its next due date. See what is overdue or due soon, work out the tax you owe each month from your own rate, and log each filing with its confirmation reference.',
  ['Settings: set the As-of date (type =TODAY() for live) and the rate your authority charges (the sample 9% is an example).', 'Obligations: one row per filing, licence or certificate: authority, frequency, next due date and how many days ahead you want a warning.', 'Upcoming shows the soonest due dates first. Status says OK, DUE SOON or OVERDUE.',
   'Tax Worksheet: type room revenue and the tax you actually collected for each month; see tax due and any difference.', 'Filing Log: record each filing (date, amount, confirmation reference). Move the Next due date forward after you file.'],
  ['Lodging tax, licence and filing rules differ by city, county and state. This workbook contains no rules and no rates of its own: you enter yours from your authority\'s official pages.', 'Some places require you to keep records for a number of years (one published example is three years). Ask your authority how long.',
   'This is a planning and record-keeping tool. It is not tax, legal or accounting advice. Sample names and dates are fictional.'])
NO, NF, NT = 25, 60, 12
se = bk.sheet('Settings'); widths(se, {'A': 3, 'B': 40, 'C': 20, 'D': 50}); bk.banner(se, 'Settings', 'Yellow = you type.', 2, 3)
bk.label(se, 6, 2, 'As-of date', bold=False); bk.inp(se, 6, 3, d(2026, 12, 1), DATE); bk.label(se, 7, 2, 'Lodging tax rate (your authority\'s rate)', bold=False); bk.inp(se, 7, 3, 0.09, '0.0%'); note(se, 7, 4, 'EXAMPLE only. Use the rate from your authority.')
bk.label(se, 8, 2, 'Property / business name', bold=False); bk.inp(se, 8, 3, 'Sample B&B'); dv_num(se, 'C7', 0, 0.5)
ob = bk.sheet('Obligations'); widths(ob, {'A': 3, 'B': 28, 'C': 16, 'D': 22, 'E': 12, 'F': 13, 'G': 10, 'H': 12, 'I': 11, 'J': 13, 'K': 30, 'L': 9, 'M': 10}); bk.banner(ob, 'Obligations', 'One row per filing, licence or certificate.', 2, 11)
bk.head(ob, 5, 2, ['Name', 'Type', 'Authority', 'Frequency', 'Next due', 'Warn days before', 'Status', 'Days to due', 'Last filed', 'Notes / link', 'Filings logged', 'Sort key'])
OBS = [('City lodging tax return', 'Tax filing', 'City finance dept', 'Monthly', d(2026, 12, 20), 7, d(2026, 11, 19), 'Filed online'), ('County tourism levy', 'Tax filing', 'County', 'Quarterly', d(2027, 1, 15), 14, d(2026, 10, 14), ''), ('Annual B&B licence', 'Licence renewal', 'City', 'Annual', d(2026, 12, 31), 30, d(2025, 12, 20), 'Renew before year end'),
       ('Fire safety certificate', 'Certificate', 'Fire authority', 'Annual', d(2027, 3, 1), 30, d(2026, 2, 25), ''), ('Insurance renewal', 'Other', 'Insurer', 'Annual', d(2026, 11, 28), 30, d(2025, 11, 27), 'Call broker')]
for k in range(NO):
    r = 6 + k; v = OBS[k] if k < len(OBS) else (None,) * 8
    bk.inp(ob, r, 2, v[0]); bk.inp(ob, r, 3, v[1]); bk.inp(ob, r, 4, v[2]); bk.inp(ob, r, 5, v[3]); bk.inp(ob, r, 6, v[4], DATE); bk.inp(ob, r, 7, v[5], '0')
    bk.calc(ob, r, 8, '=IF(OR(B%d="",F%d=""),"",IF(F%d<Settings!$C$6,"OVERDUE",IF(F%d-Settings!$C$6<=G%d,"DUE SOON","OK")))' % (r, r, r, r, r))
    bk.calc(ob, r, 9, '=IF(OR(B%d="",F%d=""),"",F%d-Settings!$C$6)' % (r, r, r), '0'); bk.inp(ob, r, 10, v[6], DATE); bk.inp(ob, r, 11, v[7])
    bk.calc(ob, r, 12, '=IF(B%d="","",COUNTIF(\'Filing Log\'!$B$6:$B$%d,B%d))' % (r, 5 + NF, r), '0'); bk.calc(ob, r, 13, '=IF(OR(B%d="",F%d=""),"",F%d+ROW()/100000)' % (r, r, r), '0.00000')
dv_list(ob, 'C6:C%d' % (5 + NO), '"Tax filing,Licence renewal,Certificate,Permit,Other"'); dv_list(ob, 'E6:E%d' % (5 + NO), '"Monthly,Quarterly,Twice a year,Annual,One-off"'); dv_num(ob, 'G6:G%d' % (5 + NO), 0, 365)
bk.cf_formula(ob, 'H6:H%d' % (5 + NO), 'H6="OVERDUE"'); bk.cf_formula(ob, 'H6:H%d' % (5 + NO), 'H6="DUE SOON"', 'FEF3C7', '92400E')
up = bk.sheet('Upcoming'); widths(up, {'A': 3, 'B': 5, 'C': 28, 'D': 16, 'E': 13, 'F': 12, 'G': 12}); bk.banner(up, 'Upcoming', 'Soonest first. Filled in automatically.', 2, 6)
bk.head(up, 5, 2, ['#', 'Name', 'Type', 'Next due', 'Status', 'Days to due'])
for k in range(1, NO + 1):
    r = 5 + k; up.cell(r, 2, k).font = Font(name=FONT, size=10, color='6B7280')
    mm = 'MATCH(SMALL(Obligations!$M$6:$M$%d,$B%d),Obligations!$M$6:$M$%d,0)' % (5 + NO, r, 5 + NO)
    for j, (col, fmt) in enumerate([('B', None), ('C', None), ('F', DATE), ('H', None), ('I', '0')]): bk.calc(up, r, 3 + j, '=IFERROR(INDEX(Obligations!$%s$6:$%s$%d,%s),"")' % (col, col, 5 + NO, mm), fmt, shade=False)
bk.cf_formula(up, 'F6:F%d' % (5 + NO), 'F6="OVERDUE"'); bk.cf_formula(up, 'F6:F%d' % (5 + NO), 'F6="DUE SOON"', 'FEF3C7', '92400E')
bk.label(up, 5 + NO + 2, 3, 'Overdue', bold=True); bk.calc(up, 5 + NO + 2, 4, '=COUNTIF(Obligations!H6:H%d,"OVERDUE")' % (5 + NO), '0'); bk.label(up, 5 + NO + 3, 3, 'Due soon', bold=True); bk.calc(up, 5 + NO + 3, 4, '=COUNTIF(Obligations!H6:H%d,"DUE SOON")' % (5 + NO), '0')
tw = bk.sheet('Tax Worksheet'); widths(tw, {'A': 3, 'B': 14, 'C': 16, 'D': 14, 'E': 18, 'F': 14, 'G': 28}); bk.banner(tw, 'Tax Worksheet', 'Tax due = room revenue x your rate on Settings.', 2, 6)
bk.head(tw, 5, 2, ['Month', 'Room revenue', 'Tax due', 'Tax collected from guests', 'Difference', 'Note'])
TWD = [(d(2026, 9, 1), 7600, 684), (d(2026, 10, 1), 9200, 810), (d(2026, 11, 1), 8400, 756)]
for k in range(NT):
    r = 6 + k; v = TWD[k] if k < len(TWD) else (None,) * 3
    bk.inp(tw, r, 2, v[0], 'mmm yyyy'); bk.inp(tw, r, 3, v[1], NUM2)
    bk.calc(tw, r, 4, '=IF(C%d="","",ROUND(C%d*Settings!$C$7,2))' % (r, r), NUM2); bk.inp(tw, r, 5, v[2], NUM2)
    bk.calc(tw, r, 6, '=IF(OR(C%d="",E%d=""),"",ROUND(E%d-D%d,2))' % (r, r, r, r), NUM2); bk.calc(tw, r, 7, '=IF(F%d="","",IF(F%d<-0.005,"Collected LESS than due",IF(F%d>0.005,"Collected MORE than due","OK")))' % (r, r, r))
bk.label(tw, 19, 2, 'Total', bold=True)
for col in 'CDEF': bk.calc(tw, 19, ord(col) - 64, '=SUM(%s6:%s17)' % (col, col), NUM2, bold=True)
bk.cf_neg(tw, 'F6:F17'); dv_num(tw, 'C6:C17', 0); dv_num(tw, 'E6:E17', 0)
fl = bk.sheet('Filing Log'); widths(fl, {'A': 3, 'B': 28, 'C': 16, 'D': 13, 'E': 14, 'F': 22, 'G': 14}); bk.banner(fl, 'Filing Log', 'One row per filing or renewal.', 2, 6)
bk.head(fl, 5, 2, ['Obligation (name)', 'Period', 'Date filed', 'Amount paid', 'Confirmation / reference', 'Filed by'])
FL = [('City lodging tax return', 'Oct 2026', d(2026, 11, 19), 810, 'REF-1042', 'Owner'), ('County tourism levy', 'Q3 2026', d(2026, 10, 14), 1820.5, 'REF-0977', 'Owner')]
for k in range(NF):
    r = 6 + k; v = FL[k] if k < len(FL) else (None,) * 6
    bk.inp(fl, r, 2, v[0]); bk.inp(fl, r, 3, v[1]); bk.inp(fl, r, 4, v[2], DATE); bk.inp(fl, r, 5, v[3], NUM2); bk.inp(fl, r, 6, v[4]); bk.inp(fl, r, 7, v[5])
dv_list(fl, 'B6:B%d' % (5 + NF), '=Obligations!$B$6:$B$%d' % (5 + NO))
asof = d(2026, 12, 1); nd = lambda x: (x - d(1899, 12, 30)).days
st = {}
for (nm, ty, au, fr, due, lead, lf, nt) in OBS: st[nm] = 'OVERDUE' if due < asof else ('DUE SOON' if (due - asof).days <= lead else 'OK')
order = sorted(OBS, key=lambda o: (o[4], OBS.index(o)))
EXP = {('Obligations', 'H6'): st['City lodging tax return'], ('Obligations', 'H7'): st['County tourism levy'], ('Obligations', 'H8'): st['Annual B&B licence'], ('Obligations', 'H9'): st['Fire safety certificate'], ('Obligations', 'H10'): st['Insurance renewal'],
       ('Obligations', 'I6'): 19, ('Obligations', 'I10'): -3, ('Obligations', 'L6'): 1, ('Obligations', 'L9'): 0,
       ('Upcoming', 'C6'): order[0][0], ('Upcoming', 'C7'): order[1][0], ('Upcoming', 'C8'): order[2][0], ('Upcoming', 'C10'): order[4][0], ('Upcoming', 'F6'): 'OVERDUE', ('Upcoming', 'D%d' % (5 + NO + 2)): 1, ('Upcoming', 'D%d' % (5 + NO + 3)): 1,
       ('Tax Worksheet', 'D6'): 684, ('Tax Worksheet', 'D7'): 828, ('Tax Worksheet', 'F7'): -18, ('Tax Worksheet', 'G7'): 'Collected LESS than due', ('Tax Worksheet', 'G8'): 'OK', ('Tax Worksheet', 'C19'): 25200, ('Tax Worksheet', 'D19'): 2268, ('Tax Worksheet', 'F19'): -18}
finish(bk, EXP)
# ================= D18 VISA CASE DOCUMENT CHECKLIST AND STATUS BOARD =================
bk = bk_ = Book('d20261206-D18', 'Case Document Checklist and Status Board', '#0F766E', '$29', 'Per-case document checklists, missing items, validity warnings and a stage board for a visa-help desk.')
bk.start('Keep a document checklist for every client case, see what is still missing, get a warning when a document will expire too soon for the travel date, and watch every case move through your stages on one board.',
  ['Cases: one row per client: destination or authority, travel date and stage.', 'Checklist: one row per document per case. Mark whether it is required, its status, the date it expires (if it expires) and how many days after travel it must still be valid, as stated by the official source for that destination.', 'Cases shows documents required, received, missing and percent complete for each case.', 'Missing: every outstanding required document across all cases. Board: how many cases are in each stage and which are ready to submit.'],
  ['Document rules and validity requirements differ by authority and change over time. Type the requirement from the official checklist and write where you found it in the Notes column.', 'This workbook records administrative status only. It gives no legal or eligibility advice and does not predict any decision.',
   'Names and dates are fictional. Store clients\' data securely and keep only what you need.'])
NC, NL = 40, 200
STAGES = '"Intake,Collecting documents,Ready to submit,Submitted,Decision received,Closed"'
cs = bk.sheet('Cases'); widths(cs, {'A': 3, 'B': 9, 'C': 22, 'D': 22, 'E': 13, 'F': 22, 'G': 10, 'H': 10, 'I': 10, 'J': 10, 'K': 28}); bk.banner(cs, 'Cases', 'One row per case.', 2, 10)
bk.head(cs, 5, 2, ['Case ID', 'Client', 'Destination / authority', 'Travel date', 'Stage', 'Docs required', 'Received', 'Missing', '% complete', 'Next step'])
CS = [('V001', 'Amina Khan', 'Schengen short stay', d(2027, 1, 20), 'Collecting documents'), ('V002', 'Bilal Ahmed', 'UK visitor', d(2027, 3, 5), 'Ready to submit'), ('V003', 'Sara Malik', 'Student visa (example)', d(2027, 2, 10), 'Intake')]
for k in range(NC):
    r = 6 + k; v = CS[k] if k < len(CS) else (None,) * 5
    for j in range(5): bk.inp(cs, r, 2 + j, v[j], DATE if j == 3 else None)
    bk.calc(cs, r, 7, '=IF(B%d="","",COUNTIFS(Checklist!$B$6:$B$%d,B%d,Checklist!$D$6:$D$%d,"Yes"))' % (r, 5 + NL, r, 5 + NL), '0')
    bk.calc(cs, r, 8, '=IF(B%d="","",COUNTIFS(Checklist!$B$6:$B$%d,B%d,Checklist!$D$6:$D$%d,"Yes",Checklist!$E$6:$E$%d,"Received"))' % (r, 5 + NL, r, 5 + NL, 5 + NL), '0')
    bk.calc(cs, r, 9, '=IF(B%d="","",G%d-H%d)' % (r, r, r), '0'); bk.calc(cs, r, 10, '=IF(OR(B%d="",G%d=0),"",H%d/G%d)' % (r, r, r, r), '0%')
    bk.calc(cs, r, 11, '=IF(B%d="","",IF(I%d>0,"Collect "&I%d&" more document(s)",IF(F%d="Ready to submit","Submit and update stage",IF(F%d="Intake","Open the checklist","Update the stage"))))' % (r, r, r, r, r))
dv_list(cs, 'F6:F%d' % (5 + NC), STAGES)
cl = bk.sheet('Checklist'); widths(cl, {'A': 3, 'B': 9, 'C': 28, 'D': 10, 'E': 17, 'F': 13, 'G': 13, 'H': 14, 'I': 18, 'J': 30, 'K': 9}); bk.banner(cl, 'Checklist', 'One row per document per case.', 2, 10)
bk.head(cl, 5, 2, ['Case ID', 'Document', 'Required?', 'Status', 'Date received', 'Expires on', 'Must be valid for (days after travel)', 'Validity check', 'Notes / source of the requirement', 'Missing #'])
CK = [('V001', 'Passport', 'Yes', 'Received', d(2026, 11, 10), d(2027, 9, 1), 90, 'Official checklist'), ('V001', 'Photos', 'Yes', 'Received', d(2026, 11, 10), None, None, ''), ('V001', 'Bank statement', 'Yes', 'Received', d(2026, 11, 20), None, None, ''), ('V001', 'Hotel booking', 'Yes', 'Missing', None, None, None, ''),
      ('V001', 'Travel insurance', 'Yes', 'Needs fix', d(2026, 11, 25), None, None, 'Cover dates wrong'), ('V001', 'Invitation letter', 'No', 'Missing', None, None, None, 'Not needed for this case'), ('V002', 'Passport', 'Yes', 'Received', d(2026, 11, 12), d(2027, 6, 1), 90, 'Official checklist'),
      ('V002', 'Application form', 'Yes', 'Received', d(2026, 11, 15), None, None, ''), ('V002', 'Photos', 'Yes', 'Received', d(2026, 11, 12), None, None, ''), ('V003', 'Passport', 'Yes', 'Missing', None, None, 180, 'Ask client'), ('V003', 'Photos', 'Yes', 'Missing', None, None, None, ''), ('V003', 'Offer letter', 'Yes', 'Needs translation', d(2026, 11, 28), None, None, '')]
for k in range(NL):
    r = 6 + k; v = CK[k] if k < len(CK) else (None,) * 8
    bk.inp(cl, r, 2, v[0]); bk.inp(cl, r, 3, v[1]); bk.inp(cl, r, 4, v[2]); bk.inp(cl, r, 5, v[3]); bk.inp(cl, r, 6, v[4], DATE); bk.inp(cl, r, 7, v[5], DATE); bk.inp(cl, r, 8, v[6], '0')
    tr = 'IFERROR(INDEX(Cases!$E$6:$E$%d,MATCH(B%d,Cases!$B$6:$B$%d,0)),"")' % (5 + NC, r, 5 + NC)
    bk.calc(cl, r, 9, '=IF(OR(B%d="",G%d="",H%d=""),"",IF(%s="","No travel date",IF(G%d<%s+H%d,"Expires too soon","OK")))' % (r, r, r, tr, r, tr, r)); bk.inp(cl, r, 10, v[7]); 
    bk.calc(cl, r, 11, '=IF(AND(B%d<>"",D%d="Yes",E%d<>"Received"),COUNTIFS($B$6:B%d,"<>",$D$6:D%d,"Yes",$E$6:E%d,"<>Received"),"")' % (r, r, r, r, r, r), '0')
dv_list(cl, 'D6:D%d' % (5 + NL), '"Yes,No"'); dv_list(cl, 'E6:E%d' % (5 + NL), '"Missing,Received,Needs translation,Needs fix"'); dv_list(cl, 'B6:B%d' % (5 + NL), '=Cases!$B$6:$B$%d' % (5 + NC)); dv_num(cl, 'H6:H%d' % (5 + NL), 0)
bk.cf_formula(cl, 'I6:I%d' % (5 + NL), 'I6="Expires too soon"')
mi = bk.sheet('Missing'); widths(mi, {'A': 3, 'B': 5, 'C': 9, 'D': 22, 'E': 28, 'F': 18}); bk.banner(mi, 'Missing documents', 'Required documents not yet received. Filled in automatically.', 2, 5)
bk.head(mi, 5, 2, ['#', 'Case ID', 'Client', 'Document', 'Status'])
for k in range(1, 41):
    r = 5 + k; mi.cell(r, 2, k).font = Font(name=FONT, size=10, color='6B7280'); mm = 'MATCH($B%d,Checklist!$K$6:$K$%d,0)' % (r, 5 + NL)
    bk.calc(mi, r, 3, '=IFERROR(INDEX(Checklist!$B$6:$B$%d,%s),"")' % (5 + NL, mm), None, shade=False)
    bk.calc(mi, r, 4, '=IFERROR(INDEX(Cases!$C$6:$C$%d,MATCH(C%d,Cases!$B$6:$B$%d,0)),"")' % (5 + NC, r, 5 + NC), None, shade=False)
    bk.calc(mi, r, 5, '=IFERROR(INDEX(Checklist!$C$6:$C$%d,%s),"")' % (5 + NL, mm), None, shade=False); bk.calc(mi, r, 6, '=IFERROR(INDEX(Checklist!$E$6:$E$%d,%s),"")' % (5 + NL, mm), None, shade=False)
bd = bk.sheet('Board'); widths(bd, {'A': 3, 'B': 28, 'C': 12}); bk.banner(bd, 'Board', 'Cases per stage.', 2, 2)
for i, stg in enumerate(['Intake', 'Collecting documents', 'Ready to submit', 'Submitted', 'Decision received', 'Closed']):
    bk.label(bd, 5 + i, 2, stg, bold=False); bk.calc(bd, 5 + i, 3, '=COUNTIF(Cases!$F$6:$F$%d,B%d)' % (5 + NC, 5 + i), '0')
bk.label(bd, 12, 2, 'Total cases', bold=True); bk.calc(bd, 12, 3, '=SUM(C5:C10)', '0', bold=True)
bk.label(bd, 13, 2, 'Missing required documents (all cases)', bold=True); bk.calc(bd, 13, 3, '=SUM(Cases!I6:I%d)' % (5 + NC), '0', bold=True)
bk.label(bd, 14, 2, 'Documents expiring too soon', bold=True); bk.calc(bd, 14, 3, '=COUNTIF(Checklist!I6:I%d,"Expires too soon")' % (5 + NL), '0', bold=True)
bk.label(bd, 15, 2, '"Ready to submit" cases still missing documents', bold=True); bk.calc(bd, 15, 3, '=COUNTIFS(Cases!F6:F%d,"Ready to submit",Cases!I6:I%d,">0")' % (5 + NC, 5 + NC), '0', bold=True)
EXP = {('Cases', 'G6'): 5, ('Cases', 'H6'): 3, ('Cases', 'I6'): 2, ('Cases', 'J6'): 0.6, ('Cases', 'K6'): 'Collect 2 more document(s)', ('Cases', 'G7'): 3, ('Cases', 'I7'): 0, ('Cases', 'K7'): 'Submit and update stage', ('Cases', 'G8'): 3, ('Cases', 'I8'): 3, ('Cases', 'J8'): 0, ('Cases', 'K8'): 'Collect 3 more document(s)',
       ('Checklist', 'I6'): 'OK', ('Checklist', 'I12'): 'Expires too soon', ('Checklist', 'I15'): '', ('Checklist', 'K9'): 1, ('Checklist', 'K10'): 2, ('Checklist', 'K15'): 3, ('Checklist', 'K16'): 4, ('Checklist', 'K17'): 5,
       ('Missing', 'C6'): 'V001', ('Missing', 'E6'): 'Hotel booking', ('Missing', 'E7'): 'Travel insurance', ('Missing', 'D6'): 'Amina Khan', ('Missing', 'C7'): 'V001', ('Missing', 'C8'): 'V003', ('Missing', 'E10'): 'Offer letter', ('Missing', 'F10'): 'Needs translation',
       ('Board', 'C5'): 1, ('Board', 'C6'): 1, ('Board', 'C7'): 1, ('Board', 'C12'): 3, ('Board', 'C13'): 5, ('Board', 'C14'): 1, ('Board', 'C15'): 0}
EXP.pop(('Checklist', 'I15'))
finish(bk, EXP)
# ================= D19 PASSPORT AND DOCUMENT CUSTODY LOG =================
bk = bk_ = Book('d20261206-D19', 'Passport and Document Custody Log', '#7C2D12', '$19', 'Who handed over which document, when it should go back and who has it now.')
bk.start('Record every passport or document a client hands to your desk: when, by whom, why, and when it should go back. See what you are holding, what is overdue for return, and print a handover slip for the client.',
  ['Custody: one row each time a document comes in. Fill the client, case ID, item, a short detail (last 4 characters only), who received it, the purpose and the expected return date.', 'When you hand it back, fill Returned on and Returned to. Status changes to Returned.', 'Set the As-of date on Settings (or type =TODAY()). Overdue means still held after the expected return date.',
   'Summary: items held, overdue, returned and the longest time any item has been held. Overdue list: everything past its return date. Slip: pick an entry number and print a handover slip with signature lines.'],
  ['Do not type full passport or ID numbers into this workbook. Write only a short reference such as the last four characters or a description.', 'Keep this file and the documents in a secure place. Rules about holding clients\' identity documents differ by place and some places restrict it: check yours.', 'This is a record-keeping tool, not legal advice. Names and dates are fictional.'])
NCU = 100
st_ = bk.sheet('Settings'); widths(st_, {'A': 3, 'B': 30, 'C': 40}); bk.banner(st_, 'Settings', 'Yellow = you type.', 2, 2)
bk.label(st_, 6, 2, 'As-of date', bold=False); bk.inp(st_, 6, 3, d(2026, 12, 1), DATE); bk.label(st_, 7, 2, 'Desk name', bold=False); bk.inp(st_, 7, 3, 'Sample Visa Help Desk'); bk.label(st_, 8, 2, 'Desk contact line', bold=False); bk.inp(st_, 8, 3, '12 Example Road   Tel 000-0000000'); bk.label(st_, 9, 2, 'Entry prefix', bold=False); bk.inp(st_, 9, 3, 'CUS-')
cu = bk.sheet('Custody'); widths(cu, {'A': 3, 'B': 11, 'C': 13, 'D': 20, 'E': 9, 'F': 16, 'G': 18, 'H': 14, 'I': 22, 'J': 14, 'K': 13, 'L': 14, 'M': 11, 'N': 9, 'O': 9, 'P': 9}); bk.banner(cu, 'Custody', 'One row per document received.', 2, 15)
bk.head(cu, 5, 2, ['Entry no.', 'Date received', 'Client', 'Case ID', 'Item', 'Detail (last 4 only)', 'Received by', 'Purpose', 'Expected return', 'Returned on', 'Returned to', 'Status', 'Days held', 'Overdue #', 'Open days'])
CU = [(d(2026, 11, 2), 'Amina Khan', 'C001', 'Passport', 'last 4: 1234', 'Staff A', 'Visa submission', d(2026, 11, 20), d(2026, 11, 18), 'Client'), (d(2026, 11, 10), 'Bilal Ahmed', 'V002', 'Passport', 'last 4: 5678', 'Staff A', 'Visa submission', d(2026, 11, 28), None, None),
      (d(2026, 11, 10), 'Bilal Ahmed', 'V002', 'Photos', '4 prints', 'Staff B', 'Application', d(2026, 12, 10), None, None), (d(2026, 11, 25), 'Sara Malik', 'V003', 'Passport', 'last 4: 9012', 'Staff B', 'Document check', d(2026, 12, 15), None, None),
      (d(2026, 11, 25), 'Sara Malik', 'V003', 'Certificate', 'Degree copy', 'Staff B', 'Translation', d(2026, 12, 15), None, None), (d(2026, 10, 15), 'Omar Raza', 'C004', 'Passport', 'last 4: 3456', 'Staff A', 'Visa submission', d(2026, 10, 30), d(2026, 10, 30), 'Client')]
for k in range(NCU):
    r = 6 + k; v = CU[k] if k < len(CU) else (None,) * 10
    bk.calc(cu, r, 2, '=IF(D%d="","",Settings!$C$9&TEXT(ROW()-5,"0000"))' % r); bk.inp(cu, r, 3, v[0], DATE)
    for j, f in enumerate([None, None, None, None, None, None, DATE, DATE, None]): bk.inp(cu, r, 4 + j, v[1 + j], f)
    bk.calc(cu, r, 13, '=IF(D%d="","",IF(K%d<>"","Returned",IF(AND(J%d<>"",Settings!$C$6>J%d),"OVERDUE","Held")))' % (r, r, r, r))
    bk.calc(cu, r, 14, '=IF(D%d="","",IF(K%d<>"",K%d-C%d,Settings!$C$6-C%d))' % (r, r, r, r, r), '0')
    bk.calc(cu, r, 15, '=IF(M%d="OVERDUE",COUNTIF($M$6:M%d,"OVERDUE"),"")' % (r, r), '0'); bk.calc(cu, r, 16, '=IF(OR(M%d="Held",M%d="OVERDUE"),N%d,"")' % (r, r, r), '0')
dv_list(cu, 'F6:F%d' % (5 + NCU), '"Passport,Photos,Certificate,Bank letter,Other"'); bk.cf_formula(cu, 'M6:M%d' % (5 + NCU), 'M6="OVERDUE"'); cu.freeze_panes = 'D6'
sm = bk.sheet('Summary'); widths(sm, {'A': 3, 'B': 38, 'C': 14}); bk.banner(sm, 'Summary', 'All formulas.', 2, 2)
for i, (lab, fx) in enumerate([('Items currently held (not yet overdue)', '=COUNTIF(Custody!M6:M%d,"Held")' % (5 + NCU)), ('Items overdue for return', '=COUNTIF(Custody!M6:M%d,"OVERDUE")' % (5 + NCU)), ('Items returned', '=COUNTIF(Custody!M6:M%d,"Returned")' % (5 + NCU)), ('Longest time an item has been held (days)', '=MAX(Custody!P6:P%d)' % (5 + NCU)), ('Total items still with us (held + overdue)', '=C5+C6')]):
    bk.label(sm, 5 + i, 2, lab, bold=False); bk.calc(sm, 5 + i, 3, fx, '0')
ov = bk.sheet('Overdue'); widths(ov, {'A': 3, 'B': 5, 'C': 11, 'D': 22, 'E': 14, 'F': 14, 'G': 14, 'H': 11}); bk.banner(ov, 'Overdue for return', 'Filled in automatically.', 2, 7)
bk.head(ov, 5, 2, ['#', 'Entry no.', 'Client', 'Item', 'Received', 'Expected return', 'Days held'])
for k in range(1, 21):
    r = 5 + k; ov.cell(r, 2, k).font = Font(name=FONT, size=10, color='6B7280'); mm = 'MATCH($B%d,Custody!$O$6:$O$%d,0)' % (r, 5 + NCU)
    for j, (col, fmt) in enumerate([('B', None), ('D', None), ('F', None), ('C', DATE), ('J', DATE), ('N', '0')]): bk.calc(ov, r, 3 + j, '=IFERROR(INDEX(Custody!$%s$6:$%s$%d,%s),"")' % (col, col, 5 + NCU, mm), fmt, shade=False)
sp = bk.sheet('Slip'); widths(sp, {'A': 3, 'B': 30, 'C': 40}); bk.banner(sp, 'Handover slip', 'Pick an entry number, then print.', 2, 2)
bk.label(sp, 5, 2, 'Entry number'); bk.inp(sp, 5, 3, 'CUS-0002'); dv_list(sp, 'C5', '=Custody!$B$6:$B$%d' % (5 + NCU))
mm = 'MATCH($C$5,Custody!$B$6:$B$%d,0)' % (5 + NCU)
SL = [('Desk', '=Settings!$C$7', None), ('Contact', '=Settings!$C$8', None), ('Client', 'D', None), ('Case ID', 'E', None), ('Item', 'F', None), ('Detail', 'G', None), ('Received on', 'C', DATE), ('Received by', 'H', None), ('Purpose', 'I', None), ('Expected return', 'J', DATE), ('Returned on', 'K', DATE), ('Returned to', 'L', None), ('Status', 'M', None)]
for i, (lab, c_, f) in enumerate(SL):
    r = 7 + i; bk.label(sp, r, 2, lab, bold=True)
    bk.calc(sp, r, 3, c_ if c_.startswith('=') else '=IFERROR(INDEX(Custody!$%s$6:$%s$%d,%s)&"","")' % (c_, c_, 5 + NCU, mm) if f is None else '=IFERROR(INDEX(Custody!$%s$6:$%s$%d,%s),"")' % (c_, c_, 5 + NCU, mm), f)
sp.cell(22, 2, 'Handed over by client: ____________________   Date: ___________').font = Font(name=FONT, size=11)
sp.cell(24, 2, 'Returned to client: ____________________   Date: ___________').font = Font(name=FONT, size=11)
note(sp, 26, 2, 'Keep the signed slip with the case file. Add what your local rules require.'); sp.print_area = 'B2:C26'; sp.fit_one = True
cust = [(c[0], c[1], c[3], c[7], c[8], c[9]) for c in CU]
def stat(c): return 'Returned' if c[9] else ('OVERDUE' if c[8] and asof > c[7] else 'Held')
held = sum(1 for c in CU if (not c[9]) and not (asof > c[7])); over = sum(1 for c in CU if (not c[9]) and asof > c[7]); ret = sum(1 for c in CU if c[9])
days = [(c[8] if c[8] else asof) - c[0] for c in CU]
EXP = {('Custody', 'B6'): 'CUS-0001', ('Custody', 'B11'): 'CUS-0006', ('Custody', 'M6'): 'Returned', ('Custody', 'M7'): 'OVERDUE', ('Custody', 'M8'): 'Held', ('Custody', 'N6'): 16, ('Custody', 'N7'): 21, ('Custody', 'N8'): 21, ('Custody', 'N9'): 6, ('Custody', 'N11'): 15, ('Custody', 'O7'): 1,
       ('Summary', 'C5'): 3, ('Summary', 'C6'): 1, ('Summary', 'C7'): 2, ('Summary', 'C8'): 21, ('Summary', 'C9'): 4, ('Overdue', 'C6'): 'CUS-0002', ('Overdue', 'D6'): 'Bilal Ahmed', ('Overdue', 'E6'): 'Passport', ('Overdue', 'H6'): 21, ('Overdue', 'C7'): '',
       ('Slip', 'C9'): 'Bilal Ahmed', ('Slip', 'C11'): 'Passport', ('Slip', 'C19'): 'OVERDUE', ('Slip', 'C16'): (d(2026, 11, 28) - d(1899, 12, 30)).days}
EXP.pop(('Overdue', 'C7'))
finish(bk, EXP)
json.dump(META, open('meta.json', 'w'), indent=1, default=str)
