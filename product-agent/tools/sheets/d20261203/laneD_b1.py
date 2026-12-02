# Lane D 2026-12-03 build1 spreadsheets: egg cost calculator + honey jar cost calculator. usage: python3 laneD_b1.py <outdir>
import sys, os, json, math
sys.path.insert(0, '..')
from xl import *
from openpyxl.styles import Protection
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
meta = []
def dv_num(ws, rng, lo=0, hi=None, pct=False):
    d = DataValidation(type='decimal', operator='between' if hi is not None else 'greaterThanOrEqual', formula1=str(lo), formula2=str(hi) if hi is not None else None, allow_blank=True)
    d.error = 'Enter a number' + (' between %s and %s' % (lo, hi) if hi is not None else ' of %s or more' % lo); d.showErrorMessage = True; ws.add_data_validation(d); d.add(rng)
def lock(bk):
    for ws in bk.wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if c.fill and c.fill.fgColor and c.fill.fgColor.rgb in ('00FFF4C2', 'FFFFF4C2'): c.protection = Protection(locked=False)
        ws.protection.sheet = True; ws.protection.formatColumns = False; ws.protection.formatRows = False
def widths(ws, w):
    for k, v in w.items(): ws.column_dimensions[k].width = v
# =============== D02 EGG COST ===============
bk = Book('d20261203-D02', 'True Cost per Dozen and Egg Price Calculator', '#B45309', '$12', 'Know what a dozen really costs you, then price it for every channel.')
bk.start('Enter your own flock numbers (feed, cartons, labels, bedding, labor) and see your true cost per dozen with and without your time, a price table for neighbors, farmers market and store/wholesale, break-even hens, and what happens if feed gets more expensive.',
  ['Open the Inputs sheet. Yellow cells are yours: replace the sample flock (12 hens, 70% lay rate, $24 for a 50 lb bag) with your own numbers.', 'Read the Costs sheet: cost per dozen without labor and with labor, plus a feed pounds per dozen check against a reference figure you can edit.', 'Open Pricing: enter your price and fee for each selling channel and see margin per dozen and per month. Set a target margin to get a suggested price.', 'Open Sensitivity to see cost and margin if feed goes up 10, 20 or 30 percent.', 'Check the Checks cell on the Costs sheet: channel shares must add up to 100 percent.'],
  ['Reference only: a University of Maryland Extension backyard flock budget is often quoted at about $3.37 cost per dozen (excluding labor) and 4.5 lb of feed per dozen. These figures come from a search summary and were not re-verified; your own numbers matter more. Type your own reference on the Inputs sheet.', 'Hens lay less as they age and in winter. Use your own average lay rate for the period you are planning.', 'Prices and costs are examples only. No legal, tax or egg-handling rules are included: check your own state or country rules for selling eggs.'])
ws = bk.sheet('Inputs'); widths(ws, {'A': 3, 'B': 52, 'C': 16, 'D': 58}); bk.banner(ws, 'Inputs', 'Yellow = you type. Sample flock shown.', 2)
IN = [  # label, value, fmt, note, key
 ('Number of laying hens', 12, INT, 'Hens that are actually laying', 'hens'),
 ('Average lay rate (eggs per hen per day, as %)', 0.70, '0%', '70% = 7 eggs per 10 hens per day', 'lay'),
 ('Days per month', 30.4, '0.0', '365 / 12 = 30.4', 'days'),
 ('Feed bag price ($)', 24, MONEY, 'Price you pay per bag', 'bagp'),
 ('Feed bag size (lb)', 50, INT, '', 'bagl'),
 ('Feed eaten per hen per day (lb)', 0.25, '0.00', 'About 1/4 lb is a common rule of thumb; weigh your own', 'fpd'),
 ('Bedding per month ($)', 15, MONEY, 'Shavings, straw, litter', 'bed'),
 ('Egg carton cost, each ($)', 0.35, MONEY, 'One carton per dozen', 'cart'),
 ('Label or sticker per dozen ($)', 0.05, MONEY, '', 'lab'),
 ('Vet, supplements, other per month ($)', 10, MONEY, 'Grit, oyster shell, wormer, electricity share', 'oth'),
 ('Labor hours per week', 3, '0.0', 'Feeding, collecting, washing, packing, deliveries', 'hrs'),
 ('Your labor rate ($ per hour)', 12, MONEY, 'What your time is worth to you', 'rate'),
 ('Reference cost per dozen, excluding labor ($)', 3.37, MONEY, 'REFERENCE ONLY. Extension backyard budget, not re-verified. Replace with your own benchmark.', 'refc'),
 ('Reference feed per dozen (lb)', 4.5, '0.0', 'REFERENCE ONLY. Editable.', 'reff'),
 ('Target margin on price (%)', 0.30, '0%', 'Profit as % of selling price', 'tm'),
]
I = {}
for i, (lab, v, f, note, key) in enumerate(IN):
    r = 6 + i; bk.label(ws, r, 2, lab, bold=False); bk.inp(ws, r, 3, v, f); I[key] = 'Inputs!$C$%d' % r
    ws.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
dv_num(ws, 'C6:C20', 0); dv_num(ws, 'C7', 0, 1); dv_num(ws, 'C20', 0, 0.95)
cs = bk.sheet('Costs'); widths(cs, {'A': 3, 'B': 46, 'C': 18, 'D': 54}); bk.banner(cs, 'Costs', 'Every number here is a formula. Do not overwrite grey cells.', 2)
CR = [
 ('Eggs per month', '=%(hens)s*%(lay)s*%(days)s' % I, NUM, 'hens x lay rate x days'),
 ('Dozens per month', '=C6/12', NUM, ''),
 ('Feed eaten per month (lb)', '=%(hens)s*%(fpd)s*%(days)s' % I, NUM, ''),
 ('Feed cost per month', '=C8/%(bagl)s*%(bagp)s' % I, MONEY, 'lb / bag size x bag price'),
 ('Bedding per month', '=%(bed)s' % I, MONEY, ''),
 ('Cartons per month', '=C7*%(cart)s' % I, MONEY, ''),
 ('Labels per month', '=C7*%(lab)s' % I, MONEY, ''),
 ('Vet and other per month', '=%(oth)s' % I, MONEY, ''),
 ('TOTAL cost per month, without labor', '=SUM(C9:C13)', MONEY, ''),
 ('Labor per month', '=%(hrs)s*52/12*%(rate)s' % I, MONEY, 'hours per week x 52 / 12 x rate'),
 ('TOTAL cost per month, with labor', '=C14+C15', MONEY, ''),
 ('COST PER DOZEN, without labor', '=IF(C7>0,C14/C7,"n/a")', MONEY, ''),
 ('COST PER DOZEN, with labor', '=IF(C7>0,C16/C7,"n/a")', MONEY, ''),
 ('Feed cost per dozen', '=IF(C7>0,C9/C7,"n/a")', MONEY, ''),
 ('Feed pounds per dozen', '=IF(C7>0,C8/C7,"n/a")', NUM, ''),
 ('Feed pounds per dozen vs your reference', '=IF(C7>0,IF(C20>%(reff)s,"Above reference by "&TEXT(C20-%(reff)s,"0.0")&" lb","At or below reference"),"n/a")' % I, None, 'Reference is on Inputs; a gap can mean waste, low lay rate or a different breed'),
 ('Your cost per dozen (no labor) vs reference', '=IF(C7>0,C17-%(refc)s,"n/a")' % I, MONEY, 'Positive = you spend more than the reference'),
]
for i, (lab, fx, f, note) in enumerate(CR):
    r = 6 + i; bold = lab.isupper() or lab.startswith('TOTAL') or lab.startswith('COST')
    bk.label(cs, r, 2, lab, bold=bold)
    bk.calc(cs, r, 3, fx, f, bold=bold); cs.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
bk.cf_formula(cs, 'C21', 'LEFT($C$21,5)="Above"', 'FEF3C7', '92400E')
ws_p = bk.sheet('Pricing'); widths(ws_p, {'A': 3, 'B': 28, 'C': 15, 'D': 13, 'E': 13, 'F': 15, 'G': 15, 'H': 15, 'I': 15, 'J': 17, 'K': 17}); bk.banner(ws_p, 'Pricing', 'Price for each channel. Net price = list price after discount and fees.', 2)
hd = ['Channel', 'List price per dozen', 'Discount off list (%)', 'Fee or commission (%)', 'Net price per dozen', 'Margin per dozen (with labor)', 'Margin %', 'Share of eggs sold (%)', 'Profit per month', 'Suggested price for target margin']
bk.head(ws_p, 5, 2, hd)
CH = [('Neighbors / direct', 5.0, 0, 0, 0.5), ('Farmers market', 6.0, 0, 0.08, 0.3), ('Store / wholesale', 6.0, 0.35, 0, 0.2)]
for i, (n, p, dsc, fee, sh) in enumerate(CH):
    r = 6 + i; bk.inp(ws_p, r, 2, n); bk.inp(ws_p, r, 3, p, MONEY); bk.inp(ws_p, r, 4, dsc, '0%'); bk.inp(ws_p, r, 5, fee, '0%')
    bk.calc(ws_p, r, 6, '=C%d*(1-D%d)*(1-E%d)' % (r, r, r), MONEY)
    bk.calc(ws_p, r, 7, '=IF(Costs!$C$7>0,F%d-Costs!$C$18,"n/a")' % r, MONEY)
    bk.calc(ws_p, r, 8, '=IF(AND(ISNUMBER(G%d),F%d>0),G%d/F%d,"n/a")' % (r, r, r, r), PCT)
    bk.inp(ws_p, r, 9, sh, '0%')
    bk.calc(ws_p, r, 10, '=IF(ISNUMBER(G%d),G%d*I%d*Costs!$C$7,"n/a")' % (r, r, r), MONEY)
    bk.calc(ws_p, r, 11, '=IF(AND(ISNUMBER(Costs!$C$18),(1-D%d)*(1-E%d)*(1-%s)>0),Costs!$C$18/(1-%s)/((1-D%d)*(1-E%d)),"n/a")' % (r, r, I['tm'], I['tm'], r, r), MONEY)
bk.cf_neg(ws_p, 'G6:G8'); dv_num(ws_p, 'D6:E8', 0, 0.95); dv_num(ws_p, 'I6:I8', 0, 1); dv_num(ws_p, 'C6:C8', 0)
bk.label(ws_p, 10, 2, 'Check: shares add up to'); bk.calc(ws_p, 10, 3, '=SUM(I6:I8)', '0%'); bk.calc(ws_p, 10, 4, '=IF(ROUND(C10,4)=1,"OK","Shares must total 100%")')
bk.label(ws_p, 12, 2, 'Blended net price per dozen'); bk.calc(ws_p, 12, 3, '=SUMPRODUCT(F6:F8,I6:I8)', MONEY)
bk.label(ws_p, 13, 2, 'Blended margin per dozen'); bk.calc(ws_p, 13, 3, '=IF(ISNUMBER(Costs!C18),C12-Costs!C18,"n/a")', MONEY)
bk.label(ws_p, 14, 2, 'Total profit per month'); bk.calc(ws_p, 14, 3, '=SUM(J6:J8)', MONEY, bold=True)
bk.label(ws_p, 15, 2, 'Total profit per month, without labor'); bk.calc(ws_p, 15, 3, '=C12*Costs!C7-Costs!C14', MONEY)
bk.label(ws_p, 17, 2, 'BREAK-EVEN HENS', color=bk.accent, size=12)
bk.label(ws_p, 18, 2, 'Fixed costs per month (bedding, other, labor)'); bk.calc(ws_p, 18, 3, '=Costs!C10+Costs!C13+Costs!C15', MONEY)
bk.label(ws_p, 19, 2, 'Contribution per hen per month'); bk.calc(ws_p, 19, 3, '=%s*%s/12*(C12-%s-%s)-%s*%s/%s*%s' % (I['lay'], I['days'], I['cart'], I['lab'], I['fpd'], I['days'], I['bagl'], I['bagp']), MONEY)
bk.label(ws_p, 20, 2, 'Break-even number of hens'); bk.calc(ws_p, 20, 3, '=IF(C19>0,ROUNDUP(C18/C19,0),"Not profitable at these prices")', INT, bold=True)
sn = bk.sheet('Sensitivity'); widths(sn, {'A': 3, 'B': 40, 'C': 16, 'D': 16, 'E': 16, 'F': 16}); bk.banner(sn, 'Sensitivity', 'What if feed costs more? Change the yellow percentages.', 2)
bk.head(sn, 5, 2, ['', 'Scenario 1', 'Scenario 2', 'Scenario 3', 'Scenario 4'])
bk.label(sn, 6, 2, 'Feed price change', bold=False)
for j, v in enumerate([0, 0.10, 0.20, 0.30]): bk.inp(sn, 6, 3 + j, v, '0%')
labs = ['Feed cost per month', 'Cost per month, with labor', 'Cost per dozen, with labor', 'Blended margin per dozen', 'Profit per month']
for k, lab in enumerate(labs): bk.label(sn, 7 + k, 2, lab, bold=False)
for j in range(4):
    c = CL(3 + j)
    bk.calc(sn, 7, 3 + j, '=Costs!$C$9*(1+%s6)' % c, MONEY)
    bk.calc(sn, 8, 3 + j, '=Costs!$C$16-Costs!$C$9+%s7' % c, MONEY)
    bk.calc(sn, 9, 3 + j, '=IF(Costs!$C$7>0,%s8/Costs!$C$7,"n/a")' % c, MONEY)
    bk.calc(sn, 10, 3 + j, '=IF(ISNUMBER(%s9),Pricing!$C$12-%s9,"n/a")' % (c, c), MONEY)
    bk.calc(sn, 11, 3 + j, '=IF(ISNUMBER(%s10),%s10*Costs!$C$7,"n/a")' % (c, c), MONEY, bold=True)
bk.cf_neg(sn, 'C10:F11'); dv_num(sn, 'C6:F6', -0.5, 2)
# python expected values
h, lay, days, bp, bl, fpd, bed, cart, lab, oth, hrs, rate = 12, .70, 30.4, 24, 50, .25, 15, .35, .05, 10, 3, 12
eggs = h * lay * days; doz = eggs / 12; fl = h * fpd * days; fc = fl / bl * bp; tot = fc + bed + doz * cart + doz * lab + oth; labor = hrs * 52 / 12 * rate
cpd = tot / doz; cpdl = (tot + labor) / doz
def net(p, d, f): return p * (1 - d) * (1 - f)
nets = [net(5, 0, 0), net(6, 0, .08), net(6, .35, 0)]; shares = [.5, .3, .2]; blend = sum(a * b for a, b in zip(nets, shares))
contrib = lay * days / 12 * (blend - cart - lab) - fpd * days / bl * bp; fixed = bed + oth + labor
EXP = {('Costs', 'C7'): doz, ('Costs', 'C9'): fc, ('Costs', 'C14'): tot, ('Costs', 'C16'): tot + labor, ('Costs', 'C17'): cpd, ('Costs', 'C18'): cpdl, ('Costs', 'C20'): fl / doz,
  ('Pricing', 'F7'): nets[1], ('Pricing', 'G6'): nets[0] - cpdl, ('Pricing', 'C12'): blend, ('Pricing', 'C14'): (blend - cpdl) * doz, ('Pricing', 'C20'): math.ceil(fixed / contrib),
  ('Pricing', 'K6'): cpdl / (1 - .30), ('Sensitivity', 'E9'): (tot + labor - fc + fc * 1.2) / doz, ('Sensitivity', 'F11'): (blend - (tot + labor - fc + fc * 1.3) / doz) * doz}
for (s, c), v in EXP.items(): bk.check(s, c, round(v, 6), 0.001, 'hand-computed in Python from the sample flock')
lock(bk); p = bk.save(OUT)
meta.append({'id': bk.id, 'file': p, 'checks': bk.checks, 'na_ok': []})
# =============== D12 HONEY JAR COST ===============
Book.REG.clear()
bk = Book('d20261203-D12', 'Honey Jar True Cost and Price Calculator', '#CA8A04', '$12', 'Cost per jar by size, prices that reach your margin, and market-day break-even.')
bk.start('Add jars, lids, labels, bottling time, hive upkeep and a share of your equipment to see what each jar size really costs, the market, retail and wholesale price that reaches your target margin, and how many jars you must sell to cover a market day.',
  ['Open Inputs: yellow cells are yours. Replace the sample harvest (100 lb) and costs with your own.', 'In the size table on Inputs, set the share of your honey that goes into each jar size (shares must total 100%).', 'Open Jar Cost to see the all-in cost per jar for each size.', 'Open Prices: set your target margins and fees, see the price for market, retail and wholesale, and compare with the price you charge now.', 'Open Market Day: enter booth fee, travel and hours to see break-even jars and expected profit.'],
  ['Margin guide: some extension and beekeeping guides suggest sideliners add roughly 40 to 60 percent margin. This is a blog-level rule of thumb, shown as a flag only. Your own targets drive every price here.', 'Honey is sold by net weight in ounces. Jar sizes here are net ounces of honey.', 'Rules for labeling, licensing and selling honey differ by place. This workbook includes none of them.'])
ws = bk.sheet('Inputs'); widths(ws, {'A': 3, 'B': 50, 'C': 15, 'D': 15, 'E': 15, 'F': 15, 'G': 15}); bk.banner(ws, 'Inputs', 'Yellow = you type. Sample harvest shown.', 2)
IN = [('Honey harvested to bottle (lb)', 100, NUM, 'harv'), ('Hive upkeep cost per lb of honey ($)', 1.50, MONEY, 'upk'), ('Extracting hours', 4, '0.0', 'exh'), ('Bottling and labeling hours', 5, '0.0', 'bth'), ('Your labor rate ($ per hour)', 12, MONEY, 'rate'),
      ('Equipment cost, total ($)', 1500, MONEY, 'eq'), ('Years the equipment lasts', 10, '0', 'yrs'), ('Harvests (batches) per year', 2, '0', 'bpy'), ('Rounding for prices (nearest $)', 0.25, MONEY, 'rnd')]
I = {}
for i, (lab, v, f, key) in enumerate(IN): r = 6 + i; bk.label(ws, r, 2, lab, bold=False); bk.inp(ws, r, 3, v, f); I[key] = 'Inputs!$C$%d' % r
dv_num(ws, 'C6:C14', 0)
bk.label(ws, 16, 2, 'JAR SIZES', color=bk.accent, size=12)
bk.head(ws, 17, 2, ['Size (label)', 'Net oz of honey', 'Jar cost ($)', 'Lid cost ($)', 'Label cost ($)', 'Share of honey (%)'])
SZ = [('6 oz', 6, .70, .20, .12, .2), ('12 oz', 12, 0.95, .25, .12, .5), ('1 lb (16 oz)', 16, 1.20, .30, .12, .2), ('2 lb (32 oz)', 32, 1.90, .40, .15, .1)]
for i, s in enumerate(SZ):
    r = 18 + i; bk.inp(ws, r, 2, s[0]); bk.inp(ws, r, 3, s[1], '0'); bk.inp(ws, r, 4, s[2], MONEY); bk.inp(ws, r, 5, s[3], MONEY); bk.inp(ws, r, 6, s[4], MONEY); bk.inp(ws, r, 7, s[5], '0%')
bk.label(ws, 22, 2, 'Check: shares add up to'); bk.calc(ws, 22, 7, '=SUM(G18:G21)', '0%'); bk.calc(ws, 22, 6, '=IF(ROUND(G22,4)=1,"OK","Must be 100%")')
dv_num(ws, 'C18:G21', 0); dv_num(ws, 'G18:G21', 0, 1)
jc = bk.sheet('Jar Cost'); widths(jc, {'A': 3, 'B': 18, 'C': 12, 'D': 12, 'E': 14, 'F': 14, 'G': 14, 'H': 14, 'I': 14, 'J': 16}); bk.banner(jc, 'Jar Cost', 'All formulas. Cost per jar includes honey upkeep, labor and equipment share.', 2)
bk.head(jc, 5, 2, ['Size', 'Net oz', 'Jars made (whole)', 'Supplies per jar', 'Hive upkeep per jar', 'Direct cost per jar', 'Labor per jar', 'Equipment per jar', 'ALL-IN COST PER JAR'])
for i in range(4):
    r = 6 + i; ir = 18 + i
    bk.calc(jc, r, 2, '=Inputs!B%d' % ir); bk.calc(jc, r, 3, '=Inputs!C%d' % ir, '0')
    bk.calc(jc, r, 4, '=IF(C%d>0,ROUNDDOWN(%s*16*Inputs!G%d/C%d,0),0)' % (r, I['harv'], ir, r), INT)
    bk.calc(jc, r, 5, '=Inputs!D%d+Inputs!E%d+Inputs!F%d' % (ir, ir, ir), MONEY)
    bk.calc(jc, r, 6, '=C%d/16*%s' % (r, I['upk']), MONEY)
    bk.calc(jc, r, 7, '=E%d+F%d' % (r, r), MONEY)
    bk.calc(jc, r, 8, '=IF($C$12>0,C%d*$C$13/$C$12,0)' % r, MONEY)
    bk.calc(jc, r, 9, '=IF($C$12>0,C%d*$C$14/$C$12,0)' % r, MONEY)
    bk.calc(jc, r, 10, '=G%d+H%d+I%d' % (r, r, r), MONEY, bold=True)
bk.label(jc, 12, 2, 'Oz bottled'); bk.calc(jc, 12, 3, '=SUMPRODUCT(C6:C9,D6:D9)', INT)
bk.label(jc, 13, 2, 'Labor total'); bk.calc(jc, 13, 3, '=(%s+%s)*%s' % (I['exh'], I['bth'], I['rate']), MONEY)
bk.label(jc, 14, 2, 'Equipment share'); bk.calc(jc, 14, 3, '=IF(AND(%s>0,%s>0),%s/%s/%s,0)' % (I['yrs'], I['bpy'], I['eq'], I['yrs'], I['bpy']), MONEY)
bk.label(jc, 15, 2, 'Total jars'); bk.calc(jc, 15, 3, '=SUM(D6:D9)', INT)
bk.label(jc, 16, 2, 'Total all-in cost'); bk.calc(jc, 16, 3, '=SUMPRODUCT(D6:D9,J6:J9)', MONEY)
pr = bk.sheet('Prices'); widths(pr, {'A': 3, 'B': 18, 'C': 15, 'D': 15, 'E': 15, 'F': 15, 'G': 15, 'H': 15, 'I': 15}); bk.banner(pr, 'Prices', 'Price that reaches your target margin, rounded up to your rounding step.', 2)
bk.head(pr, 5, 2, ['Channel', 'Target margin %', 'Fee % of sale', 'Discount note'])
CHN = [('Market', .50, 0.0, 'Booth fee on Market Day sheet'), ('Retail / online', .50, .03, 'Card or platform fee'), ('Wholesale', .35, 0.0, 'Shops buy at a lower price')]
for i, c in enumerate(CHN):
    r = 6 + i; bk.inp(pr, r, 2, c[0]); bk.inp(pr, r, 3, c[1], '0%'); bk.inp(pr, r, 4, c[2], '0%'); bk.inp(pr, r, 5, c[3])
dv_num(pr, 'C6:D8', 0, 0.9)
bk.head(pr, 10, 2, ['Size', 'All-in cost per jar', 'Market price', 'Retail price', 'Wholesale price', 'Wholesale as % of market', 'Price you charge now', 'Margin at current price (market)'])
CUR = [5.0, 9.0, 11.0, 19.0]
for i in range(4):
    r = 11 + i; jr = 6 + i
    bk.calc(pr, r, 2, "='Jar Cost'!B%d" % jr); bk.calc(pr, r, 3, "='Jar Cost'!J%d" % jr, MONEY)
    for j, cr in enumerate([6, 7, 8]):
        bk.calc(pr, r, 4 + j, '=IF(1-$C$%d-$D$%d>0,CEILING(C%d/(1-$C$%d-$D$%d),%s),"n/a")' % (cr, cr, r, cr, cr, I['rnd']), MONEY)
    bk.calc(pr, r, 7, '=IF(AND(ISNUMBER(F%d),ISNUMBER(D%d)),F%d/D%d,"n/a")' % (r, r, r, r), '0%')
    bk.inp(pr, r, 8, CUR[i], MONEY)
    bk.calc(pr, r, 9, '=IF(H%d>0,(H%d*(1-$D$6)-C%d)/H%d,"n/a")' % (r, r, r, r), PCT)
bk.cf_formula(pr, 'I11:I14', 'AND(ISNUMBER(I11),I11<0.4)', 'FEE2E2', 'B91C1C'); bk.cf_formula(pr, 'I11:I14', 'AND(ISNUMBER(I11),I11>0.6)', 'DCFCE7', '166534')
bk.label(pr, 16, 2, 'Red = margin under 40%, green = over 60%. These are reference flags from a blog-level rule of thumb, not advice.', bold=False, size=9)
dv_num(pr, 'H11:H14', 0)
md = bk.sheet('Market Day'); widths(md, {'A': 3, 'B': 46, 'C': 18, 'D': 50}); bk.banner(md, 'Market Day', 'How many jars do you need to sell to cover one market day?', 2)
MI = [('Booth fee for the day ($)', 35, MONEY), ('Travel: miles round trip', 20, '0'), ('Cost per mile ($)', 0.60, MONEY), ('Hours away (set-up, selling, tear-down)', 6, '0.0'), ('Your labor rate ($ per hour)', 12, MONEY), ('Which jar size is sold? (row 1-4 on Jar Cost)', 2, '0'), ('Jars you expect to sell', 24, INT)]
M = {}
for i, (lab, v, f) in enumerate(MI): r = 6 + i; bk.label(md, r, 2, lab, bold=False); bk.inp(md, r, 3, v, f); M[i] = 'C%d' % r
dv_num(md, 'C6:C12', 0); dv_num(md, 'C11', 1, 4)
MC = [('Fixed cost of the day', '=C6+C7*C8+C9*C10', MONEY, 'booth + travel + time'), ('Size used', "=INDEX('Jar Cost'!B6:B9,C11)", None, ''), ('Market price of that size', '=INDEX(Prices!D11:D14,C11)', MONEY, 'from Prices'),
      ('Direct cost per jar (supplies + hive upkeep)', "=INDEX('Jar Cost'!G6:G9,C11)", MONEY, 'extra cost of each jar sold'), ('Profit per jar before fixed costs', '=C20-C21', MONEY, ''), ('BREAK-EVEN JARS', '=IF(C22>0,ROUNDUP(C18/C22,0),"Price too low")', INT, ''),
      ('Expected profit for the day', '=IF(C22>0,C22*C12-C18,"n/a")', MONEY, 'uses jars you expect to sell'), ('Expected sales for the day', '=C20*C12', MONEY, '')]
for i, (lab, fx, f, note) in enumerate(MC):
    r = 18 + i; bold = lab.isupper(); bk.label(md, r, 2, lab, bold=bold); bk.calc(md, r, 3, fx, f, bold=bold); md.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
bk.cf_neg(md, 'C24')
# expected
harv, upk, exh, bth, rt, eq, yrs, bpy, rnd = 100, 1.5, 4, 5, 12, 1500, 10, 2, .25
jars = [int(harv * 16 * s[5] / s[1] + 1e-9) for s in SZ]; ozb = sum(j * s[1] for j, s in zip(jars, SZ)); lab_t = (exh + bth) * rt; eqs = eq / yrs / bpy
def allin(i): s = SZ[i]; return s[2] + s[3] + s[4] + s[1] / 16 * upk + s[1] * lab_t / ozb + s[1] * eqs / ozb
def direct(i): s = SZ[i]; return s[2] + s[3] + s[4] + s[1] / 16 * upk
def ceil_to(x, st): return math.ceil(round(x / st, 9)) * st
mp = ceil_to(allin(1) / (1 - .5), rnd); rp = ceil_to(allin(1) / (1 - .5 - .03), rnd); wp = ceil_to(allin(1) / (1 - .35), rnd)
fixed = 35 + 20 * .6 + 6 * 12
EX = {('Jar Cost', 'D7'): jars[1], ('Jar Cost', 'C12'): ozb, ('Jar Cost', 'J7'): allin(1), ('Jar Cost', 'J9'): allin(3), ('Jar Cost', 'C16'): sum(j * allin(i) for i, j in enumerate(jars)),
  ('Prices', 'D12'): mp, ('Prices', 'E12'): rp, ('Prices', 'F12'): wp, ('Prices', 'I12'): (9.0 - allin(1)) / 9.0, ('Market Day', 'C18'): fixed, ('Market Day', 'C23'): math.ceil(fixed / (mp - direct(1))), ('Market Day', 'C24'): (mp - direct(1)) * 24 - fixed}
for (s, c), v in EX.items(): bk.check(s, c, round(v, 6), 0.001, 'hand-computed in Python from the sample harvest')
lock(bk); p = bk.save(OUT)
meta.append({'id': bk.id, 'file': p, 'checks': bk.checks, 'na_ok': []})
json.dump(meta, open('meta.json', 'w'), indent=1, default=str)
print('built', [m['id'] for m in meta])
