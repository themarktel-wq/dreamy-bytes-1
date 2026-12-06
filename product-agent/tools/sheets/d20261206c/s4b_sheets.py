# Lane B 2026-12-06 S4b: four backfill xlsx. usage: python3 s4b_sheets.py <outdir>
import sys, os, json, math, datetime
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); D = datetime.date; meta = []
def kv(bk, ws, r, lab, val, fmt=None, note=None):
    bk.label(ws, r, 2, lab, bold=False); bk.inp(ws, r, 3, val, fmt)
    if note: ws.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
def setup(ws, w=(3, 46, 16, 50)):
    for c, x in zip('ABCD', w): ws.column_dimensions[c].width = x
def fin(bk, slug, price):
    p = bk.save(OUT); meta.append(dict(id=bk.id, title=bk.title, file=p, checks=bk.checks, na_ok=[], slug=slug, price=price)); print('built', p)
# ================= B01 Retreat Pricing and Fill-Scenario Planner =================
bk = Book('d20261206-B01', 'Retreat Pricing and Fill-Scenario Planner', '#7048e8', 25, 'Set a retreat price from your costs and see what happens at full, two-thirds and half fill')
bk.start('Enter your retreat costs and the sheet works out the price per guest needed to reach your profit at a minimum number of guests, break-even guests, profit at full, two-thirds and half fill, and what late cancellations do to revenue.',
  ['Inputs tab: nights, capacity, venue, food, teachers, transport, insurance, marketing, card fee, your own host fee, contingency, expected cancellations and the deposit you keep.', 'Costs tab shows fixed and per-guest costs. Price tab gives the price. Scenarios tab compares fill levels. Cancellations tab shows the effect of late cancels.', 'Every number is an EXAMPLE: replace all of them with your own quotes.'],
  ['Price = ((fixed costs + desired profit) / minimum guests + variable cost per guest) / (1 - card fee %).', 'The market range row is an EXAMPLE from public guides (1,500 to 4,000 per guest, widely different by region and style): enter your own market check.', 'Not financial or tax advice.'])
s = bk.sheet('Inputs'); setup(s); bk.banner(s, 'Inputs', 'Yellow = your inputs. EXAMPLE numbers in USD.', 2)
rows = [('Nights', 5, INT, None), ('Capacity (guests)', 16, INT, None), ('Venue flat fee (fixed)', 0, MONEY0, 'Use this OR the per-person line below'), ('Venue per person per night (variable)', 95, MONEY, None), ('Food per person per day', 60, MONEY, 'EXAMPLE range 40 to 80'), ('Food days', 6, INT, 'Usually nights + 1'), ('Teachers and facilitators (fixed)', 3000, MONEY0, None), ('Transport (fixed)', 600, MONEY0, None), ('Insurance (fixed)', 400, MONEY0, None), ('Marketing and ads (fixed)', 1200, MONEY0, None), ('Host fee for your own time (fixed)', 2500, MONEY0, None), ('Card fee % of revenue', 0.029, PCT, None), ('Contingency % of fixed costs', 0.10, PCT, None), ('Minimum guests to price for', 10, INT, None), ('Desired profit', 2000, MONEY0, None), ('Expected late cancellations (guests)', 2, INT, None), ('Share of price you keep on a late cancel (deposit)', 0.30, PCT, None), ('Market range low (EXAMPLE)', 1500, MONEY0, 'From public guides; replace'), ('Market range high (EXAMPLE)', 4000, MONEY0, 'From public guides; replace')]
for i, (l, v, f, n) in enumerate(rows): kv(bk, s, 6 + i, l, v, f, n)
I = lambda n: 'Inputs!$C$%d' % (5 + n)  # n = 1-based row index in rows
c = bk.sheet('Costs'); setup(c); bk.banner(c, 'Costs', 'Fixed costs do not change with guests; variable costs scale with each guest.', 2)
kv_calc = [('Fixed costs before contingency', '=%s+%s+%s+%s+%s+%s' % (I(3), I(7), I(8), I(9), I(10), I(11)), MONEY0), ('Contingency', '=C6*%s' % I(13), MONEY0), ('TOTAL FIXED COSTS', '=C6+C7', MONEY0), ('Variable cost per guest (venue + food)', '=%s*%s+%s*%s' % (I(4), I(1), I(5), I(6)), MONEY)]
for i, (l, f, m) in enumerate(kv_calc): bk.label(c, 6 + i, 2, l, bold=l.isupper()); bk.calc(c, 6 + i, 3, f, m, bold=l.isupper())
p = bk.sheet('Price'); setup(p); bk.banner(p, 'Price per guest', 'From your costs and your profit target.', 2)
pl = [('Price before card fee', '=(Costs!C8+%s)/%s+Costs!C9' % (I(15), I(14)), MONEY), ('PRICE PER GUEST (rounded up to 10)', '=CEILING(C6/(1-%s),10)' % I(12), MONEY0), ('Break-even guests at this price', '=ROUNDUP(Costs!C8/(C7*(1-%s)-Costs!C9),0)' % I(12), INT), ('Market check', '=IF(C7<%s,"Below the example range",IF(C7>%s,"Above the example range","Within the example range"))' % (I(18), I(19)), None), ('Price as a share of the high end of the range', '=C7/%s' % I(19), PCT)]
for i, (l, f, m) in enumerate(pl): bk.label(p, 6 + i, 2, l, bold=l.isupper()); bk.calc(p, 6 + i, 3, f, m, bold=l.isupper())
sc = bk.sheet('Scenarios'); bk.banner(sc, 'Fill scenarios', 'Same price, different numbers of guests.', 1)
bk.head(sc, 5, 1, ['Scenario', 'Fill share', 'Guests', 'Revenue', 'Card fees', 'Fixed costs', 'Variable costs', 'Profit', 'Margin', 'Profit per guest'], [20, 10, 9, 13, 11, 12, 13, 12, 9, 13])
for i, (n, fr) in enumerate([('Full', 1), ('Two-thirds full', 2 / 3), ('Half full', 0.5)]):
    r = 6 + i; sc.cell(r, 1, n).font = Font(name=FONT, bold=True); bk.inp(sc, r, 2, fr, PCT)
    for j, (f, m) in enumerate([('=ROUND(%s*B%d,0)' % (I(2), r), INT), ('=C%d*Price!$C$7' % r, MONEY0), ('=D%d*%s' % (r, I(12)), MONEY0), ('=Costs!$C$8', MONEY0), ('=C%d*Costs!$C$9' % r, MONEY0), ('=D%d-E%d-F%d-G%d' % (r, r, r, r), MONEY0), ('=IF(D%d>0,H%d/D%d,0)' % (r, r, r), PCT), ('=IF(C%d>0,H%d/C%d,0)' % (r, r, r), MONEY0)]):
        x = sc.cell(r, 3 + j, f); x.number_format = m; x.border = BOX; x.fill = fill('F3F4F6')
bk.cf_neg(sc, 'H6:H8'); bk.bar(sc, 'A11', 'Profit by fill level', Reference(sc, min_col=1, min_row=6, max_row=8), Reference(sc, min_col=8, min_row=5, max_row=8), w=14, h=7)
cx = bk.sheet('Cancellations'); setup(cx); bk.banner(cx, 'Late cancellations', 'What losing guests late does, with the deposit you keep.', 2)
cl = [('Guests booked (capacity)', '=%s' % I(2), INT), ('Late cancellations', '=%s' % I(16), INT), ('Guests who attend', '=C6-C7', INT), ('Revenue from attendees', '=C8*Price!C7', MONEY0), ('Deposit kept from cancellations', '=C7*Price!C7*%s' % I(17), MONEY0), ('Total revenue', '=C9+C10', MONEY0), ('Costs (fixed + attendees x variable + card fee)', '=Costs!C8+C8*Costs!C9+C11*%s' % I(12), MONEY0), ('PROFIT after late cancellations', '=C11-C12', MONEY0), ('Profit lost to cancellations vs full fill', '=Scenarios!H6-C13', MONEY0)]
for i, (l, f, m) in enumerate(cl): bk.label(cx, 6 + i, 2, l, bold=l.isupper()); bk.calc(cx, 6 + i, 3, f, m, bold=l.isupper())
# expected
nights, cap, vpp, food, fd = 5, 16, 95, 60, 6; fixed0 = 0 + 3000 + 600 + 400 + 1200 + 2500; fixed = fixed0 * 1.1; vpg = vpp * nights + food * fd
pbc = (fixed + 2000) / 10 + vpg; price = math.ceil(pbc / (1 - .029) / 10) * 10; be = math.ceil(fixed / (price * (1 - .029) - vpg))
def prof(g): rev = g * price; return rev - rev * .029 - fixed - g * vpg
bk.check('Costs', 'C8', fixed, .001, 'fixed'); bk.check('Costs', 'C9', vpg, .001, 'variable per guest'); bk.check('Price', 'C7', price, .001, 'price'); bk.check('Price', 'C8', be, .001, 'break-even guests')
bk.check('Scenarios', 'H6', prof(16), .001, 'profit full'); bk.check('Scenarios', 'H7', prof(round(16 * 2 / 3)), .001, 'profit 2/3'); bk.check('Scenarios', 'H8', prof(8), .001, 'profit half')
att = 14; rev = att * price + 2 * price * .3; bk.check('Cancellations', 'C13', rev - (fixed + att * vpg + rev * .029), .001, 'profit after cancellations')
fin(bk, 'retreat-pricing-and-fill-scenario-planner', 25)
# ================= B02 Counselling Practice Fee and Break-Even Calculator =================
bk = Book('d20261206-B02', 'Counselling Practice Fee and Break-Even Calculator', '#0f766e', 19, 'Find the minimum fee your practice needs, with no-shows and sliding scale built in')
bk.start('Works out the minimum session fee a private practice needs to cover costs and a personal income target, after tax set-aside, no-shows and a sliding-scale share. Compares caseloads of 15, 20, 25 and 30 sessions a week and shows what collecting no-show fees recovers. Administration and money only: no clinical advice.',
  ['Inputs tab: monthly costs, your personal income target, tax set-aside %, weeks worked, sessions per week, no-show %, sliding-scale share and discount, admin time per session, and the share of no-show fees you collect.', 'Fees tab: minimum fee and the standard fee needed once the sliding-scale discount is included. Caseloads tab: four weekly caseloads side by side. Cancellation tab: what no-show fees recover.', 'All numbers are EXAMPLES: replace them with your own.'],
  ['Minimum fee = (income target / (1 - tax set-aside) + annual costs) / (sessions per week x weeks x (1 - no-show %)).', 'Practitioner reports vary: roughly 20 to 27 sessions a week is typical in some surveys and 30 to 35 in some models, and costs are often cited at 20 to 35 percent of revenue. Treat these as ranges to compare against, not targets.', 'Not tax, financial or clinical advice.'])
s = bk.sheet('Inputs'); setup(s); bk.banner(s, 'Inputs', 'Yellow = your inputs. EXAMPLE numbers.', 2)
rows = [('Room rent (monthly)', 600, MONEY0, None), ('Professional insurance (monthly)', 70, MONEY0, None), ('Supervision (monthly)', 200, MONEY0, None), ('CPD and training (monthly)', 100, MONEY0, None), ('Software and records (monthly)', 60, MONEY0, None), ('Admin and other (monthly)', 80, MONEY0, None), ('Personal income target per year (take-home)', 50000, MONEY0, None), ('Tax set-aside %', 0.25, PCT, 'Your own number'), ('Weeks worked per year', 46, INT, None), ('Target sessions per week', 20, INT, None), ('No-show or late-cancel %', 0.08, PCT, None), ('Share of clients on sliding scale', 0.20, PCT, None), ('Sliding-scale discount', 0.40, PCT, None), ('Admin hours per session', 0.35, NUM, 'Notes, billing, email'), ('Share of no-show fees you collect', 0.0, PCT, '0 if you do not charge')]
for i, (l, v, f, n) in enumerate(rows): kv(bk, s, 6 + i, l, v, f, n)
I = lambda n: 'Inputs!$C$%d' % (5 + n)
bk.label(s, 22, 2, 'Total monthly costs', bold=True); bk.calc(s, 22, 3, '=SUM(C6:C11)', MONEY0); bk.label(s, 23, 2, 'Total yearly costs', bold=True); bk.calc(s, 23, 3, '=C22*12', MONEY0)
f = bk.sheet('Fees'); setup(f); bk.banner(f, 'Fees', 'What each session must earn.', 2)
fl = [('Gross income needed (target / (1 - tax) )', '=%s/(1-%s)' % (I(7), I(8)), MONEY0), ('Plus yearly costs', '=Inputs!C23', MONEY0), ('Revenue needed', '=C6+C7', MONEY0), ('Paid sessions per year', '=%s*%s*(1-%s)' % (I(10), I(9), I(11)), NUM), ('MINIMUM AVERAGE FEE PER PAID SESSION', '=C8/C9', MONEY), ('Average discount across all clients (share x discount)', '=%s*%s' % (I(12), I(13)), PCT), ('STANDARD FEE needed so the average reaches the minimum', '=C10/(1-C11)', MONEY), ('Sliding-scale fee at that standard fee', '=C12*(1-%s)' % I(13), MONEY), ('Cost of one discounted slot', '=C12*%s' % I(13), MONEY), ('Costs as a share of revenue needed', '=C7/C8', PCT)]
for i, (l, fx, m) in enumerate(fl): bk.label(f, 6 + i, 2, l, bold=l.isupper() or l.startswith('STANDARD') or l.startswith('MINIMUM')); bk.calc(f, 6 + i, 3, fx, m, bold=l[0].isupper() and l.split()[0].isupper())
cs = bk.sheet('Caseloads'); bk.banner(cs, 'Caseload scenarios', 'Same standard fee from the Fees tab, different weekly caseloads.', 1)
bk.head(cs, 5, 1, ['Sessions per week', 'Paid sessions per year', 'Revenue (average fee)', 'Costs', 'Before tax set-aside', 'Take-home after set-aside', 'Client hours per week', 'Total hours per week incl. admin', 'Take-home per working hour'], [14, 14, 15, 12, 15, 16, 13, 16, 15])
for i, n in enumerate([15, 20, 25, 30]):
    r = 6 + i; bk.inp(cs, r, 1, n, INT)
    for j, (fx, m) in enumerate([('=A%d*%s*(1-%s)' % (r, I(9), I(11)), NUM), ('=B%d*Fees!$C$12*(1-Fees!$C$11)' % r, MONEY0), ('=Inputs!$C$23', MONEY0), ('=C%d-D%d' % (r, r), MONEY0), ('=E%d*(1-%s)' % (r, I(8)), MONEY0), ('=A%d*(1-%s)' % (r, I(11)), NUM), ('=A%d*(1+%s)' % (r, I(14)), NUM), ('=IF(H%d>0,F%d/(H%d*%s),0)' % (r, r, r, I(9)), MONEY)]):
        x = cs.cell(r, 2 + j, fx); x.number_format = m; x.border = BOX; x.fill = fill('F3F4F6')
bk.cf_neg(cs, 'E6:F9')
cn = bk.sheet('Cancellation'); setup(cn); bk.banner(cn, 'No-show fees', 'What charging for missed sessions recovers.', 2)
cl = [('Missed sessions per year', '=%s*%s*%s' % (I(10), I(9), I(11)), NUM), ('Income lost without any no-show fee', '=C6*Fees!C12*(1-Fees!C11)', MONEY0), ('Share of no-show fees you collect', '=%s' % I(15), PCT), ('Recovered income', '=C7*C8', MONEY0), ('Still lost', '=C7-C9', MONEY0)]
for i, (l, fx, m) in enumerate(cl): bk.label(cn, 6 + i, 2, l, bold=False); bk.calc(cn, 6 + i, 3, fx, m)
cn.cell(12, 2, 'Insurers generally do not reimburse missed-session fees; check your own situation.').font = Font(name=FONT, italic=True, size=10)
costs_y = (600 + 70 + 200 + 100 + 60 + 80) * 12; gross = 50000 / .75; rev_needed = gross + costs_y; paid = 20 * 46 * .92; minfee = rev_needed / paid; stdfee = minfee / (1 - .2 * .4)
bk.check('Fees', 'C10', minfee, .001, 'minimum fee'); bk.check('Fees', 'C12', stdfee, .001, 'standard fee')
rev25 = 25 * 46 * .92 * stdfee * (1 - .08); bk.check('Caseloads', 'C8', rev25, .001, 'revenue at 25/wk'); bk.check('Caseloads', 'F8', (rev25 - costs_y) * .75, .001, 'take-home at 25/wk')
bk.check('Cancellation', 'C7', 20 * 46 * .08 * stdfee * (1 - .08), .001, 'income lost to no-shows')
fin(bk, 'counselling-practice-fee-and-break-even-calculator', 19)
# ================= B03 Lab Unit Cost and Margin Sheet =================
bk = Book('d20261206-B03', 'Lab Unit Cost and Margin Sheet', '#0b7285', 29, 'Know the true cost, margin and margin per hour of each restoration you make')
bk.start('For a small dental lab: loads your overheads and technician cost into an hourly rate, then shows the cost, margin and margin per technician hour of each product label you define, whether a rush fee covers overtime, and the units you must make to break even. Business numbers only: no clinical guidance.',
  ['Overheads tab: monthly overheads. Labour tab: technician cost per hour with burden, productive hours per month and number of technicians.', 'Products tab: one row per product label: material, technician and finishing minutes, shipping, remake allowance, price and units per month.', 'Rush tab, Volume tab and Reference tab read from those.', 'All numbers and product labels are EXAMPLES: use your own.'],
  ['Cost per unit = (material + labour at your hourly cost + overhead per productive hour) x (1 + remake allowance) + shipping, where labour and overhead use technician plus finishing minutes.', 'Third-party example price points on the Reference tab are unverified and vary by region: they are not a recommendation.', 'Not accounting or tax advice.'])
s = bk.sheet('Overheads'); setup(s); bk.banner(s, 'Overheads', 'Monthly amounts.', 2)
for i, (l, v) in enumerate([('Rent', 2200), ('Utilities', 450), ('Software', 300), ('Insurance', 250), ('Equipment depreciation', 600), ('Admin and other', 400)]): kv(bk, s, 6 + i, l, v, MONEY0)
bk.label(s, 12, 2, 'Total monthly overheads', bold=True); bk.calc(s, 12, 3, '=SUM(C6:C11)', MONEY0, bold=True)
lb = bk.sheet('Labour'); setup(lb); bk.banner(lb, 'Labour', 'Technician cost and capacity.', 2)
kv(bk, lb, 6, 'Technician cost per hour incl. burden', 32, MONEY); kv(bk, lb, 7, 'Productive hours per technician per month', 140, INT, 'Hours you can bill, not paid hours'); kv(bk, lb, 8, 'Number of technicians', 2, INT)
bk.label(lb, 9, 2, 'Total productive hours per month', bold=False); bk.calc(lb, 9, 3, '=C7*C8', INT); bk.label(lb, 10, 2, 'OVERHEAD PER PRODUCTIVE HOUR', bold=True); bk.calc(lb, 10, 3, '=Overheads!C12/C9', MONEY, bold=True)
kv(bk, lb, 12, 'Remake allowance default', 0.05, PCT); kv(bk, lb, 13, 'Owner draw wanted per month', 4000, MONEY0)
pr = bk.sheet('Products'); bk.banner(pr, 'Products', 'One row per product label (up to 30). Yellow = you type.', 1)
prods = [('Zirconia crown (EXAMPLE label)', 22, 45, 20, 4.5, .05, 95, 90), ('Layered e-max crown (EXAMPLE label)', 38, 70, 30, 4.5, .06, 155, 40), ('Implant crown (EXAMPLE label)', 55, 85, 30, 6, .07, 210, 20), ('Partial denture (EXAMPLE label)', 40, 120, 40, 6, .05, 240, 15), ('Night guard (EXAMPLE label)', 9, 30, 10, 4, .03, 70, 40)]
Fm = {8: '=IF(A{r}="","",(B{r}+(C{r}+D{r})/60*(Labour!$C$6+Labour!$C$10))*(1+F{r})+E{r})', 9: '=IF(A{r}="","",G{r}-I{r})', 10: '=IF(OR(A{r}="",G{r}<=0),"",J{r}/G{r})', 11: '=IF(OR(A{r}="",C{r}+D{r}<=0),"",J{r}/((C{r}+D{r})/60))', 12: '=IF(A{r}="","",G{r}-B{r}-C{r}/60*Labour!$C$6-D{r}/60*Labour!$C$6-E{r})', 13: '=IF(A{r}="","",H{r}*M{r})', 14: '=IF(A{r}="","",H{r}*(C{r}+D{r})/60)'}
bk.table(pr, 5, 1, ['Product label', 'Material cost', 'Technician minutes', 'Finishing and QC minutes', 'Shipping out', 'Remake allowance', 'Price', 'Units per month', 'Cost per unit', 'Margin per unit', 'Margin %', 'Margin per technician hour', 'Contribution per unit', 'Monthly contribution', 'Technician hours used'],
  [list(p) for p in prods], [34, 11, 12, 13, 10, 11, 10, 10, 11, 11, 9, 14, 13, 13, 13], {1: MONEY, 2: INT, 3: INT, 4: MONEY, 5: PCT, 6: MONEY0, 7: INT, 8: MONEY, 9: MONEY, 10: PCT, 11: MONEY, 12: MONEY, 13: MONEY0, 14: NUM}, Fm, extra=25)
pr.row_dimensions[5].height = 46; bk.cf_neg(pr, 'J6:L35')
# fix: columns after 'Units per month' (index 7): formulas start at index 8; header indexes 0..14
rs = bk.sheet('Rush'); setup(rs, (3, 38, 16, 16)); bk.banner(rs, 'Rush jobs', 'Does the rush fee cover the overtime?', 2)
kv(bk, rs, 6, 'Rush fee as % of price', 0.25, PCT); kv(bk, rs, 7, 'Overtime pay multiplier', 1.5, NUM, 'x normal hourly cost')
bk.head(rs, 9, 2, ['Product label', 'Rush fee', 'Extra overtime cost', 'Net gain on a rush'], [38, 14, 18, 18])
for k in range(30):
    r = 10 + k; pr_r = 6 + k
    for j, fx in enumerate(['=IF(Products!A%d="","",Products!A%d)' % (pr_r, pr_r), '=IF(B%d="","",Products!G%d*$C$6)' % (r, pr_r), '=IF(B%d="","",(Products!C%d+Products!D%d)/60*Labour!$C$6*($C$7-1))' % (r, pr_r, pr_r), '=IF(B%d="","",C%d-D%d)' % (r, r, r)]):
        x = rs.cell(r, 2 + j, fx); x.border = BOX; x.fill = fill('F3F4F6'); x.number_format = ['@', MONEY, MONEY, MONEY][j]
bk.cf_neg(rs, 'E10:E39')
vo = bk.sheet('Volume'); setup(vo); bk.banner(vo, 'Volume and break-even', 'Based on the units per month on the Products tab.', 2)
vl = [('Units per month (all products)', '=SUM(Products!H6:H35)', INT), ('Monthly contribution (price - material - labour - shipping)', '=SUM(Products!N6:N35)', MONEY0), ('Average contribution per unit', '=IF(C6>0,C7/C6,0)', MONEY), ('Monthly overheads', '=Overheads!C12', MONEY0), ('BREAK-EVEN UNITS PER MONTH (at this product mix)', '=IF(C8>0,ROUNDUP(C9/C8,0),0)', INT), ('Monthly profit before owner draw', '=C7-C9', MONEY0), ('Owner draw wanted', '=Labour!C13', MONEY0), ('Left after owner draw', '=C11-C12', MONEY0), ('Technician hours needed per month', '=SUM(Products!O6:O35)', NUM), ('Technician hours available per month', '=Labour!C9', NUM), ('Capacity used', '=IF(C15>0,C14/C15,0)', PCT)]
for i, (l, fx, m) in enumerate(vl): bk.label(vo, 6 + i, 2, l, bold=l.isupper() or 'BREAK' in l); bk.calc(vo, 6 + i, 3, fx, m, bold='BREAK' in l)
bk.cf_neg(vo, 'C11:C13')
rf = bk.sheet('Reference'); rf.column_dimensions['A'].width = 3; rf.column_dimensions['B'].width = 100; bk.banner(rf, 'Reference', 'Third-party examples, unverified.', 2)
for i, t in enumerate(['Public price lists for single crowns show examples in roughly these bands: zirconia about 70 to 110 and layered e-max about 130 to 180 per unit (varies widely by country, lab and year).', 'These are third-party figures, not verified here and not a recommendation. Your own cost and market decide your price.', 'This sheet contains no clinical guidance.']): c = rf.cell(5 + i, 2, t); c.alignment = Alignment(wrap_text=True); rf.row_dimensions[5 + i].height = 32
ovh = 4200; hrs = 280; oph = ovh / hrs
def cost(m, t, q, sh, rem): return (m + (t + q) / 60 * (32 + oph)) * (1 + rem) + sh
cu = [cost(p[1], p[2], p[3], p[4], p[5]) for p in prods]
bk.check('Products', 'I6', cu[0], .001, 'cost zirconia'); bk.check('Products', 'J6', 95 - cu[0], .001, 'margin zirconia'); bk.check('Products', 'I7', cu[1], .001, 'cost e-max'); bk.check('Products', 'L7', (155 - cu[1]) / ((70 + 30) / 60), .001, 'margin per hour e-max')
con = [p[6] - p[1] - (p[2] + p[3]) / 60 * 32 - p[4] for p in prods]; tot = sum(c * p[7] for c, p in zip(con, prods)); units = sum(p[7] for p in prods)
bk.check('Volume', 'C7', tot, .001, 'monthly contribution'); bk.check('Volume', 'C10', math.ceil(4200 / (tot / units)), .001, 'break-even units'); bk.check('Rush', 'D10', 95 * .25 - 0, .001, 'rush fee zirconia') if False else None
bk.check('Rush', 'C10', 95 * .25, .001, 'rush fee zirconia'); bk.check('Rush', 'D10', (45 + 20) / 60 * 32 * .5, .001, 'overtime cost zirconia')
fin(bk, 'lab-unit-cost-and-margin-sheet', 29)
# ================= B09 Records Retention and Data Admin Register =================
bk = Book('d20261206-B09', 'Records Retention and Data Admin Register', '#495057', 19, 'Know what you hold, how long you keep it, and when it is due to be destroyed')
bk.start('A register for a small counselling or therapy practice: set a retention period for each type of record, log records by reference code only, and see when each is due for destruction, plus a destruction log, a privacy checklist with a completeness score and a review calendar. Administration only: it holds no names and no session content.',
  ['Settings tab: set the As-Of date (blank = today) and the retention years for each record type (EXAMPLE years: check your own rules).', 'Register tab: one row per record or file: reference code, type, date the record closed or was last used. The destroy-after date and status calculate.', 'Destruction log: note each destruction. Privacy checklist: answer Y or N. Review calendar: dates for your regular reviews.', 'Do not type names or session content anywhere in this workbook.'],
  ['Retention periods differ by profession, country and state. The years here are EXAMPLES only: check your professional body and the law that applies to you. No US state or HIPAA rules were verified in research for this product.', 'Not legal advice.'])
s = bk.sheet('Settings'); setup(s); bk.banner(s, 'Settings', 'Yellow = your inputs.', 2)
kv(bk, s, 6, 'As-Of date (blank = today)', D(2026, 12, 6), 'yyyy-mm-dd'); bk.label(s, 7, 2, 'Date used', bold=False); bk.calc(s, 7, 3, '=IF(C6="",TODAY(),C6)', 'yyyy-mm-dd'); kv(bk, s, 8, 'Warn this many days before destruction is due', 90, INT)
types = [('Client file', 7), ('Financial records', 7), ('Enquiry and waitlist data', 1), ('Consent forms', 7), ('Emails', 2)]
bk.label(s, 10, 2, 'RECORD TYPES AND RETENTION (EXAMPLE years)', color='495057', size=12)
for i, (t, y) in enumerate(types): bk.inp(s, 11 + i, 2, t); bk.inp(s, 11 + i, 3, y, INT)
rg = bk.sheet('Register'); bk.banner(rg, 'Register', 'Reference codes only. Up to 300 rows.', 1)
regs = [('R-0001', 'Client file', D(2019, 3, 15)), ('R-0002', 'Client file', D(2021, 6, 30)), ('R-0003', 'Financial records', D(2019, 12, 31)), ('R-0004', 'Enquiry and waitlist data', D(2025, 11, 1)), ('R-0005', 'Consent forms', D(2020, 2, 10)), ('R-0006', 'Emails', D(2024, 8, 1)), ('R-0007', 'Client file', D(2024, 9, 12))]
Fm = {3: '=IF(OR(A{r}="",B{r}=""),"",INDEX(Settings!$C$11:$C$15,MATCH(B{r},Settings!$B$11:$B$15,0)))', 4: '=IF(OR(C{r}="",D{r}=""),"",EDATE(C{r},12*D{r}))', 5: '=IF(E{r}="","",E{r}-Settings!$C$7)', 6: '=IF(F{r}="","",IF(F{r}<0,"OVERDUE for destruction",IF(F{r}<=Settings!$C$8,"Due within warning window","Retain")))'}
bk.table(rg, 5, 1, ['Record reference code', 'Record type', 'Closed or last used', 'Retention (years)', 'Destroy after', 'Days until due', 'Status'], [list(r) for r in regs], [20, 28, 16, 12, 14, 12, 26], {2: 'yyyy-mm-dd', 3: INT, 4: 'yyyy-mm-dd', 5: INT}, Fm, extra=300 - len(regs), validations={1: 'Settings!$B$11:$B$15'})
bk.cf_formula(rg, 'G6:G305', 'OR($G6="OVERDUE for destruction",$G6="Due within warning window")'); rg.row_dimensions[5].height = 32
dl = bk.sheet('Destruction log'); bk.banner(dl, 'Destruction log', 'One row each time records are destroyed.', 1)
bk.table(dl, 5, 1, ['Date', 'Record reference code', 'Method', 'Done by', 'Witness'], [[D(2026, 9, 14), 'R-0000 (EXAMPLE)', 'Shredded', 'Practice owner', 'Colleague']], [14, 24, 22, 18, 18], {0: 'yyyy-mm-dd'}, extra=100)
pc = bk.sheet('Privacy checklist'); bk.banner(pc, 'Privacy checklist', 'Answer Y or N. Aim for all Y.', 1); pc.column_dimensions['A'].width = 70; pc.column_dimensions['B'].width = 10
bk.head(pc, 5, 1, ['Question', 'Y or N'], [70, 10])
qs = ['We know what personal data we hold and why', 'We tell clients what we keep and for how long', 'Only people who need to see records can see them', 'Records are stored securely (locked or encrypted)', 'Retention periods are written down and followed', 'Destruction is done securely and logged', 'We have a plan for a data breach', 'We know how to handle a client request to see their records', 'We keep the minimum data needed for scheduling and billing', 'We reviewed this checklist in the last 12 months']
for i, q in enumerate(qs): c = pc.cell(6 + i, 1, q); c.border = BOX; bk.inp(pc, 6 + i, 2, 'Y' if i < 6 else ('N' if i == 6 else 'Y'))
dv = DataValidation(type='list', formula1='"Y,N"'); pc.add_data_validation(dv); dv.add('B6:B15')
pc.cell(17, 1, 'Completeness (share answered Y)').font = Font(name=FONT, bold=True); x = pc.cell(17, 2, '=COUNTIF(B6:B15,"Y")/COUNTA(B6:B15)'); x.number_format = PCT; x.font = Font(name=FONT, bold=True); x.border = BOX
rc = bk.sheet('Review calendar'); setup(rc, (3, 34, 16, 44)); bk.banner(rc, 'Review calendar', 'Regular reviews from the start date.', 2)
kv(bk, rc, 6, 'First review date', D(2027, 1, 15), 'yyyy-mm-dd'); kv(bk, rc, 7, 'Review every (months)', 3, INT)
for k in range(8): rc.cell(9 + k, 2, 'Review %d' % (k + 1)); x = rc.cell(9 + k, 3, '=EDATE($C$6,$C$7*%d)' % k); x.number_format = 'yyyy-mm-dd'; x.border = BOX; x.fill = fill('F3F4F6')
asof = D(2026, 12, 6)
def edate(d, m): y = d.year + (d.month - 1 + m) // 12; mo = (d.month - 1 + m) % 12 + 1; import calendar; return D(y, mo, min(d.day, calendar.monthrange(y, mo)[1]))
yrs = dict(types)
def serial(d): return (d - D(1899, 12, 30)).days
bk.check('Register', 'E6', serial(edate(regs[0][2], 12 * 7)), 0, 'R-0001 destroy after'); bk.check('Register', 'F6', serial(edate(regs[0][2], 84)) - serial(asof), 0, 'R-0001 days')
bk.check('Register', 'E9', serial(edate(regs[3][2], 12)), 0, 'R-0004 destroy after'); bk.check('Register', 'F9', serial(edate(regs[3][2], 12)) - serial(asof), 0, 'R-0004 days')
bk.check('Register', 'E11', serial(edate(regs[5][2], 24)), 0, 'R-0006 destroy after'); bk.check('Privacy checklist', 'B17', 0.9, .001, 'completeness'); bk.check('Review calendar', 'C12', serial(edate(D(2027, 1, 15), 9)), 0, 'review 4')
fin(bk, 'records-retention-and-data-admin-register', 19)
json.dump(meta, open('meta.json', 'w'), default=str, indent=1)
