"""Builds Channel-Margin-Compare-Sheet.xlsx with the shared sheets framework (tools/sheets/xl.py).  Run: python3 build_xlsx.py"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '../../../../../../tools/sheets')))
from xl import *

OUT = os.path.abspath(os.path.join(HERE, '..'))
FILE = os.path.join(OUT, 'Channel-Margin-Compare-Sheet.xlsx')
b = Book('channel-margin-compare', 'Channel Margin Compare', '#6d28d9', 24,
         'Net profit per unit for the same product on a marketplace, your own shop, a craft fair and wholesale')
b.start('A workbook for makers who sell the same products through several channels. Enter each product\'s cost and retail price once, then the fees and costs of each channel: a marketplace, your own web shop, a craft fair (booth fee, travel, card fees and how many units you expect to sell) and wholesale. For every product it shows the net profit per unit and the margin in each channel, which channel earns the most, how the channels rank, and how many units of a product you need to sell at one craft fair to cover the event costs.',
        ['On the Products sheet list each product with your cost per unit (COGS), retail price and, if you have one, a wholesale price.',
         'On the Channels sheet enter the fees and costs of each channel in the yellow cells. The starting numbers are EXAMPLES ONLY: marketplace and card fees change, so verify the current fees yourself and replace every number.',
         'Read the Compare sheet: net per unit and margin for each channel, the best channel, the ranking and the craft-fair break-even units.',
         'Read the Summary sheet for how many products each channel wins and the average net per unit by channel.'],
        ['Sample products and all fee numbers are fictional examples (marked SAMPLE or "example"). No benchmark or typical-margin claims are made.',
         'Marketplace net = price - COGS - (listing fee + (transaction % + processing % + ads %) x price + processing fixed fee + shipping subsidy). Own shop net = price - COGS - (processing % x price + fixed fee + ad cost per order + shipping subsidy).',
         'Craft fair net = price - COGS - (booth fee + travel and other costs) / units sold per event - share of sales paid by card x (card % x price + card fixed fee). Fair break-even units = event costs / (price - COGS - card fees per unit).',
         'Wholesale net = wholesale price - COGS - shipping per unit, where wholesale price is your override or the share of retail you set on Channels (50% = the "keystone" convention, editable). Margin = net / the price in that channel.',
         'Not modelled: sales tax, shipping charged to buyers, returns, your time, and how many units each channel would really sell.'])

NP = 40
P0, P1 = 6, 6 + NP - 1
# ---------------- sample data
PRODS = [['Soy candle 8oz (SAMPLE)', 8, 30, None], ['Silver stud earrings (SAMPLE)', 4.3, 22, None], ['Soap bar (SAMPLE)', 3, 8, None], ['Beaded bracelet (SAMPLE)', 5.2, 20, None], ['Ceramic mug (SAMPLE)', 11, 36, None], ['Art print (SAMPLE)', 2.5, 15, None]]
PR = b.sheet('Products'); b.banner(PR, 'Products', 'Your cost and prices per unit', 1)
p0, p1 = b.table(PR, 5, 1, ['Product', 'Cost per unit (COGS)', 'Retail price', 'Wholesale price (optional)'], PRODS, [34, 14, 13, 16], {1: MONEY, 2: MONEY, 3: MONEY}, None, extra=NP - len(PRODS))
assert (p0, p1) == (P0, P1)
PR.row_dimensions[5].height = 40; PR.freeze_panes = 'B6'

# ---------------- Channels
CH = b.sheet('Channels', '6B7280'); b.banner(CH, 'Channels', 'Yellow cells are yours. ALL NUMBERS ARE EXAMPLES: verify current fees and replace them', 2)
CH.column_dimensions['A'].width = 3; CH.column_dimensions['B'].width = 56; CH.column_dimensions['C'].width = 14; CH.column_dimensions['D'].width = 66
def sec(r, text): b.label(CH, r, 2, text, size=12, color=b.accent)
def row(r, lab, v, fmt, note=''):
    b.label(CH, r, 2, lab, bold=False); b.inp(CH, r, 3, v, fmt); CH.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
sec(5, 'Marketplace (example values, verify current fees)')
row(6, 'Listing fee per sale', 0.2, MONEY, 'If you pay per listing, divide by the sales you expect per listing period'); row(7, 'Transaction fee %', 0.065, PCT, 'Example'); row(8, 'Payment processing %', 0.03, PCT, 'Example')
row(9, 'Payment processing fixed fee per order', 0.25, MONEY, 'Example'); row(10, 'Advertising and ad fees, % of price (expected)', 0, PCT, 'Leave 0 if none'); row(11, 'Shipping you subsidise per order', 0, MONEY, 'Shipping cost you pay beyond what the buyer pays')
sec(13, 'Own web shop (example values)')
row(14, 'Payment processing %', 0.029, PCT, 'Example card rate'); row(15, 'Payment processing fixed fee per order', 0.3, MONEY, 'Example'); row(16, 'Advertising cost per order (CPA)', 3, MONEY, 'Example: your real cost to win an order'); row(17, 'Shipping you subsidise per order', 0, MONEY, '')
sec(19, 'Craft fair (example values)')
row(20, 'Booth fee per event', 120, MONEY, ''); row(21, 'Travel, stand and other costs per event', 40, MONEY, ''); row(22, 'Units you expect to sell per event (all products)', 60, '0', 'Used to spread the event costs over each unit')
row(23, 'Card fee %', 0.026, PCT, 'Example'); row(24, 'Card fixed fee per sale', 0.1, MONEY, 'Example'); row(25, 'Share of sales paid by card', 1, '0%', '100% = every sale by card')
sec(27, 'Wholesale (example values)')
row(28, 'Wholesale price as a share of retail', 0.5, '0%', '50% is the "keystone" convention: change it'); row(29, 'Shipping or other cost per unit', 0, MONEY, '')

# ---------------- Compare
CM = b.sheet('Compare'); b.banner(CM, 'Compare channels', 'Net profit per unit and margin, product by product', 1)
rows = {}
cf = {0: '=IF(Products!A{r}="","",Products!A{r})', 1: '=IF(A{r}="","",N(Products!B{r}))', 2: '=IF(A{r}="","",N(Products!C{r}))',
      3: '=IF(OR(A{r}="",N(C{r})<=0),"",C{r}-B{r}-(Channels!$C$6+(Channels!$C$7+Channels!$C$8+Channels!$C$10)*C{r}+Channels!$C$9+Channels!$C$11))',
      4: '=IF(OR(A{r}="",N(C{r})<=0),"",C{r}-B{r}-(Channels!$C$14*C{r}+Channels!$C$15+Channels!$C$16+Channels!$C$17))',
      5: '=IF(OR(A{r}="",N(C{r})<=0),"",C{r}-B{r}-IF(N(Channels!$C$22)>0,(Channels!$C$20+Channels!$C$21)/Channels!$C$22,0)-Channels!$C$25*(Channels!$C$23*C{r}+Channels!$C$24))',
      6: '=IF(OR(A{r}="",N(O{r})<=0),"",O{r}-B{r}-Channels!$C$29)',
      7: '=IF(ISNUMBER(D{r}),D{r}/C{r},"")', 8: '=IF(ISNUMBER(E{r}),E{r}/C{r},"")', 9: '=IF(ISNUMBER(F{r}),F{r}/C{r},"")', 10: '=IF(ISNUMBER(G{r}),G{r}/O{r},"")',
      11: '=IF(COUNT(D{r}:G{r})=0,"",CHOOSE(MATCH(MAX(D{r}:G{r}),D{r}:G{r},0),"Marketplace","Own shop","Craft fair","Wholesale"))', 12: '=IF(COUNT(D{r}:G{r})=0,"",MAX(D{r}:G{r}))',
      13: '=IF(OR(A{r}="",N(C{r})<=0),"",IF(C{r}-B{r}-Channels!$C$25*(Channels!$C$23*C{r}+Channels!$C$24)>0,(Channels!$C$20+Channels!$C$21)/(C{r}-B{r}-Channels!$C$25*(Channels!$C$23*C{r}+Channels!$C$24)),"No profit per unit at this price"))',
      14: '=IF(A{r}="","",IF(N(Products!D{r})>0,Products!D{r},Channels!$C$28*C{r}))',
      15: '=IF(ISNUMBER(D{r}),RANK(D{r},$D{r}:$G{r},0),"")', 16: '=IF(ISNUMBER(E{r}),RANK(E{r},$D{r}:$G{r},0),"")', 17: '=IF(ISNUMBER(F{r}),RANK(F{r},$D{r}:$G{r},0),"")', 18: '=IF(ISNUMBER(G{r}),RANK(G{r},$D{r}:$G{r},0),"")'}
hd = ['Product', 'Cost per unit', 'Retail price', 'Marketplace net per unit', 'Own shop net per unit', 'Craft fair net per unit', 'Wholesale net per unit', 'Marketplace margin', 'Own shop margin', 'Craft fair margin', 'Wholesale margin',
      'Best channel', 'Best net per unit', 'Craft fair break-even units of this product', 'Wholesale price used', 'Rank: marketplace', 'Rank: own shop', 'Rank: craft fair', 'Rank: wholesale']
c0, c1 = b.table(CM, 5, 1, hd, [], [34, 10, 10, 13, 12, 12, 12, 11, 10, 10, 11, 14, 12, 16, 12, 10, 9, 9, 10], {1: MONEY, 2: MONEY, 3: MONEY, 4: MONEY, 5: MONEY, 6: MONEY, 7: PCT, 8: PCT, 9: PCT, 10: PCT, 12: MONEY, 13: '0.0', 14: MONEY, 15: '0', 16: '0', 17: '0', 18: '0'}, cf, extra=NP)
assert (c0, c1) == (P0, P1)
CM.row_dimensions[5].height = 62; CM.freeze_panes = 'B6'
b.cf_neg(CM, 'D6:G45')
for txt, col, font in (('Marketplace', 'EDE9FE', '5B21B6'), ('Own shop', 'DBEAFE', '1D4ED8'), ('Craft fair', 'FEF3C7', 'B45309'), ('Wholesale', 'DCFCE7', '15803D')):
    CM.conditional_formatting.add('L6:L45', FormulaRule(formula=['$L6="%s"' % txt], fill=fill(col), font=Font(color=font, bold=True)))

# ---------------- Summary
SM = b.sheet('Summary'); b.banner(SM, 'Summary', 'Where each channel wins', 1)
SM.column_dimensions['A'].width = 52
b.head(SM, 5, 1, ['', 'Marketplace', 'Own shop', 'Craft fair', 'Wholesale'], [52, 14, 14, 14, 14])
b.label(SM, 4, 1, 'Products listed', bold=False); b.calc(SM, 4, 2, '=COUNTIF(Compare!A6:A45,"?*")', '0', bold=True)
names = ['Marketplace', 'Own shop', 'Craft fair', 'Wholesale']; ncol = ['D', 'E', 'F', 'G']; mcol = ['H', 'I', 'J', 'K']
b.label(SM, 6, 1, 'Products where this channel earns the most per unit', bold=False)
b.label(SM, 7, 1, 'Average net profit per unit', bold=False); b.label(SM, 8, 1, 'Average margin', bold=False); b.label(SM, 9, 1, 'Products that lose money in this channel', bold=False)
for j in range(4):
    c = 2 + j
    b.calc(SM, 6, c, '=COUNTIF(Compare!$L$6:$L$45,"%s")' % names[j], '0', bold=True); b.calc(SM, 7, c, '=IFERROR(AVERAGE(Compare!%s6:%s45),"")' % (ncol[j], ncol[j]), MONEY); b.calc(SM, 8, c, '=IFERROR(AVERAGE(Compare!%s6:%s45),"")' % (mcol[j], mcol[j]), PCT)
    b.calc(SM, 9, c, '=COUNTIF(Compare!%s6:%s45,"<0")' % (ncol[j], ncol[j]), '0')
b.label(SM, 11, 1, 'Craft fair event costs (booth + travel and other)', bold=False); b.calc(SM, 11, 2, '=Channels!C20+Channels!C21', MONEY)
b.label(SM, 12, 1, 'Event cost per unit at the expected units sold', bold=False); b.calc(SM, 12, 2, '=IF(N(Channels!C22)>0,B11/Channels!C22,"")', MONEY)
b.label(SM, 14, 1, 'Sample products and example fees only: replace them with your own numbers.', bold=False)

# ---------------- independent expected values (plain Python)
C = dict(mp_list=0.2, mp_tr=0.065, mp_pr=0.03, mp_fx=0.25, mp_ads=0, mp_sub=0, os_pr=0.029, os_fx=0.3, os_cpa=3, os_sub=0, fair_booth=120, fair_travel=40, fair_units=60, card=0.026, card_fx=0.1, card_share=1, ws_share=0.5, ws_ship=0)
def nets(cogs, price, wsover=None):
    mp = price - cogs - (C['mp_list'] + (C['mp_tr'] + C['mp_pr'] + C['mp_ads']) * price + C['mp_fx'] + C['mp_sub'])
    os_ = price - cogs - (C['os_pr'] * price + C['os_fx'] + C['os_cpa'] + C['os_sub'])
    fixed = (C['fair_booth'] + C['fair_travel']) / C['fair_units']; cardfee = C['card_share'] * (C['card'] * price + C['card_fx'])
    fair = price - cogs - fixed - cardfee
    wsp = wsover if wsover else C['ws_share'] * price; ws = wsp - cogs - C['ws_ship']
    be = (C['fair_booth'] + C['fair_travel']) / (price - cogs - cardfee) if price - cogs - cardfee > 0 else 'No profit per unit at this price'
    return mp, os_, fair, ws, wsp, be
checks = []; wins = {n: 0 for n in names}; tot = [0, 0, 0, 0]; mar = [0, 0, 0, 0]; loses = [0, 0, 0, 0]
for i, (nm, cogs, price, wso) in enumerate(PRODS):
    r = 6 + i; mp, os_, fair, ws, wsp, be = nets(cogs, price, wso); vals = [mp, os_, fair, ws]; best = names[vals.index(max(vals))]; wins[best] += 1
    for j in range(4): tot[j] += vals[j]; loses[j] += vals[j] < 0
    mg = [mp / price, os_ / price, fair / price, ws / wsp]
    for j in range(4): mar[j] += mg[j]
    checks += [('Compare', 'D%d' % r, mp, 1e-12, 'mp'), ('Compare', 'E%d' % r, os_, 1e-12, 'os'), ('Compare', 'F%d' % r, fair, 1e-12, 'fair'), ('Compare', 'G%d' % r, ws, 1e-12, 'ws'), ('Compare', 'H%d' % r, mg[0], 1e-12, 'mpm'),
               ('Compare', 'I%d' % r, mg[1], 1e-12, 'osm'), ('Compare', 'J%d' % r, mg[2], 1e-12, 'fm'), ('Compare', 'K%d' % r, mg[3], 1e-12, 'wsm'), ('Compare', 'L%d' % r, best, 0, 'best'), ('Compare', 'M%d' % r, max(vals), 1e-12, 'best net'),
               ('Compare', 'N%d' % r, be, 1e-12, 'be units'), ('Compare', 'O%d' % r, wsp, 1e-12, 'ws price')]
    ranks = [1 + sum(1 for v in vals if v > x) for x in vals]
    checks += [('Compare', '%s%d' % (c, r), ranks[j], 0, 'rank') for j, c in enumerate('PQRS')]
n = len(PRODS)
checks += [('Summary', 'B4', n, 0, 'products')] + [('Summary', '%s6' % c, wins[names[j]], 0, 'wins') for j, c in enumerate('BCDE')] + [('Summary', '%s7' % c, tot[j] / n, 1e-12, 'avg net') for j, c in enumerate('BCDE')] \
    + [('Summary', '%s8' % c, mar[j] / n, 1e-12, 'avg margin') for j, c in enumerate('BCDE')] + [('Summary', '%s9' % c, loses[j], 0, 'loses') for j, c in enumerate('BCDE')] + [('Summary', 'B11', 160, 0, 'event cost'), ('Summary', 'B12', 160 / 60, 1e-12, 'event per unit')]
for ws in b.wb.worksheets:
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
b.wb.active = 3
b.wb.save(FILE)
json.dump({'file': FILE, 'checks': checks, 'wins': wins}, open(os.path.join(HERE, 'checks.json'), 'w'), indent=1)
mp, os_, fair, ws, wsp, be = nets(8, 30)
print('built', FILE, len(checks), 'checks; candle nets mp %.2f os %.2f fair %.4f ws %.2f; wins %s' % (mp, os_, fair, ws, wins))
