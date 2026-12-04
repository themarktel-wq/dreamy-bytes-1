# Lane D 2026-12-05 build1 spreadsheets: D02 Missed Visit Cost and Policy Sheet, D13 Front-End Margin and Reorder Sheet. usage: python3 laneD_b1.py <outdir>
import sys, os, json, math, random, datetime
sys.path.insert(0, '..')
from xl import *
from openpyxl.styles import Protection
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date
def dv_num(ws, rng, lo=0, hi=None):
    d = DataValidation(type='decimal', operator='between' if hi is not None else 'greaterThanOrEqual', formula1=str(lo), formula2=str(hi) if hi is not None else None, allow_blank=True)
    d.error = 'Enter a number' + (' between %s and %s' % (lo, hi) if hi is not None else ' of %s or more' % lo); d.showErrorMessage = True; ws.add_data_validation(d); d.add(rng)
def lock(bk, open_filter=()):
    for ws in bk.wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if c.fill and c.fill.fgColor and c.fill.fgColor.rgb in ('00FFF4C2', 'FFFFF4C2'): c.protection = Protection(locked=False)
        ws.protection.sheet = True; ws.protection.formatColumns = False; ws.protection.formatRows = False
        if ws.title in open_filter: ws.protection.autoFilter = False; ws.protection.sort = False
meta = []
# ================= D02 MISSED VISIT COST AND POLICY =================
bk = Book('d20261205-D02', 'Missed Visit Cost and Policy Sheet', '#0E7490', '$15', 'Turn late cancels and no-shows into lost revenue, then test a notice window and fee policy.')
bk.start('Enter your weekly counts of booked, attended, late-cancelled, no-show and rebooked appointments plus your average collected per visit. The sheet shows revenue lost per week, month and year, then lets you test a notice window and fee policy and see what reminders would have to recover to pay for themselves. It stores counts only: no patient names or clinical details.',
  ['Open Settings and type your average collected per visit, your fee idea, notice window and the cost of reminder software. Percentages marked "your guess" are guesses, not facts.', 'On Weekly Log, replace the sample weeks with your own counts (yellow cells). Keep patient names and clinical notes out of the workbook.', 'Read the Cost sheet for lost revenue per week, month and year.', 'Open Policy to test a late-cancel and no-show fee, a waiver rate and an expected reduction in missed visits, and to see the break-even fee and reminder break-even.', 'Use the Policy Wording sheet as a starting draft: fill the blanks and check the wording against your local rules.'],
  ['Empty slots = late cancels + no-shows - slots that were rebooked (never below zero). Lost revenue = empty slots x average collected per visit.', 'Months are 52/12 = 4.33 weeks. Example: 4 empty slots a week x $100 x 4.33 = about $1,733 a month.', 'All reduction percentages are your own assumptions. Vendor claims about reminders are not included as facts. Check payer, state and professional-board rules before charging fees.', 'This is an admin and planning tool. It is not a compliance, legal or HIPAA/GDPR tool.'])
st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 56; st.column_dimensions['C'].width = 16; st.column_dimensions['D'].width = 60
bk.banner(st, 'Settings', 'Yellow = yours. Examples shown.', 2)
SET = [('Average collected per visit ($)', 100, MONEY, 'What you actually collect, after write-offs'), ('Weeks per month', '=52/12', '0.00', '52 / 12'), ('Late-cancel notice window (hours)', 24, '0', 'Used in the policy wording'), ('Fee per late cancel or no-show ($)', 40, MONEY, 'Your own idea'), ('Share of fees you waive (%)', 0.20, '0%', 'Your guess: goodwill, emergencies'),
       ('Expected drop in missed visits from the policy (%)', 0.20, '0%', 'YOUR GUESS, not a fact'), ('Expected drop in missed visits from reminders (%)', 0.10, '0%', 'YOUR GUESS, not a fact'), ('Reminder software cost per month ($)', 60, MONEY, 'Your own quote'), ('Clinic name (for the wording page)', 'Your Clinic', None, '')]
for i, (lab, v, f, note) in enumerate(SET):
    r = 6 + i; bk.label(st, r, 2, lab, bold=False); bk.inp(st, r, 3, v, f); st.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
dv_num(st, 'C6:C7', 0); dv_num(st, 'C8', 0); dv_num(st, 'C9', 0); dv_num(st, 'C10:C12', 0, 1); dv_num(st, 'C13', 0)
rows = []
L = [4, 4, 4, 4, 3, 5, 4, 4, 3, 4, 4, 4]; N = [2, 3, 2, 2, 2, 3, 2, 2, 2, 3, 2, 2]; R = [3, 2, 2, 2, 3, 2, 2, 2, 2, 2, 2, 2]
for i in range(12):
    rows.append([D(2026, 9, 7) + datetime.timedelta(days=7 * i), 40, 40 - L[i] - N[i], L[i], N[i], R[i]])
lg = bk.sheet('Weekly Log'); bk.banner(lg, 'Weekly Log', 'Counts only. No names or clinical details.', 2)
FM = {6: '=IF(B{r}="","",MAX(0,E{r}+F{r}-G{r}))', 7: '=IF(B{r}="","",H{r}*Settings!$C$6)', 8: '=IF(B{r}="","",IF(D{r}+E{r}+F{r}>C{r},"Counts exceed booked","OK"))'}
bk.table(lg, 5, 2, ['Week starting', 'Booked', 'Attended', 'Late cancels', 'No-shows', 'Rebooked into slot', 'Empty slots', 'Lost revenue', 'Check'], rows, [15, 11, 11, 12, 12, 14, 12, 14, 20], {0: DATE, 6: '0', 7: MONEY}, FM, extra=52 - 12)
lg.row_dimensions[5].height = 36; bk.cf_formula(lg, 'J6:J57', 'AND(J6<>"",J6<>"OK")', 'FEF3C7', '92400E'); dv_num(lg, 'C6:G57', 0)
cs = bk.sheet('Cost'); cs.column_dimensions['A'].width = 3; cs.column_dimensions['B'].width = 50; cs.column_dimensions['C'].width = 18; cs.column_dimensions['D'].width = 50
bk.banner(cs, 'Cost of missed visits', 'Averages over the weeks you entered.', 2)
CR = [('Weeks with data', "=COUNT('Weekly Log'!C6:C57)", '0', ''), ('Average booked per week', "=IF(C6>0,SUM('Weekly Log'!C6:C57)/C6,0)", NUM, ''), ('Average late cancels + no-shows per week', "=IF(C6>0,(SUM('Weekly Log'!E6:E57)+SUM('Weekly Log'!F6:F57))/C6,0)", NUM, ''), ('Average empty slots per week', "=IF(C6>0,SUM('Weekly Log'!H6:H57)/C6,0)", NUM, 'after rebooking'),
      ('Missed-visit rate (late cancel + no-show / booked)', '=IF(C7>0,C8/C7,0)', PCT, ''), ('LOST REVENUE per week', '=C9*Settings!C6', MONEY, ''), ('LOST REVENUE per month', '=C11*Settings!C7', MONEY, ''), ('LOST REVENUE per year', '=C11*52', MONEY, ''), ('Total lost in the weeks entered', "=SUM('Weekly Log'!I6:I57)", MONEY, '')]
for i, (lab, fx, f, note) in enumerate(CR):
    r = 6 + i; bold = lab.startswith('LOST'); bk.label(cs, r, 2, lab, bold=bold); bk.calc(cs, r, 3, fx, f, bold=bold); cs.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
bk.bar(cs, 'F5', 'Lost revenue by week', Reference(lg, min_col=2, min_row=6, max_row=17), Reference(lg, min_col=9, min_row=5, max_row=17), w=16, h=8)
po = bk.sheet('Policy'); po.column_dimensions['A'].width = 3; po.column_dimensions['B'].width = 62; po.column_dimensions['C'].width = 18; po.column_dimensions['D'].width = 56
bk.banner(po, 'Policy and reminder scenarios', 'Uses your Settings. Reductions are your guesses.', 2)
PR = [('Missed visits (late cancel + no-show) per month', '=Cost!C8*Settings!C7', NUM, ''), ('Empty slots per month today', '=Cost!C9*Settings!C7', NUM, ''), ('POLICY: missed visits per month after the policy', '=C6*(1-Settings!C11)', NUM, 'your guess for the drop'), ('Slots recovered per month by the policy', '=C7*Settings!C11', NUM, ''), ('Revenue recovered by those slots', '=C9*Settings!C6', MONEY, ''), ('Fee income per month (after waivers)', '=C8*Settings!C9*(1-Settings!C10)', MONEY, 'fees x missed visits left x (1 - waived)'), ('POLICY total benefit per month', '=C10+C11', MONEY, 'recovered revenue + fee income'),
      ('Revenue still lost per month after the policy', '=Cost!C12-C10', MONEY, ''), ('Break-even fee (fee income alone covers the revenue still lost)', '=IF(C8*(1-Settings!C10)>0,C13/(C8*(1-Settings!C10)),"n/a")', MONEY, 'a thinking aid, not a recommendation'),
      ('REMINDERS: slots recovered per month', '=C7*Settings!C12', NUM, 'your guess for the drop'), ('Revenue recovered per month', '=C15*Settings!C6', MONEY, ''), ('Net after reminder software cost', '=C16-Settings!C13', MONEY, ''), ('Slots per month needed to pay for the software', '=IF(Settings!C6>0,Settings!C13/Settings!C6,"n/a")', NUM, ''), ('That is this share of today\'s empty slots', '=IF(AND(ISNUMBER(C18),C7>0),C18/C7,"n/a")', PCT, '')]
for i, (lab, fx, f, note) in enumerate(PR):
    r = 6 + i; bold = lab.startswith(('POLICY', 'REMINDERS')); bk.label(po, r, 2, lab, bold=bold); bk.calc(po, r, 3, fx, f, bold=bold); po.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
bk.cf_neg(po, 'C17')
pw = bk.sheet('Policy Wording'); pw.column_dimensions['A'].width = 3; pw.column_dimensions['B'].width = 110; bk.banner(pw, 'Policy wording (draft)', 'Edit the yellow cells. A starting point only, not legal advice: check local rules.', 2)
TXT = [('Title', '=Settings!C14&" - Appointment and Cancellation Policy"'), ('Notice', '="We reserve your appointment time for you. If you cannot attend, please tell us at least "&Settings!C8&" hours before your appointment so that we can offer the time to someone else."'), ('Fee', '="Appointments cancelled with less than "&Settings!C8&" hours notice, and missed appointments, may be charged a fee of "&TEXT(Settings!C9,"$0.00")&". [Your insurer or payer may not allow this: check before you apply it.]"'), ('Exceptions', '="We may waive the fee in emergencies or other special circumstances at the clinic\'s discretion. Please talk to us if this applies to you."')]
for i, (lab, fx) in enumerate(TXT):
    r = 6 + i * 2; bk.label(pw, r, 2, lab, color=bk.accent); c = pw.cell(r + 1, 2, fx); c.alignment = Alignment(wrap_text=True, vertical='top'); c.font = Font(name=FONT, size=11); c.border = BOX; pw.row_dimensions[r + 1].height = 48
bk.label(pw, 15, 2, 'Your own extra lines (yellow)', color=bk.accent)
for k in range(3): bk.inp(pw, 16 + k, 2, '')
# expected
weeks = len(rows); ev = sum(L) + sum(N); emp = sum(max(0, l + n - r) for l, n, r in zip(L, N, R)); wpm = 52 / 12
avg_emp = emp / weeks; lost_w = avg_emp * 100; lost_m = lost_w * wpm
events_m = ev / weeks * wpm; empty_m = avg_emp * wpm
ev_after = events_m * (1 - .2); rec = empty_m * .2; rec_rev = rec * 100; fee_inc = ev_after * 40 * (1 - .2); still = lost_m - rec_rev
EXP = {('Cost', 'C6'): 12, ('Cost', 'C9'): avg_emp, ('Cost', 'C11'): lost_w, ('Cost', 'C12'): lost_m, ('Cost', 'C13'): lost_w * 52, ('Cost', 'C10'): (ev / weeks) / 40, ('Weekly Log', 'H8'): 4, ('Weekly Log', 'I11'): 600,
       ('Policy', 'C6'): events_m, ('Policy', 'C8'): ev_after, ('Policy', 'C10'): rec_rev, ('Policy', 'C11'): fee_inc, ('Policy', 'C12'): rec_rev + fee_inc, ('Policy', 'C13'): still, ('Policy', 'C14'): still / (ev_after * .8),
       ('Policy', 'C16'): empty_m * .1 * 100, ('Policy', 'C17'): empty_m * .1 * 100 - 60, ('Policy', 'C18'): 0.6, ('Policy', 'C19'): 0.6 / empty_m}
for (s, c), v in EXP.items(): bk.check(s, c, round(v, 6), 0.001, 'hand-computed in Python from the 12 sample weeks')
bk.check('Policy Wording', 'B7', 'Your Clinic - Appointment and Cancellation Policy', 0, 'wording title')
lock(bk); p = bk.save(OUT); meta.append({'id': bk.id, 'file': p, 'checks': bk.checks, 'na_ok': []})
# ================= D13 FRONT-END MARGIN AND REORDER =================
Book.REG.clear()
bk = Book('d20261205-D13', 'Front-End Margin and Reorder Sheet', '#0F766E', '$15', 'Margin by category, reorder list by supplier, dead stock and cash tied up on the shelf.')
bk.start('List your over-the-counter and front-store lines with cost, price, quantity on hand, reorder point and last sold date. The sheet shows margin per item and per category, which lines to reorder and from whom, which stock has not sold for months and how much cash is sitting on the shelf. It holds product data only: no patient or prescription information.',
  ['Open Settings: type the as-of date (type today\'s date or enter =TODAY()), the number of days before stock counts as dead, and edit the category and supplier lists.', 'On Items, replace the 40 sample lines with your own (yellow cells). Pick category and supplier from the drop-downs.', 'Margins shows margin and cash tied up per category and the blended margin; Reorder shows what to order from each supplier.', 'On Items use the filter arrows on the Status column to list only REORDER or DEAD STOCK lines.'],
  ['Margin % = (price - cost) / price. The blended margin is weighted by stock value at retail, so slow, big lines count more.', 'Reference only: a 2014 survey (Hamacher Resource Group, as reported in trade press) showed about 38.2% margin for OTC and personal care against about 21% for prescriptions. It is old, from search summaries, and is not a target for your store.', 'A line is DEAD STOCK when it has on hand stock and has not sold for more than your number of days. A line is REORDER when on hand is at or below its reorder point (and it is not dead stock).', 'Prices, costs and quantities are samples. This is a stock and margin tool for front-store lines: no prescription or patient data belongs in it.'])
st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 50; st.column_dimensions['C'].width = 18; st.column_dimensions['D'].width = 56
bk.banner(st, 'Settings', 'Yellow = yours.', 2)
SET = [('As-of date (type today, or =TODAY())', D(2026, 12, 5), DATE, ''), ('Days without a sale before stock is "dead"', 90, '0', 'Your own rule'), ('Your target margin (%)', 0.35, '0%', 'Yours; not from any survey'), ('Reference: OTC and personal care margin (2014 survey)', 0.382, '0.0%', 'REFERENCE ONLY, old, from search summaries'), ('Reference: prescription margin (2014 survey)', 0.21, '0.0%', 'REFERENCE ONLY, old, from search summaries')]
for i, (lab, v, f, note) in enumerate(SET):
    r = 6 + i; bk.label(st, r, 2, lab, bold=False); bk.inp(st, r, 3, v, f); st.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
dv_num(st, 'C7', 0); dv_num(st, 'C8:C10', 0, 1)
CATS = ['Pain relief', 'Cold and flu', 'Vitamins', 'Personal care', 'First aid', 'Baby', 'Sundries']; SUPS = ['Supplier A', 'Supplier B', 'Supplier C', 'Supplier D']
bk.label(st, 12, 2, 'CATEGORIES', color=bk.accent, size=12)
for k, c in enumerate(CATS): bk.inp(st, 13 + k, 2, c)
bk.label(st, 22, 2, 'SUPPLIERS', color=bk.accent, size=12)
for k, c in enumerate(SUPS): bk.inp(st, 23 + k, 2, c)
CATR = 'Settings!$B$13:$B$19'; SUPR = 'Settings!$B$23:$B$26'
rnd = random.Random(1205); items = []
for i in range(40):
    cat = CATS[i % 7]; sup = SUPS[i % 4]; cost = round(rnd.uniform(1.2, 14), 2); price = round(cost * rnd.uniform(1.25, 1.9), 2); onh = rnd.randint(0, 30); rp = rnd.choice([3, 4, 5, 6, 8]); rq = rnd.choice([6, 12, 12, 24])
    last = D(2026, 12, 5) - datetime.timedelta(days=rnd.choice([2, 5, 9, 14, 20, 33, 47, 60, 75, 95, 120, 180]))
    items.append(['SKU-%03d' % (i + 1), '%s item %d' % (cat, i + 1), cat, sup, cost, price, onh, rp, rq, last])
it = bk.sheet('Items'); bk.banner(it, 'Items', 'One line per product. Grey = formulas. Filter on Status.', 2)
A = 'Settings!$C$6'; DD = 'Settings!$C$7'
FM = {10: '=IF(B{r}="","",G{r}-F{r})', 11: '=IF(OR(B{r}="",G{r}<=0),"",(G{r}-F{r})/G{r})', 12: '=IF(B{r}="","",H{r}*F{r})', 13: '=IF(B{r}="","",H{r}*G{r})', 14: '=IF(OR(B{r}="",K{r}=""),"",' + A + '-K{r})',
      15: '=IF(B{r}="","",IF(AND(ISNUMBER(P{r}),P{r}>' + DD + ',H{r}>0),"DEAD STOCK",IF(H{r}<=I{r},"REORDER","OK")))', 16: '=IF(B{r}="","",IF(Q{r}="REORDER",J{r}*F{r},0))'}
HD = ['SKU', 'Description', 'Category', 'Supplier', 'Cost ($)', 'Price ($)', 'On hand', 'Reorder point', 'Reorder qty', 'Last sold', 'Margin ($)', 'Margin %', 'Stock at cost', 'Stock at retail', 'Days since sold', 'Status', 'Cost of reorder']
FMT = {4: MONEY, 5: MONEY, 9: DATE, 10: MONEY, 11: PCT, 12: MONEY, 13: MONEY, 14: '0', 16: MONEY}
fm = dict(FM)
bk.table(it, 5, 2, HD, items, [11, 22, 15, 13, 10, 10, 9, 10, 10, 13, 11, 10, 12, 12, 11, 14, 13], FMT, fm, extra=25, validations={2: CATR, 3: SUPR})
it.row_dimensions[5].height = 36; bk.cf_formula(it, 'Q6:Q70', 'Q6="REORDER"', 'FEF3C7', '92400E'); bk.cf_formula(it, 'Q6:Q70', 'Q6="DEAD STOCK"', 'FEE2E2', 'B91C1C'); dv_num(it, 'F6:J70', 0); it.auto_filter.ref = 'B5:R70'
LA = 'Items!$%s$6:$%s$70'
def rg(c): return LA % (c, c)
mg = bk.sheet('Margins'); mg.column_dimensions['A'].width = 3
for k, w in zip('BCDEFGH', [22, 10, 16, 18, 16, 16, 16]): mg.column_dimensions[k].width = w
bk.banner(mg, 'Margins and cash tied up', 'By category. Stock-weighted margin uses stock value at retail.', 2)
bk.head(mg, 5, 2, ['Category', 'Lines', 'Average margin %', 'Stock-weighted margin %', 'Stock at cost', 'Dead stock at cost', 'Vs your target (pts)'])
for k in range(7):
    r = 6 + k; bk.calc(mg, r, 2, '=Settings!B%d' % (13 + k)); bk.calc(mg, r, 3, '=COUNTIFS(%s,B%d)' % (rg('D'), r), '0')
    bk.calc(mg, r, 4, '=IFERROR(AVERAGEIFS(%s,%s,B%d),"")' % (rg('M'), rg('D'), r), PCT)
    bk.calc(mg, r, 5, '=IF(SUMIFS(%s,%s,B%d)>0,(SUMIFS(%s,%s,B%d)-SUMIFS(%s,%s,B%d))/SUMIFS(%s,%s,B%d),"")' % (rg('O'), rg('D'), r, rg('O'), rg('D'), r, rg('N'), rg('D'), r, rg('O'), rg('D'), r), PCT)
    bk.calc(mg, r, 6, '=SUMIFS(%s,%s,B%d)' % (rg('N'), rg('D'), r), MONEY)
    bk.calc(mg, r, 7, '=SUMIFS(%s,%s,B%d,%s,"DEAD STOCK")' % (rg('N'), rg('D'), r, rg('Q')), MONEY)
    bk.calc(mg, r, 8, '=IF(ISNUMBER(E%d),(E%d-Settings!$C$8)*100,"")' % (r, r), '0.0')
bk.cf_neg(mg, 'H6:H12')
bk.label(mg, 14, 2, 'ALL LINES', color=bk.accent, size=12)
TT = [('Blended margin (stock-weighted)', '=IF(SUM(%s)>0,(SUM(%s)-SUM(%s))/SUM(%s),"")' % (rg('O'), rg('O'), rg('N'), rg('O')), PCT), ('Cash tied up in stock (at cost)', '=SUM(%s)' % rg('N'), MONEY), ('Dead stock (at cost)', '=SUMIFS(%s,%s,"DEAD STOCK")' % (rg('N'), rg('Q')), MONEY), ('Lines to reorder', '=COUNTIFS(%s,"REORDER")' % rg('Q'), '0'), ('Estimated cost of reorders', '=SUM(%s)' % rg('R'), MONEY),
      ('Reference only: OTC and personal care, 2014 survey', '=Settings!C9', '0.0%'), ('Reference only: prescriptions, 2014 survey', '=Settings!C10', '0.0%')]
for i, (lab, fx, f) in enumerate(TT):
    r = 15 + i; bk.label(mg, r, 2, lab, bold=False); mg.merge_cells(start_row=r, start_column=2, end_row=r, end_column=4); bk.calc(mg, r, 5, fx, f, bold=(i == 0))
bk.label(mg, 23, 2, 'The reference figures are old, from search summaries, and are not a target for your store.', bold=False, size=9)
ro = bk.sheet('Reorder'); ro.column_dimensions['A'].width = 3
for k, w in zip('BCDE', [22, 16, 20, 36]): ro.column_dimensions[k].width = w
bk.banner(ro, 'Reorder by supplier', 'Lines at or below their reorder point (not dead stock). Filter the Items sheet for the full list.', 2)
bk.head(ro, 5, 2, ['Supplier', 'Lines to reorder', 'Estimated cost', 'Dead stock at cost (do not reorder)'])
for k in range(4):
    r = 6 + k; bk.calc(ro, r, 2, '=Settings!B%d' % (23 + k)); bk.calc(ro, r, 3, '=COUNTIFS(%s,B%d,%s,"REORDER")' % (rg('E'), r, rg('Q')), '0'); bk.calc(ro, r, 4, '=SUMIFS(%s,%s,B%d)' % (rg('R'), rg('E'), r), MONEY); bk.calc(ro, r, 5, '=SUMIFS(%s,%s,B%d,%s,"DEAD STOCK")' % (rg('N'), rg('E'), r, rg('Q')), MONEY)
# expected
asof = D(2026, 12, 5); st_ = []
for s_ in items:
    sku, _, cat, sup, cost, price, onh, rp, rq, last = s_; days = (asof - last).days
    status = 'DEAD STOCK' if (days > 90 and onh > 0) else ('REORDER' if onh <= rp else 'OK'); st_.append((cat, sup, cost, price, onh, status, rq))
def catm(cat): ret = sum(o * p for c, s, co, p, o, stt, rq in st_ if c == cat); cs = sum(o * co for c, s, co, p, o, stt, rq in st_ if c == cat); return (ret - cs) / ret if ret else None
avgm = lambda cat: sum((p - co) / p for c, s, co, p, o, stt, rq in st_ if c == cat) / sum(1 for c, *_ in st_ if c == cat)
tot_r = sum(o * p for c, s, co, p, o, stt, rq in st_); tot_c = sum(o * co for c, s, co, p, o, stt, rq in st_)
dead = sum(o * co for c, s, co, p, o, stt, rq in st_ if stt == 'DEAD STOCK'); nre = sum(1 for x in st_ if x[5] == 'REORDER'); cre = sum(rq * co for c, s, co, p, o, stt, rq in st_ if stt == 'REORDER')
sA = [x for x in st_ if x[1] == 'Supplier A' and x[5] == 'REORDER']
EXP = {('Margins', 'E8'): catm('Vitamins'), ('Margins', 'D8'): avgm('Vitamins'), ('Margins', 'C8'): sum(1 for x in st_ if x[0] == 'Vitamins'), ('Margins', 'F8'): sum(o * co for c, s, co, p, o, stt, rq in st_ if c == 'Vitamins'), ('Margins', 'E15'): (tot_r - tot_c) / tot_r, ('Margins', 'E16'): tot_c, ('Margins', 'E17'): dead, ('Margins', 'E18'): nre, ('Margins', 'E19'): cre,
       ('Reorder', 'C6'): len(sA), ('Reorder', 'D6'): sum(rq * co for c, s, co, p, o, stt, rq in sA), ('Items', 'Q6'): st_[0][5], ('Items', 'P6'): (asof - items[0][9]).days, ('Items', 'L6'): round(items[0][5] - items[0][4], 6)}
for (s, c), v in EXP.items(): bk.check(s, c, v if isinstance(v, str) else round(v, 6), 0.001, 'hand-computed in Python from the 40 sample lines')
lock(bk, open_filter=('Items',)); p = bk.save(OUT); meta.append({'id': bk.id, 'file': p, 'checks': bk.checks, 'na_ok': []})
json.dump(meta, open('meta.json', 'w'), indent=1, default=str); print('built', [m['id'] for m in meta])
