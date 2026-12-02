# Lane D 2026-12-03 build3 spreadsheets: D05 Broiler Batch Profit Planner, D09 Trade Availability List and Order Sheet.
# usage: python3 laneD_b3.py <absolute outdir>   (writes the xlsx files and meta.json into the current directory)
import sys, os, json, math, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from xl import *
from openpyxl.styles import Protection
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
meta = []
def dv_num(ws, rng, lo=0, hi=None):
    d_ = DataValidation(type='decimal', operator='between' if hi is not None else 'greaterThanOrEqual', formula1=str(lo), formula2=str(hi) if hi is not None else None, allow_blank=True)
    d_.error = 'Enter a number' + (' between %s and %s' % (lo, hi) if hi is not None else ' of %s or more' % lo); d_.showErrorMessage = True; ws.add_data_validation(d_); d_.add(rng)
def dv_list(ws, rng, src):
    d_ = DataValidation(type='list', formula1=src, allow_blank=True); d_.error = 'Pick a value from the list'; d_.showErrorMessage = True; ws.add_data_validation(d_); d_.add(rng)
def lock(bk):
    for ws in bk.wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if c.fill and c.fill.fgColor and c.fill.fgColor.rgb in ('00FFF4C2', 'FFFFF4C2'): c.protection = Protection(locked=False)
        ws.protection.sheet = True; ws.protection.formatColumns = False; ws.protection.formatRows = False
def widths(ws, w):
    for k, v in w.items(): ws.column_dimensions[k].width = v
def note(ws, r, c, t): ws.cell(r, c, t).font = Font(name=FONT, size=9, italic=True, color='6B7280')

# ====================== D05 BROILER BATCH PROFIT PLANNER ======================
bk = Book('d20261203-D05', 'Broiler Batch Profit Planner', '#B45309', '$15', 'Cost per pound, profit per batch and the price that hits your margin, before you order chicks.')
bk.start('Enter one batch of meat birds (25 to 200 birds): chick price, feed conversion, feed price, processing fee and your sale price per pound. See cost per bird, cost per pound dressed, profit for the batch, the price that reaches your target margin, what feed price swings do, and which of three processor quotes costs least.',
  ['Open Batch. Yellow cells are yours: replace the sample 100-bird batch with your own numbers. Feed conversion starts at 3.0 (3 lb of feed per 1 lb of live weight) and you can change it.',
   'Read the outputs on Batch: cost per bird, cost per pound dressed, profit per batch and the price per pound that reaches your target margin.',
   'Open the Feed Sensitivity block on Batch to see how a rise or fall in feed price per ton changes cost per pound and profit.',
   'Open Compare and type up to three processor quotes (fee per bird, extra fees, trip cost) to see which one gives the lowest cost per pound and best profit.',
   'Open Season to list up to six batches and see the season totals. Check the Checks cell on Batch (it should say OK).'],
  ['Reference only: some extension budgets use about 3:1 feed conversion for pastured broilers, processing fees of roughly $2 to $5 per bird, and a rule of thumb that each $100 per ton change in feed moves cost by about $0.20 per finished pound. These come from search summaries of extension pages and were not re-verified; type your own figures. The reference line on Batch is editable.',
   'Dressed weight is a share of live weight (70 percent is an assumption you can change). Weigh a few of your own birds to set it.',
   'Prices and costs in the sample are examples only. No health, processing-license or selling rules are included: check the rules where you farm.'])
ws = bk.sheet('Batch'); widths(ws, {'A': 3, 'B': 50, 'C': 16, 'D': 60}); bk.banner(ws, 'Batch', 'Yellow = you type. Sample 100-bird batch shown. All grey cells are formulas.', 2)
IN = [
 ('Chicks ordered', 100, INT, 'Number of chicks placed (25 to 200 typical)', 'ch'),
 ('Price per chick ($)', 3.00, MONEY, 'Including shipping share if you wish', 'chp'),
 ('Mortality (% of chicks that die)', 0.05, '0%', 'Use your own average', 'mort'),
 ('Live weight at processing (lb per bird)', 6.0, '0.0', 'Average of your birds on the day', 'lw'),
 ('Feed conversion (lb feed per lb live weight)', 3.0, '0.00', 'Default 3.0 is a rule of thumb; use your own', 'fcr'),
 ('Feed price per ton ($)', 500, MONEY0, '2,000 lb per ton', 'fp'),
 ('Bedding per batch ($)', 60, MONEY, 'Shavings, straw', 'bed'),
 ('Other costs per batch ($)', 40, MONEY, 'Brooder heat, water, supplements, ear tags etc.', 'oth'),
 ('Processing fee per bird ($)', 4.00, MONEY, 'Your processor or your own cost per bird', 'proc'),
 ('Labor hours for the batch', 25, '0.0', 'Brooder, daily chores, moving pens, loading', 'hrs'),
 ('Your labor rate ($ per hour)', 12, MONEY, 'What your time is worth to you', 'rate'),
 ('Dressed weight as % of live weight', 0.70, '0%', 'Assumption: weigh your own dressed birds', 'dr'),
 ('Sale price per lb dressed ($)', 5.00, MONEY, 'What you charge today', 'sp'),
 ('Target margin on price (%)', 0.30, '0%', 'Profit as % of selling price', 'tm'),
 ('Reference: cost change per lb for each $100/ton of feed ($)', 0.20, MONEY, 'REFERENCE ONLY (extension rule of thumb). Editable; compared with your own number below.', 'refs'),
]
I = {}
for i, (lab, v, f, nt, key) in enumerate(IN):
    r = 6 + i; bk.label(ws, r, 2, lab, bold=False); bk.inp(ws, r, 3, v, f); I[key] = 'Batch!$C$%d' % r; note(ws, r, 4, nt)
dv_num(ws, 'C6:C7', 0); dv_num(ws, 'C8', 0, 0.95); dv_num(ws, 'C9:C16', 0); dv_num(ws, 'C17', 0.3, 0.95); dv_num(ws, 'C18', 0); dv_num(ws, 'C19', 0, 0.9); dv_num(ws, 'C20', 0)
bk.label(ws, 23, 2, 'RESULTS', color=bk.accent, size=12)
RS = [  # row 24..
 ('Birds processed', '=C6*(1-C8)', NUM, 'chicks x (1 - mortality)'),                                  # 24
 ('Total live weight (lb)', '=C24*C9', NUM, ''),                                                          # 25
 ('Total dressed weight (lb)', '=C25*C17', NUM, ''),                                                      # 26
 ('Feed eaten (lb)', '=C25*C10', NUM, 'live weight x feed conversion'),                                 # 27
 ('Chick cost', '=C6*C7', MONEY, ''),                                                                     # 28
 ('Feed cost', '=C27/2000*C11', MONEY, 'feed lb / 2,000 x price per ton'),                              # 29
 ('Bedding and other', '=C12+C13', MONEY, ''),                                                            # 30
 ('Processing', '=C24*C14', MONEY, 'birds processed x fee'),                                             # 31
 ('Labor', '=C15*C16', MONEY, 'hours x rate'),                                                            # 32
 ('TOTAL COST OF BATCH', '=SUM(C28:C32)', MONEY, ''),                                                     # 33
 ('COST PER BIRD', '=IF(C24>0,C33/C24,"n/a")', MONEY, 'total cost / birds processed'),                  # 34
 ('COST PER LB DRESSED', '=IF(C26>0,C33/C26,"n/a")', MONEY, 'total cost / dressed pounds'),             # 35
 ('Cost per lb dressed, without labor', '=IF(C26>0,(C33-C32)/C26,"n/a")', MONEY, ''),                    # 36
 ('Revenue at your price', '=C26*C18', MONEY, 'dressed lb x sale price'),                                # 37
 ('PROFIT PER BATCH', '=C37-C33', MONEY, 'revenue - total cost'),                                         # 38
 ('Profit per bird', '=IF(C24>0,C38/C24,"n/a")', MONEY, ''),                                              # 39
 ('Margin at your price', '=IF(C37>0,C38/C37,"n/a")', PCT, 'profit / revenue'),                          # 40
 ('PRICE PER LB FOR YOUR TARGET MARGIN', '=IF(AND(C19<1,ISNUMBER(C35)),C35/(1-C19),"n/a")', MONEY, 'cost per lb / (1 - target margin)'),  # 41
 ('Break-even price per lb', '=C35', MONEY, 'price at which profit is zero'),                            # 42
 ('Checks', '=IF(AND(C6>0,C9>0,C17>0),IF(C8<0.95,"OK","Mortality too high"),"Enter chicks, weight and dressed %")', None, ''),  # 43
]
for i, (lab, fx, f, nt) in enumerate(RS):
    r = 24 + i; bold = lab.isupper() or lab.startswith('TOTAL') or lab.startswith('PRICE') or lab.startswith('PROFIT') or lab.startswith('COST')
    bk.label(ws, r, 2, lab, bold=bold); bk.calc(ws, r, 3, fx, f, bold=bold); note(ws, r, 4, nt)
bk.cf_neg(ws, 'C38:C40'); bk.cf_formula(ws, 'C43', 'C43<>"OK"', 'FEE2E2', 'B91C1C')
bk.label(ws, 45, 2, 'FEED SENSITIVITY (change the yellow price per ton)', color=bk.accent, size=12)
bk.head(ws, 46, 2, ['Scenario', 'Feed price per ton ($)', 'Feed cost', 'Cost per lb dressed', 'Profit per batch', 'Margin'])
widths(ws, {'E': 18, 'F': 16, 'G': 12})
SENS = [-100, 0, 100, 200, 300]
for i, dlt in enumerate(SENS):
    r = 47 + i
    bk.inp(ws, r, 2, dlt, '+$#,##0;-$#,##0;"base"'); bk.calc(ws, r, 3, '=$C$11+B%d' % r, MONEY0)
    bk.calc(ws, r, 4, '=$C$27/2000*C%d' % r, MONEY)
    bk.calc(ws, r, 5, '=IF($C$26>0,($C$33-$C$29+D%d)/$C$26,"n/a")' % r, MONEY)
    bk.calc(ws, r, 6, '=$C$37-($C$33-$C$29+D%d)' % r, MONEY)
    bk.calc(ws, r, 7, '=IF($C$37>0,F%d/$C$37,"n/a")' % r, PCT)
dv_num(ws, 'B47:B51', -400, 1000); bk.cf_neg(ws, 'F47:G51')
bk.label(ws, 53, 2, 'Your cost change per lb for each +$100/ton', bold=False); bk.calc(ws, 53, 3, '=IF($C$26>0,$C$27/2000*100/$C$26,"n/a")', MONEY)
bk.label(ws, 54, 2, 'Reference rule of thumb (editable above)', bold=False); bk.calc(ws, 54, 3, '=C20', MONEY)
bk.label(ws, 55, 2, 'Your number vs the reference', bold=False); bk.calc(ws, 55, 3, '=IF(ISNUMBER(C53),IF(C53>C54*1.25,"Your feed use is heavier than the reference",IF(C53<C54*0.75,"Lighter than the reference","Close to the reference")),"n/a")')
note(ws, 55, 4, 'A gap can come from feed conversion, mortality or dressing %: check those inputs first')
# ---- Compare
cp = bk.sheet('Compare'); widths(cp, {'A': 3, 'B': 44, 'C': 20, 'D': 20, 'E': 20, 'F': 40}); bk.banner(cp, 'Compare', 'Type up to three processor quotes. Everything else comes from the Batch sheet.', 2)
bk.head(cp, 5, 2, ['', 'Quote 1', 'Quote 2', 'Quote 3'])
CPI = [('Processor name', ['Processor A', 'Processor B', 'On-farm (own set-up)'], None), ('Fee per bird ($)', [4.00, 3.50, 2.00], MONEY), ('Extra fee per bird: bagging, giblets, parts ($)', [0.50, 0.00, 0.25], MONEY), ('Trip or drop-off cost per batch ($)', [25, 60, 0], MONEY)]
for i, (lab, vals, f) in enumerate(CPI):
    r = 6 + i; bk.label(cp, r, 2, lab, bold=False)
    for j, v in enumerate(vals): bk.inp(cp, r, 3 + j, v, f)
dv_num(cp, 'C7:E9', 0)
CPC = [('Processing cost for the batch', '=Batch!$C$24*(%s7+%s8)+%s9', MONEY), ('Total cost of batch with this quote', '=Batch!$C$33-Batch!$C$31+%s10', MONEY),
       ('Cost per lb dressed', '=IF(Batch!$C$26>0,%s11/Batch!$C$26,"n/a")', MONEY), ('Profit per batch at your sale price', '=Batch!$C$37-%s11', MONEY), ('Margin', '=IF(Batch!$C$37>0,%s13/Batch!$C$37,"n/a")', PCT)]
for i, (lab, fx, f) in enumerate(CPC):
    r = 10 + i; bk.label(cp, r, 2, lab, bold=(i in (2, 3)))
    for j in range(3):
        c = CL(3 + j); bk.calc(cp, r, 3 + j, fx.replace('%s', c), f, bold=(i in (2, 3)))
bk.label(cp, 16, 2, 'Lowest cost per lb', bold=True); bk.calc(cp, 16, 3, '=MIN(C12:E12)', MONEY, bold=True)
bk.label(cp, 17, 2, 'Best option', bold=True); bk.calc(cp, 17, 3, '=INDEX(C6:E6,MATCH(C16,C12:E12,0))', None, bold=True)
bk.label(cp, 18, 2, 'Saves vs the highest-cost quote (per batch)', bold=False); bk.calc(cp, 18, 3, '=MAX(C11:E11)-MIN(C11:E11)', MONEY)
note(cp, 17, 4, 'Remember: an on-farm option needs your own license, equipment and time. Check your local rules.')
bk.cf_neg(cp, 'C13:E14')
# ---- Season
se = bk.sheet('Season'); widths(se, {'A': 3, 'B': 16, 'C': 10, 'D': 11, 'E': 11, 'F': 11, 'G': 11, 'H': 12, 'I': 13, 'J': 11, 'K': 11, 'L': 13, 'M': 13, 'N': 13, 'O': 13}); bk.banner(se, 'Season', 'List up to six batches. Dressed % and labor rate come from Batch.', 2, 14)
bk.head(se, 5, 2, ['Batch', 'Chicks', 'Chick price', 'Mortality', 'Live wt (lb)', 'Feed conv.', 'Feed $/ton', 'Bedding + other + fixed', 'Processing $/bird', 'Labor hours', 'Sale price per lb', 'Total cost', 'Revenue', 'Profit'])
SEAS = [('Spring batch', 100, 3.00, .05, 6.0, 3.0, 500, 100, 4.00, 25, 5.00), ('Early summer', 75, 3.00, .04, 5.8, 3.0, 510, 90, 4.00, 20, 5.00), ('Late summer', 100, 3.10, .06, 6.2, 3.1, 520, 100, 4.00, 25, 5.25), ('Fall batch', 50, 3.20, .05, 5.5, 3.2, 530, 70, 4.00, 14, 5.25)]
for k in range(6):
    r = 6 + k
    vals = SEAS[k] if k < len(SEAS) else ('',) * 11
    fm = [None, INT, MONEY, '0%', '0.0', '0.00', MONEY0, MONEY, MONEY, '0.0', MONEY]
    for j, v in enumerate(vals): bk.inp(se, r, 2 + j, v if v != '' else None, fm[j])
    bk.calc(se, r, 13, '=IF(C%d="","",C%d*D%d+C%d*(1-E%d)*F%d*G%d*H%d/2000+I%d+C%d*(1-E%d)*J%d+K%d*Batch!$C$16)' % ((r,) * 13), MONEY)
    bk.calc(se, r, 14, '=IF(C%d="","",C%d*(1-E%d)*F%d*Batch!$C$17*L%d)' % (r, r, r, r, r), MONEY)
    bk.calc(se, r, 15, '=IF(C%d="","",N%d-M%d)' % (r, r, r), MONEY, bold=True)
dv_num(se, 'C6:C11', 0); dv_num(se, 'E6:E11', 0, 0.95); dv_num(se, 'D6:D11', 0); dv_num(se, 'F6:L11', 0)
bk.label(se, 13, 2, 'SEASON TOTALS', color=bk.accent, size=12)
bk.label(se, 14, 2, 'Batches', bold=False); bk.calc(se, 14, 3, '=COUNT(C6:C11)', INT)
bk.label(se, 15, 2, 'Birds processed', bold=False); bk.calc(se, 15, 3, '=SUMPRODUCT(C6:C11,1-E6:E11)', NUM)
bk.label(se, 16, 2, 'Total cost', bold=False); bk.calc(se, 16, 3, '=SUM(M6:M11)', MONEY)
bk.label(se, 17, 2, 'Revenue', bold=False); bk.calc(se, 17, 3, '=SUM(N6:N11)', MONEY)
bk.label(se, 18, 2, 'Season profit', bold=True); bk.calc(se, 18, 3, '=SUM(O6:O11)', MONEY, bold=True)
bk.label(se, 19, 2, 'Season margin', bold=False); bk.calc(se, 19, 3, '=IF(C17>0,C18/C17,"n/a")', PCT)
note(se, 20, 2, 'Season uses the dressed % and labor rate on Batch. Bedding + other + fixed means all costs per batch except chicks, feed, processing and labor.')
bk.cf_neg(se, 'O6:O11'); bk.cf_neg(se, 'C18:C19')
# ---- expected values (python, hand computed)
ch, chp, mort, lw, fcr, fp, bed, oth, proc, hrs, rate, dr, sp, tm = 100, 3.0, .05, 6.0, 3.0, 500, 60, 40, 4.0, 25, 12, .70, 5.0, .30
bp = ch * (1 - mort); live = bp * lw; dress = live * dr; feed = live * fcr; fcost = feed / 2000 * fp
tot = ch * chp + fcost + bed + oth + bp * proc + hrs * rate; cpl = tot / dress; rev = dress * sp
EXP = {('Batch', 'C24'): bp, ('Batch', 'C26'): dress, ('Batch', 'C27'): feed, ('Batch', 'C29'): fcost, ('Batch', 'C33'): tot, ('Batch', 'C34'): tot / bp, ('Batch', 'C35'): cpl, ('Batch', 'C37'): rev, ('Batch', 'C38'): rev - tot,
       ('Batch', 'C40'): (rev - tot) / rev, ('Batch', 'C41'): cpl / (1 - tm), ('Batch', 'C43'): 'OK',
       ('Batch', 'E49'): (tot - fcost + feed / 2000 * (fp + 100)) / dress, ('Batch', 'F51'): rev - (tot - fcost + feed / 2000 * (fp + 300)), ('Batch', 'C53'): feed / 2000 * 100 / dress}
def q(fee, ext, trip): return bp * (fee + ext) + trip
qs = [q(4.0, .5, 25), q(3.5, 0, 60), q(2.0, .25, 0)]; totq = [tot - bp * proc + x for x in qs]
EXP.update({('Compare', 'C10'): qs[0], ('Compare', 'D11'): totq[1], ('Compare', 'E12'): totq[2] / dress, ('Compare', 'C13'): rev - totq[0], ('Compare', 'C17'): 'On-farm (own set-up)', ('Compare', 'C18'): max(totq) - min(totq)})
tc = tr = 0.0; sbp = 0.0
for (nm, c_, cp_, m_, lw_, f_, fp_, bo_, pr_, h_, sp_) in SEAS:
    b_ = c_ * (1 - m_); cost = c_ * cp_ + b_ * lw_ * f_ * fp_ / 2000 + bo_ + b_ * pr_ + h_ * rate; r_ = b_ * lw_ * dr * sp_; tc += cost; tr += r_; sbp += b_
EXP.update({('Season', 'M6'): 100 * 3 + 95 * 6 * 3 * 500 / 2000 + 100 + 95 * 4 + 25 * 12, ('Season', 'C15'): sbp, ('Season', 'C16'): tc, ('Season', 'C17'): tr, ('Season', 'C18'): tr - tc})
for (s, c), v in EXP.items(): bk.check(s, c, v if isinstance(v, str) else round(v, 6), 0.001, 'hand-computed in Python from the sample 100-bird batch')
lock(bk); p = bk.save(OUT)
meta.append({'id': bk.id, 'file': p, 'checks': bk.checks, 'na_ok': []})

# ====================== D09 TRADE AVAILABILITY LIST AND ORDER SHEET ======================
Book.REG.clear()
bk = Book('d20261203-D09', 'Trade Availability List and Order Sheet', '#15803D', '$19', 'Weekly availability, trade orders, delivery note, invoice and who still owes you, in one file.')
bk.start('Keep your weekly stock list, take trade orders with an automatic price tier and a warning when you would oversell, print a delivery note and an invoice for any order, and see which accounts are overdue with ageing buckets.',
  ['Stock: type your plants (one per row): item ID, plant, size, standard price, volume price and the quantity from which it applies, quantity available and minimum order.',
   'Customers: add your trade accounts with payment terms in days and an optional account discount.',
   'Orders: one row per line. Type order number, date, customer, item ID and quantity. Price tier, line total and a check (below minimum, oversold) fill in by themselves.',
   'Accounts: register each order you invoice (order number and invoice date). The invoice number counts up by itself. Record payments on the Payments sheet. Set the As-of date to today (or type =TODAY()).',
   'Invoice and Delivery Note: pick a registered order number and print. Availability: print or share this weekly list for customers.'],
  ['The sample data (plants, prices, customers) is fictional. Replace it with your own; delete sample rows by clearing the yellow cells.',
   'Stock is reduced by every order line on the Orders sheet: remove cancelled lines, and update Qty available after each new count or delivery.',
   'Invoice layout is generic. Add your company details, tax number, bank details and any tax lines your country requires: this workbook does not calculate or advise on taxes.',
   'The As-of date is typed so results do not change by themselves: type =TODAY() in that cell if you want it live.'])
STK, CUS, ORD, ACC, PAY = 40, 15, 60, 30, 40  # capacities
sk = bk.sheet('Stock'); widths(sk, {'A': 3, 'B': 9, 'C': 30, 'D': 10, 'E': 12, 'F': 12, 'G': 12, 'H': 12, 'I': 12, 'J': 12, 'K': 12, 'L': 16}); bk.banner(sk, 'Stock', 'Your weekly list. Yellow = you type. Ordered, Remaining and Status are formulas.', 2, 11)
bk.head(sk, 5, 2, ['Item ID', 'Plant', 'Size', 'Standard price', 'Volume price', 'Volume from qty', 'Qty available', 'Minimum order', 'Ordered', 'Remaining', 'Status'])
STOCK = [('S01', "Lavandula 'Hidcote'", '1 L', 3.20, 2.90, 50, 400, 10), ('S02', "Hebe 'Autumn Glory'", '2 L', 4.50, 4.10, 40, 250, 10), ('S03', "Escallonia 'Apple Blossom'", '3 L', 6.80, 6.20, 30, 180, 5),
         ('S04', 'Hydrangea paniculata', '5 L', 11.50, 10.50, 20, 90, 5), ('S05', "Rosa 'Flower Carpet'", '3 L', 7.20, 6.60, 30, 120, 5), ('S06', 'Sarcococca confusa', '2 L', 6.00, 5.50, 25, 150, 5),
         ('S07', 'Fargesia murielae', '5 L', 15.00, 14.00, 10, 40, 2), ('S08', "Pittosporum 'Silver Queen'", '7.5 L', 24.00, 22.00, 10, 60, 2), ('S09', "Geranium 'Rozanne'", '1 L', 2.80, 2.50, 60, 500, 12),
         ('S10', 'Carex oshimensis', '2 L', 4.20, 3.80, 40, 200, 10)]
fm = [None, None, None, MONEY, MONEY, '0', '0', '0']
for k in range(STK):
    r = 6 + k; v = STOCK[k] if k < len(STOCK) else (None,) * 8
    for j in range(8): bk.inp(sk, r, 2 + j, v[j], fm[j])
    bk.calc(sk, r, 10, '=IF(B%d="","",SUMIF(Orders!$E$6:$E$%d,B%d,Orders!$F$6:$F$%d))' % (r, 5 + ORD, r, 5 + ORD), INT)
    bk.calc(sk, r, 11, '=IF(B%d="","",H%d-J%d)' % (r, r, r), INT)
    bk.calc(sk, r, 12, '=IF(B%d="","",IF(K%d<0,"OVERSOLD",IF(K%d=0,"Sold out",IF(K%d<=I%d*3,"Low","Available"))))' % (r, r, r, r, r))
dv_num(sk, 'E6:G%d' % (5 + STK), 0); dv_num(sk, 'H6:I%d' % (5 + STK), 0)
bk.cf_formula(sk, 'L6:L%d' % (5 + STK), 'OR(L6="OVERSOLD",L6="Sold out")'); bk.cf_formula(sk, 'L6:L%d' % (5 + STK), 'L6="Low"', 'FEF3C7', '92400E')
sk.freeze_panes = 'D6'
cu = bk.sheet('Customers'); widths(cu, {'A': 3, 'B': 30, 'C': 16, 'D': 18, 'E': 34, 'F': 14, 'G': 16}); bk.banner(cu, 'Customers', 'Trade accounts. Terms = days to pay. Discount applies to every line of their orders.', 2, 6)
bk.head(cu, 5, 2, ['Customer', 'Terms (days)', 'Account discount (%)', 'Contact / address', 'Open balance', 'Orders'])
CUST = [('Hillside Garden Centre', 14, 0.0, '14 Hill Road'), ('Oakley Grounds Ltd', 30, 0.05, 'Unit 3, Oakley Yard'), ('Green Edge Landscapes', 30, 0.0, '7 Mill Lane')]
for k in range(CUS):
    r = 6 + k; v = CUST[k] if k < len(CUST) else (None,) * 4
    bk.inp(cu, r, 2, v[0]); bk.inp(cu, r, 3, v[1], '0'); bk.inp(cu, r, 4, v[2], '0%'); bk.inp(cu, r, 5, v[3])
    bk.calc(cu, r, 6, '=IF(B%d="","",SUMIF(Accounts!$F$6:$F$%d,B%d,Accounts!$K$6:$K$%d))' % (r, 5 + ACC, r, 5 + ACC), MONEY)
    bk.calc(cu, r, 7, '=IF(B%d="","",COUNTIF(Orders!$D$6:$D$%d,B%d))' % (r, 5 + ORD, r), INT)
dv_num(cu, 'C6:C%d' % (5 + CUS), 0, 365); dv_num(cu, 'D6:D%d' % (5 + CUS), 0, 0.9)
od = bk.sheet('Orders'); widths(od, {'A': 3, 'B': 11, 'C': 13, 'D': 26, 'E': 9, 'F': 9, 'G': 28, 'H': 9, 'I': 12, 'J': 13, 'K': 26, 'L': 7, 'M': 12}); bk.banner(od, 'Orders', 'One row per order line. Grey columns are formulas. Check column warns on problems.', 2, 12)
bk.head(od, 5, 2, ['Order no.', 'Date', 'Customer', 'Item ID', 'Qty', 'Plant', 'Size', 'Unit price', 'Line total', 'Check', 'Line #', 'Key'])
ORDERS = [('O-1001', d(2026, 8, 20), 'Hillside Garden Centre', 'S04', 20), ('O-1001', d(2026, 8, 20), 'Hillside Garden Centre', 'S05', 12), ('O-1002', d(2026, 9, 25), 'Oakley Grounds Ltd', 'S03', 40), ('O-1002', d(2026, 9, 25), 'Oakley Grounds Ltd', 'S09', 60),
          ('O-1003', d(2026, 10, 1), 'Green Edge Landscapes', 'S01', 100), ('O-1003', d(2026, 10, 1), 'Green Edge Landscapes', 'S02', 30), ('O-1004', d(2026, 11, 2), 'Green Edge Landscapes', 'S07', 6), ('O-1004', d(2026, 11, 2), 'Green Edge Landscapes', 'S08', 10),
          ('O-1005', d(2026, 11, 10), 'Hillside Garden Centre', 'S06', 30), ('O-1005', d(2026, 11, 10), 'Hillside Garden Centre', 'S10', 20), ('O-1006', d(2026, 11, 20), 'Oakley Grounds Ltd', 'S02', 50), ('O-1006', d(2026, 11, 20), 'Oakley Grounds Ltd', 'S01', 80)]
SR = '$B$6:$B$%d' % (5 + STK)
for k in range(ORD):
    r = 6 + k; v = ORDERS[k] if k < len(ORDERS) else (None,) * 5
    bk.inp(od, r, 2, v[0]); bk.inp(od, r, 3, v[1], DATE); bk.inp(od, r, 4, v[2]); bk.inp(od, r, 5, v[3]); bk.inp(od, r, 6, v[4], '0')
    m = 'MATCH($E%d,Stock!%s,0)' % (r, SR)
    bk.calc(od, r, 7, '=IF($E%d="","",IFERROR(INDEX(Stock!$C$6:$C$%d,%s),"Unknown item"))' % (r, 5 + STK, m))
    bk.calc(od, r, 8, '=IF($E%d="","",IFERROR(INDEX(Stock!$D$6:$D$%d,%s),""))' % (r, 5 + STK, m))
    bk.calc(od, r, 9, '=IF(OR($E%d="",$F%d=""),"",IFERROR(IF($F%d>=INDEX(Stock!$G$6:$G$%d,%s),INDEX(Stock!$F$6:$F$%d,%s),INDEX(Stock!$E$6:$E$%d,%s)),0))' % (r, r, r, 5 + STK, m, 5 + STK, m, 5 + STK, m), MONEY)
    bk.calc(od, r, 10, '=IF(OR($E%d="",$F%d=""),"",ROUND($F%d*$I%d*(1-IFERROR(INDEX(Customers!$D$6:$D$%d,MATCH($D%d,Customers!$B$6:$B$%d,0)),0)),2))' % (r, r, r, r, 5 + CUS, r, 5 + CUS), MONEY)
    bk.calc(od, r, 11, '=IF($E%d="","",IF(ISNA(%s),"Unknown item ID",IF(ISNA(MATCH($D%d,Customers!$B$6:$B$%d,0)),"Unknown customer",IF($F%d<INDEX(Stock!$I$6:$I$%d,%s),"Below minimum "&INDEX(Stock!$I$6:$I$%d,%s),IF(SUMIF($E$6:$E$%d,$E%d,$F$6:$F$%d)>INDEX(Stock!$H$6:$H$%d,%s),"OVERSOLD: only "&INDEX(Stock!$H$6:$H$%d,%s)&" in stock","OK")))))' % (r, m, r, 5 + CUS, r, 5 + STK, m, 5 + STK, m, 5 + ORD, r, 5 + ORD, 5 + STK, m, 5 + STK, m))
    bk.calc(od, r, 12, '=IF($B%d="","",COUNTIF($B$6:$B%d,$B%d))' % (r, r, r), INT)
    bk.calc(od, r, 13, '=IF($B%d="","",$B%d&"-"&$L%d)' % (r, r, r))
dv_num(od, 'F6:F%d' % (5 + ORD), 0); dv_list(od, 'D6:D%d' % (5 + ORD), '=Customers!$B$6:$B$%d' % (5 + CUS)); dv_list(od, 'E6:E%d' % (5 + ORD), '=Stock!$B$6:$B$%d' % (5 + STK))
bk.cf_formula(od, 'K6:K%d' % (5 + ORD), 'AND(K6<>"",K6<>"OK")'); od.freeze_panes = 'C6'
ac = bk.sheet('Accounts'); widths(ac, {'A': 3, 'B': 13, 'C': 11, 'D': 13, 'E': 3, 'F': 26, 'G': 9, 'H': 13, 'I': 13, 'J': 13, 'K': 13, 'L': 11, 'M': 14}); bk.banner(ac, 'Accounts', 'Register each invoiced order. Invoice numbers count up by themselves. Ageing as of the date below.', 2, 12)
bk.label(ac, 3, 6, 'As-of date', bold=True); bk.inp(ac, 3, 7, d(2026, 12, 1), DATE); bk.label(ac, 3, 9, 'Invoice prefix', bold=True); bk.inp(ac, 3, 10, 'INV-'); bk.label(ac, 3, 11, 'First number', bold=True); bk.inp(ac, 3, 12, 1, '0')
bk.head(ac, 5, 2, ['Invoice no.', 'Order no.', 'Invoice date', '', 'Customer', 'Terms (days)', 'Due date', 'Amount', 'Paid', 'Balance', 'Days overdue', 'Bucket'])
ACCS = [('O-1001', d(2026, 8, 21)), ('O-1002', d(2026, 9, 26)), ('O-1003', d(2026, 10, 2)), ('O-1004', d(2026, 11, 3)), ('O-1005', d(2026, 11, 11))]
for k in range(ACC):
    r = 6 + k; v = ACCS[k] if k < len(ACCS) else (None, None)
    bk.calc(ac, r, 2, '=IF(C%d="","",$J$3&TEXT($L$3+ROW()-6,"0000"))' % r); bk.inp(ac, r, 3, v[0]); bk.inp(ac, r, 4, v[1], DATE)
    bk.calc(ac, r, 6, '=IF(C%d="","",IFERROR(INDEX(Orders!$D$6:$D$%d,MATCH(C%d,Orders!$B$6:$B$%d,0)),"Order not found"))' % (r, 5 + ORD, r, 5 + ORD))
    bk.calc(ac, r, 7, '=IF(C%d="","",IFERROR(INDEX(Customers!$C$6:$C$%d,MATCH(F%d,Customers!$B$6:$B$%d,0)),0))' % (r, 5 + CUS, r, 5 + CUS), '0')
    bk.calc(ac, r, 8, '=IF(OR(C%d="",D%d=""),"",D%d+G%d)' % (r, r, r, r), DATE)
    bk.calc(ac, r, 9, '=IF(C%d="","",SUMIF(Orders!$B$6:$B$%d,C%d,Orders!$J$6:$J$%d))' % (r, 5 + ORD, r, 5 + ORD), MONEY)
    bk.calc(ac, r, 10, '=IF(C%d="","",SUMIF(Payments!$B$6:$B$%d,B%d,Payments!$D$6:$D$%d))' % (r, 5 + PAY, r, 5 + PAY), MONEY)
    bk.calc(ac, r, 11, '=IF(C%d="","",ROUND(I%d-J%d,2))' % (r, r, r), MONEY, bold=True)
    bk.calc(ac, r, 12, '=IF(C%d="","",IF(K%d<=0,0,MAX(0,$G$3-H%d)))' % (r, r, r), '0')
    bk.calc(ac, r, 13, '=IF(C%d="","",IF(K%d<=0,"Paid",IF(L%d=0,"Current",IF(L%d<=30,"1-30",IF(L%d<=60,"31-60","61+")))))' % (r, r, r, r, r))
dv_list(ac, 'C6:C%d' % (5 + ACC), '=Orders!$B$6:$B$%d' % (5 + ORD))
AR = 6 + ACC + 1
bk.label(ac, AR, 6, 'AGEING SUMMARY', color=bk.accent, size=12)
for i, bkt in enumerate(['Current', '1-30', '31-60', '61+']):
    bk.label(ac, AR + 1 + i, 6, bkt, bold=False); bk.calc(ac, AR + 1 + i, 9, '=SUMIF($M$6:$M$%d,F%d,$K$6:$K$%d)' % (5 + ACC, AR + 1 + i, 5 + ACC), MONEY)
bk.label(ac, AR + 5, 6, 'Total owed', bold=True); bk.calc(ac, AR + 5, 9, '=SUM(I%d:I%d)' % (AR + 1, AR + 4), MONEY, bold=True)
bk.label(ac, AR + 6, 6, 'Check against balance column', bold=False); bk.calc(ac, AR + 6, 9, '=IF(ROUND(I%d-SUM(K6:K%d),2)=0,"OK","Mismatch")' % (AR + 5, 5 + ACC))
bk.cf_formula(ac, 'M6:M%d' % (5 + ACC), 'OR(M6="61+",M6="31-60")')
py = bk.sheet('Payments'); widths(py, {'A': 3, 'B': 13, 'C': 14, 'D': 14, 'E': 34}); bk.banner(py, 'Payments', 'One row per payment received. Use the invoice number from Accounts.', 2, 4)
bk.head(py, 5, 2, ['Invoice no.', 'Date', 'Amount', 'Note'])
PAYS = [('INV-0001', d(2026, 9, 20), 100.0, 'Bank transfer'), ('INV-0003', d(2026, 10, 30), 425.0, 'Paid in full')]
for k in range(PAY):
    r = 6 + k; v = PAYS[k] if k < len(PAYS) else (None,) * 4
    bk.inp(py, r, 2, v[0]); bk.inp(py, r, 3, v[1], DATE); bk.inp(py, r, 4, v[2], MONEY); bk.inp(py, r, 5, v[3])
dv_num(py, 'D6:D%d' % (5 + PAY), 0); dv_list(py, 'B6:B%d' % (5 + PAY), '=Accounts!$B$6:$B$%d' % (5 + ACC))
# Invoice and Delivery note
def doc(name, title, prices):
    ws = bk.sheet(name, grid=False); widths(ws, {'A': 3, 'B': 6, 'C': 40, 'D': 12, 'E': 12, 'F': 14, 'G': 3, 'H': 6})
    ws['B2'] = title; ws['B2'].font = Font(name=FONT, bold=True, size=20, color=bk.accent)
    ws['B3'] = 'Your Nursery Name  |  Address  |  Phone  |  Email  |  Tax / company no.'; ws['B3'].font = Font(name=FONT, size=9, color='6B7280')
    sel = "Invoice!$D$5" if name != 'Invoice' else '$D$5'
    if name == 'Invoice': bk.label(ws, 5, 2, 'Order no.:', bold=True); bk.inp(ws, 5, 4, 'O-1003'); dv_list(ws, 'D5', '=Accounts!$C$6:$C$%d' % (5 + ACC))
    else: bk.label(ws, 5, 2, 'Order no.:', bold=True); bk.calc(ws, 5, 4, '=Invoice!$D$5')
    am = 'MATCH($D$5,Accounts!$C$6:$C$%d,0)' % (5 + ACC)
    bk.label(ws, 6, 2, 'Customer:', bold=True); bk.calc(ws, 6, 4, '=IFERROR(INDEX(Accounts!$F$6:$F$%d,%s),"")' % (5 + ACC, am))
    bk.label(ws, 7, 2, ('Invoice no.:' if prices else 'Reference:'), bold=True); bk.calc(ws, 7, 4, '=IFERROR(INDEX(Accounts!$B$6:$B$%d,%s),"Register this order on Accounts")' % (5 + ACC, am))
    bk.label(ws, 8, 2, 'Date:', bold=True); bk.calc(ws, 8, 4, '=IFERROR(INDEX(Accounts!$D$6:$D$%d,%s),"")' % (5 + ACC, am), DATE)
    if prices: bk.label(ws, 9, 2, 'Due date:', bold=True); bk.calc(ws, 9, 4, '=IFERROR(INDEX(Accounts!$H$6:$H$%d,%s),"")' % (5 + ACC, am), DATE) if prices else None
    bk.head(ws, 11, 2, ['#', 'Plant (size)', 'Qty', 'Unit price' if prices else '', 'Line total' if prices else 'Packed'])
    for n in range(1, 16):
        r = 11 + n
        ws.cell(r, 2, n).font = Font(name=FONT, size=10, color='6B7280')
        ws.cell(r, 8, '=IFERROR(MATCH($D$5&"-"&B%d,Orders!$M$6:$M$%d,0),"")' % (r, 5 + ORD)).font = Font(name=FONT, size=8, color='9CA3AF')
        bk.calc(ws, r, 3, '=IF(H%d="","",INDEX(Orders!$G$6:$G$%d,H%d)&" ("&INDEX(Orders!$H$6:$H$%d,H%d)&")")' % (r, 5 + ORD, r, 5 + ORD, r), shade=False)
        bk.calc(ws, r, 4, '=IF(H%d="","",INDEX(Orders!$F$6:$F$%d,H%d))' % (r, 5 + ORD, r), '0', shade=False)
        if prices:
            bk.calc(ws, r, 5, '=IF(H%d="","",INDEX(Orders!$I$6:$I$%d,H%d))' % (r, 5 + ORD, r), MONEY, shade=False); bk.calc(ws, r, 6, '=IF(H%d="","",INDEX(Orders!$J$6:$J$%d,H%d))' % (r, 5 + ORD, r), MONEY, shade=False)
        else:
            ws.cell(r, 6).border = BOX
    if prices:
        bk.label(ws, 28, 4, 'Total', bold=True); bk.calc(ws, 28, 6, '=SUM(F12:F26)', MONEY, bold=True)
        bk.label(ws, 29, 4, 'Paid', bold=False); bk.calc(ws, 29, 6, '=IFERROR(INDEX(Accounts!$J$6:$J$%d,%s),0)' % (5 + ACC, am), MONEY)
        bk.label(ws, 30, 4, 'BALANCE DUE', bold=True); bk.calc(ws, 30, 6, '=F28-F29', MONEY, bold=True)
        ws.cell(33, 2, 'This sheet does not calculate taxes: add any tax lines your country requires.').font = Font(name=FONT, size=9, italic=True, color='6B7280')
        ws.cell(32, 2, 'Payment terms: see due date above. Add your bank details here.').font = Font(name=FONT, size=9, italic=True, color='6B7280')
    else:
        ws.cell(28, 2, 'Received by: ______________________     Date: ______________').font = Font(name=FONT, size=11)
        ws.cell(30, 2, 'Please check plants on delivery and report any damage or shortage within 24 hours.').font = Font(name=FONT, size=9, italic=True, color='6B7280')
    ws.column_dimensions['H'].hidden = True
    ws.print_area = 'B2:F33'; ws.fit_one = True
    return ws
doc('Invoice', 'INVOICE', True); doc('Delivery Note', 'DELIVERY NOTE', False)
av = bk.sheet('Availability'); widths(av, {'A': 3, 'B': 9, 'C': 34, 'D': 10, 'E': 14, 'F': 14, 'G': 14, 'H': 16}); bk.banner(av, 'Availability list', 'Print or export to PDF and send to customers. Remaining stock is live.', 2, 7)
av['B3'] = 'Week of:'; av['B3'].font = Font(name=FONT, bold=True, size=11); bk.inp(av, 3, 3, d(2026, 12, 1), DATE)
bk.head(av, 5, 2, ['Item', 'Plant', 'Size', 'Price', 'Volume price', 'Volume from', 'Available'])
for k in range(STK):
    r = 6 + k; s = 6 + k
    for j, (col, f) in enumerate([('B', None), ('C', None), ('D', None), ('E', MONEY), ('F', MONEY), ('G', '0')]):
        bk.calc(av, r, 2 + j, '=IF(OR(Stock!$B%d="",Stock!$K%d<=0),"",Stock!%s%d)' % (s, s, col, s), f, shade=False)
    bk.calc(av, r, 8, '=IF(Stock!$B%d="","",IF(Stock!$K%d<=0,"",IF(Stock!$K%d<=Stock!$I%d*3,"Low: "&Stock!$K%d,Stock!$K%d)))' % (s, s, s, s, s, s), '0', shade=False)
av.freeze_panes = 'B6'
# ---- expected values for D09 (python, hand computed)
Sd = {s[0]: s for s in STOCK}; disc = {c[0]: c[2] for c in CUST}; terms = {c[0]: c[1] for c in CUST}
def line(o): _, _, cu_, it, qn = o; s = Sd[it]; pr = s[4] if qn >= s[5] else s[3]; return pr, round(qn * pr * (1 - disc[cu_]), 2)
tot = {}
for o in ORDERS: tot[o[0]] = tot.get(o[0], 0) + line(o)[1]
asof = d(2026, 12, 1); inv = []; paid = {'INV-0001': 100.0, 'INV-0003': 425.0}
for k, (on, idate) in enumerate(ACCS):
    cu_ = [o[2] for o in ORDERS if o[0] == on][0]; due = idate + dt.timedelta(days=terms[cu_]); no = 'INV-%04d' % (k + 1); bal = round(tot[on] - paid.get(no, 0), 2)
    od_ = max(0, (asof - due).days) if bal > 0 else 0; b = 'Paid' if bal <= 0 else 'Current' if od_ == 0 else '1-30' if od_ <= 30 else '31-60' if od_ <= 60 else '61+'; inv.append((no, on, cu_, tot[on], bal, od_, b))
bsum = {b: round(sum(i[4] for i in inv if i[6] == b), 2) for b in ('Current', '1-30', '31-60', '61+')}
EX = {('Orders', 'I6'): 10.5, ('Orders', 'J6'): 210.0, ('Orders', 'J7'): 86.40, ('Orders', 'J8'): 235.60, ('Orders', 'J9'): 142.50, ('Orders', 'J16'): 194.75, ('Orders', 'J17'): 220.40, ('Orders', 'K6'): 'OK', ('Orders', 'M7'): 'O-1001-2', ('Stock', 'J6'): 180, ('Stock', 'K6'): 220, ('Stock', 'L6'): 'Available',
      ('Accounts', 'B6'): 'INV-0001', ('Accounts', 'B10'): 'INV-0005', ('Accounts', 'H6'): (d(2026, 9, 4) - d(1899, 12, 30)).days, ('Accounts', 'I6'): inv[0][3], ('Accounts', 'K6'): inv[0][4], ('Accounts', 'L6'): inv[0][5], ('Accounts', 'M6'): '61+',
      ('Accounts', 'M7'): '31-60', ('Accounts', 'L7'): inv[1][5], ('Accounts', 'M8'): 'Paid', ('Accounts', 'M9'): 'Current', ('Accounts', 'M10'): '1-30', ('Accounts', 'K9'): 310.0,
      ('Accounts', 'I%d' % (AR + 1)): bsum['Current'], ('Accounts', 'I%d' % (AR + 2)): bsum['1-30'], ('Accounts', 'I%d' % (AR + 3)): bsum['31-60'], ('Accounts', 'I%d' % (AR + 4)): bsum['61+'], ('Accounts', 'I%d' % (AR + 5)): round(sum(bsum.values()), 2), ('Accounts', 'I%d' % (AR + 6)): 'OK',
      ('Customers', 'F6'): round(inv[0][4] + inv[4][4], 2), ('Customers', 'G7'): 4, ('Invoice', 'D7'): 'INV-0003', ('Invoice', 'F28'): 425.0, ('Invoice', 'F30'): 0.0, ('Delivery Note', 'C12'): "Lavandula 'Hidcote' (1 L)", ('Delivery Note', 'D12'): 100, ('Availability', 'C6'): "Lavandula 'Hidcote'", ('Availability', 'H6'): 220}
for (s, c), v in EX.items(): bk.check(s, c, v if isinstance(v, str) else round(v, 6), 0.001, 'hand-computed in Python from the sample orders')
lock(bk); p = bk.save(OUT)
meta.append({'id': bk.id, 'file': p, 'checks': bk.checks, 'na_ok': []})
json.dump(meta, open('meta.json', 'w'), indent=1, default=str)
print('built', [m['id'] for m in meta], 'ageing', bsum, 'inv', inv)
