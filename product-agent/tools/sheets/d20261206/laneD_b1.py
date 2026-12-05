# Lane D 2026-12-06 build1 spreadsheets: D01 Room Revenue and Channel Take-Home, D06 Site Rate Card and Seasonal Pricing Planner. usage: python3 laneD_b1.py <outdir>
import sys, os, json, math, random, datetime
sys.path.insert(0, '..')
from xl import *
from openpyxl.styles import Protection
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date
def dv_num(ws, rng, lo=0, hi=None):
    d = DataValidation(type='decimal', operator='between' if hi is not None else 'greaterThanOrEqual', formula1=str(lo), formula2=str(hi) if hi is not None else None, allow_blank=True)
    d.error = 'Enter a number' + (' between %s and %s' % (lo, hi) if hi is not None else ' of %s or more' % lo); d.showErrorMessage = True; ws.add_data_validation(d); d.add(rng)
def lock(bk):
    for ws in bk.wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if c.fill and c.fill.fgColor and c.fill.fgColor.rgb in ('00FFF4C2', 'FFFFF4C2'): c.protection = Protection(locked=False)
        ws.protection.sheet = True; ws.protection.formatColumns = False; ws.protection.formatRows = False
def note(ws, r, c, t): ws.cell(r, c, t).font = Font(name=FONT, size=9, italic=True, color='6B7280')
meta = []
# ===================== D01 ROOM REVENUE AND CHANNEL TAKE-HOME =====================
bk = Book('d20261206-D01', 'Room Revenue and Channel Take-Home Sheet', '#9A3412', '$19', 'Occupancy, ADR and RevPAR for your rooms, and what each booking channel really leaves you.')
bk.start('Enter your rooms, your channels and their commissions, then log each booking. The sheet shows occupancy, ADR and RevPAR by month and by room, what each channel leaves after commission, your blended commission rate, and a what-if for moving some OTA nights to direct bookings.',
  ['Open Settings: type your room names and listed rates, and your booking channels with their commission % (your own contracts; the 15% OTA is only an example).', 'Log bookings on the Bookings sheet: check-in date, room, channel, nights and the room revenue the guest paid for those nights (before taxes).', 'On Monthly, type the first day of each month you want to analyse (for example 1 Sep 2026). Read occupancy, ADR and RevPAR.', 'Open By Room, Channels and What-If for the room view, the channel view and the shift-to-direct scenario.', 'Benchmarks shows dated reference ranges from public sources. They are references, not targets for your property.'],
  ['ADR = room revenue / occupied nights. Occupancy = occupied nights / available nights. RevPAR = ADR x occupancy (the same as room revenue / available nights).', 'A booking is counted in the month of its check-in date, even if the stay runs into the next month. Keep long stays in mind when you read a single month.', 'Commission is a percentage of the room revenue you enter. Fixed channel fees (listing or subscription fees) are not modelled: subtract them separately.', 'Lodging tax, licence and filing rules differ by city and county and are not included. This is a planning sheet, not tax or accounting advice.'])
st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 30; st.column_dimensions['C'].width = 16; st.column_dimensions['D'].width = 60
bk.banner(st, 'Settings', 'Yellow = yours. Sample B&B shown.', 2)
bk.label(st, 5, 2, 'ROOMS', color=bk.accent, size=12); bk.label(st, 5, 3, 'Listed rate ($)', color=bk.accent, size=10)
ROOMS = [('Garden Room', 120), ('Lake View', 150), ('Attic Room', 95), ('Courtyard Suite', 190)]
for i in range(8):
    r = 6 + i; bk.inp(st, r, 2, ROOMS[i][0] if i < 4 else None); bk.inp(st, r, 3, ROOMS[i][1] if i < 4 else None, MONEY)
bk.label(st, 15, 2, 'CHANNELS', color=bk.accent, size=12); bk.label(st, 15, 3, 'Commission %', color=bk.accent, size=10)
CHAN = [('Direct', 0.0), ('OTA', 0.15), ('Directory', 0.0)]
for i in range(5):
    r = 16 + i; bk.inp(st, r, 2, CHAN[i][0] if i < 3 else None); bk.inp(st, r, 3, CHAN[i][1] if i < 3 else None, '0.0%')
note(st, 16, 4, 'Direct: card fees are not included here'); note(st, 17, 4, 'EXAMPLE 15%: use your own contract (sources quote 15-30%)'); note(st, 18, 4, 'Example: annual flat fee, no commission')
dv_num(st, 'C6:C13', 0); dv_num(st, 'C16:C20', 0, 0.6)
rnd = random.Random(1206); rows = []
for m in (9, 10, 11):
    for k in range(12):
        day = rnd.randint(1, 27); room = rnd.choice(ROOMS); ch = rnd.choices(['Direct', 'OTA', 'Directory'], [40, 45, 15])[0]; nights = rnd.choice([1, 2, 2, 3, 4]); rev = round(nights * room[1] * rnd.uniform(.9, 1.1))
        rows.append([D(2026, m, day), room[0], ch, nights, rev])
bz = bk.sheet('Bookings'); bk.banner(bz, 'Bookings', 'One row per booking. Revenue = room revenue for the nights, before taxes.', 2)
FM = {5: '=IF(B{r}="","",DATE(YEAR(B{r}),MONTH(B{r}),1))', 6: '=IF(B{r}="","",IFERROR(VLOOKUP(D{r},Settings!$B$16:$C$20,2,FALSE),0))', 7: '=IF(B{r}="","",F{r}*H{r})', 8: '=IF(B{r}="","",F{r}-I{r})', 9: '=IF(OR(B{r}="",E{r}<=0),"",F{r}/E{r})'}
bk.table(bz, 5, 2, ['Check-in date', 'Room', 'Channel', 'Nights', 'Room revenue ($)', 'Month', 'Commission %', 'Commission ($)', 'Take-home ($)', 'ADR of booking'], rows, [14, 20, 14, 9, 15, 13, 13, 14, 14, 14], {0: DATE, 3: '0', 4: MONEY, 5: 'mmm yyyy', 6: '0.0%', 7: MONEY, 8: MONEY, 9: MONEY}, FM, extra=70, validations={1: 'Settings!$B$6:$B$13', 2: 'Settings!$B$16:$B$20'})
bz.row_dimensions[5].height = 34; dv_num(bz, 'E6:F105', 0)
BR = lambda c: 'Bookings!$%s$6:$%s$105' % (c, c)
mo = bk.sheet('Monthly'); bk.banner(mo, 'Monthly', 'Type the first day of each month in the yellow cells.', 2)
for k, w in zip('BCDEFGHIJKL', [14, 9, 12, 12, 14, 12, 12, 12, 14, 14, 14]): mo.column_dimensions[k].width = w
bk.head(mo, 5, 2, ['Month (1st day)', 'Days', 'Available nights', 'Occupied nights', 'Room revenue', 'Occupancy', 'ADR', 'RevPAR', 'Commission', 'Take-home', 'Blended commission %'])
mrows = [D(2026, 9, 1), D(2026, 10, 1), D(2026, 11, 1)]
for k in range(12):
    r = 6 + k; bk.inp(mo, r, 2, mrows[k] if k < 3 else None, 'mmm yyyy')
    bk.calc(mo, r, 3, '=IF(B%d="","",DAY(EOMONTH(B%d,0)))' % (r, r), '0'); bk.calc(mo, r, 4, '=IF(B%d="","",COUNTA(Settings!$B$6:$B$13)*C%d)' % (r, r), '0')
    bk.calc(mo, r, 5, '=IF(B%d="","",SUMIFS(%s,%s,B%d))' % (r, BR('E'), BR('G'), r), '0'); bk.calc(mo, r, 6, '=IF(B%d="","",SUMIFS(%s,%s,B%d))' % (r, BR('F'), BR('G'), r), MONEY)
    bk.calc(mo, r, 7, '=IF(B%d="","",IF(D%d>0,E%d/D%d,0))' % (r, r, r, r), PCT); bk.calc(mo, r, 8, '=IF(B%d="","",IF(E%d>0,F%d/E%d,0))' % (r, r, r, r), MONEY); bk.calc(mo, r, 9, '=IF(B%d="","",H%d*G%d)' % (r, r, r), MONEY)
    bk.calc(mo, r, 10, '=IF(B%d="","",SUMIFS(%s,%s,B%d))' % (r, BR('I'), BR('G'), r), MONEY); bk.calc(mo, r, 11, '=IF(B%d="","",F%d-J%d)' % (r, r, r), MONEY); bk.calc(mo, r, 12, '=IF(B%d="","",IF(F%d>0,J%d/F%d,0))' % (r, r, r, r), PCT)
bk.bar(mo, 'B20', 'Room revenue by month', Reference(mo, min_col=2, min_row=6, max_row=8), Reference(mo, min_col=6, min_row=5, max_row=8), w=16, h=7)
rm = bk.sheet('By Room'); bk.banner(rm, 'By room', 'Over all the months listed on Monthly.', 2)
for k, w in zip('BCDEFGH', [20, 12, 14, 12, 12, 12, 16]): rm.column_dimensions[k].width = w
bk.head(rm, 5, 2, ['Room', 'Occupied nights', 'Room revenue', 'Occupancy', 'ADR', 'RevPAR', 'ADR vs listed rate'])
for k in range(8):
    r = 6 + k; s = 6 + k
    bk.calc(rm, r, 2, '=IF(Settings!B%d="","",Settings!B%d)' % (s, s)); bk.calc(rm, r, 3, '=IF(B%d="","",SUMIFS(%s,%s,B%d))' % (r, BR('E'), BR('C'), r), '0'); bk.calc(rm, r, 4, '=IF(B%d="","",SUMIFS(%s,%s,B%d))' % (r, BR('F'), BR('C'), r), MONEY)
    bk.calc(rm, r, 5, '=IF(B%d="","",IF(SUM(Monthly!$C$6:$C$17)>0,C%d/SUM(Monthly!$C$6:$C$17),0))' % (r, r), PCT); bk.calc(rm, r, 6, '=IF(B%d="","",IF(C%d>0,D%d/C%d,0))' % (r, r, r, r), MONEY); bk.calc(rm, r, 7, '=IF(B%d="","",F%d*E%d)' % (r, r, r), MONEY)
    bk.calc(rm, r, 8, '=IF(OR(B%d="",Settings!C%d="",F%d=0),"",F%d/Settings!C%d-1)' % (r, s, r, r, s), PCT)
ch = bk.sheet('Channels'); bk.banner(ch, 'Channels', 'What each channel leaves after commission.', 2)
for k, w in zip('BCDEFGHI', [16, 12, 14, 14, 13, 14, 14, 16]): ch.column_dimensions[k].width = w
bk.head(ch, 5, 2, ['Channel', 'Nights', 'Room revenue', 'Share of revenue', 'Commission %', 'Commission', 'Take-home', 'Take-home per night'])
for k in range(5):
    r = 6 + k; s = 16 + k
    bk.calc(ch, r, 2, '=IF(Settings!B%d="","",Settings!B%d)' % (s, s)); bk.calc(ch, r, 3, '=IF(B%d="","",SUMIFS(%s,%s,B%d))' % (r, BR('E'), BR('D'), r), '0'); bk.calc(ch, r, 4, '=IF(B%d="","",SUMIFS(%s,%s,B%d))' % (r, BR('F'), BR('D'), r), MONEY)
    bk.calc(ch, r, 5, '=IF(B%d="","",IF(SUM($D$6:$D$10)>0,D%d/SUM($D$6:$D$10),0))' % (r, r), PCT); bk.calc(ch, r, 6, '=IF(B%d="","",Settings!C%d)' % (r, s), '0.0%'); bk.calc(ch, r, 7, '=IF(B%d="","",SUMIFS(%s,%s,B%d))' % (r, BR('I'), BR('D'), r), MONEY)
    bk.calc(ch, r, 8, '=IF(B%d="","",D%d-G%d)' % (r, r, r), MONEY); bk.calc(ch, r, 9, '=IF(B%d="","",IF(C%d>0,H%d/C%d,0))' % (r, r, r, r), MONEY)
bk.label(ch, 12, 2, 'All channels'); bk.calc(ch, 12, 3, '=SUM(C6:C10)', '0'); bk.calc(ch, 12, 4, '=SUM(D6:D10)', MONEY); bk.calc(ch, 12, 7, '=SUM(G6:G10)', MONEY); bk.calc(ch, 12, 8, '=SUM(H6:H10)', MONEY)
bk.label(ch, 13, 2, 'Blended commission rate'); bk.calc(ch, 13, 4, '=IF(D12>0,G12/D12,0)', PCT, bold=True)
bk.bar(ch, 'B16', 'Take-home by channel', Reference(ch, min_col=2, min_row=6, max_row=8), Reference(ch, min_col=8, min_row=5, max_row=8), w=14, h=7)
wi = bk.sheet('What-If'); wi.column_dimensions['A'].width = 3; wi.column_dimensions['B'].width = 58; wi.column_dimensions['C'].width = 18; wi.column_dimensions['D'].width = 50
bk.banner(wi, 'What if more guests booked direct?', 'Move some nights from one channel to another and see the difference.', 2)
bk.label(wi, 6, 2, 'Move nights FROM channel', bold=False); bk.inp(wi, 6, 3, 'OTA'); bk.label(wi, 7, 2, 'Move nights TO channel', bold=False); bk.inp(wi, 7, 3, 'Direct'); bk.label(wi, 8, 2, 'Share of the FROM channel\'s nights that move (%)', bold=False); bk.inp(wi, 8, 3, 0.20, '0%'); bk.label(wi, 9, 2, 'Discount you give those guests for booking direct (%)', bold=False); bk.inp(wi, 9, 3, 0, '0%')
dvl = DataValidation(type='list', formula1='Settings!$B$16:$B$20', allow_blank=True); wi.add_data_validation(dvl); dvl.add('C6:C7'); dv_num(wi, 'C8:C9', 0, 1)
note(wi, 8, 4, 'Your assumption: guests are not guaranteed to switch')
CA = 'Channels!$B$6:$B$10'
WR = [('Nights moved', '=C8*SUMIFS(Channels!$C$6:$C$10,%s,C6)' % CA, '0.0', ''), ('Room revenue moved (before discount)', '=C8*SUMIFS(Channels!$D$6:$D$10,%s,C6)' % CA, MONEY, 'assumes the same ADR in both channels'), ('Commission % FROM channel', '=IFERROR(VLOOKUP(C6,Settings!$B$16:$C$20,2,FALSE),0)', '0.0%', ''), ('Commission % TO channel', '=IFERROR(VLOOKUP(C7,Settings!$B$16:$C$20,2,FALSE),0)', '0.0%', ''),
      ('Take-home on those nights today', '=C11*(1-C12)', MONEY, ''), ('Take-home on those nights after the move', '=C11*(1-C9)*(1-C13)', MONEY, ''), ('EXTRA TAKE-HOME', '=C15-C14', MONEY, 'what the shift is worth over the months entered'), ('Total take-home now', '=Channels!H12', MONEY, ''), ('Total take-home after the shift', '=C17+C16', MONEY, ''), ('Blended commission now', '=Channels!D13', PCT, ''), ('Blended commission after', '=IF(Channels!D12-C11*C9>0,(Channels!G12-C11*C12+C11*(1-C9)*C13)/(Channels!D12-C11*C9),0)', PCT, '')]
for i, (lab, fx, f, nt) in enumerate(WR):
    r = 10 + i; bold = lab.isupper() or lab.startswith('EXTRA'); bk.label(wi, r, 2, lab, bold=bold); bk.calc(wi, r, 3, fx, f, bold=bold); note(wi, r, 4, nt)
bk.cf_neg(wi, 'C16')
bm = bk.sheet('Benchmarks'); bm.column_dimensions['A'].width = 3; bm.column_dimensions['B'].width = 52; bm.column_dimensions['C'].width = 30; bm.column_dimensions['D'].width = 30; bm.column_dimensions['E'].width = 20
bk.banner(bm, 'Benchmarks (reference only, not targets)', 'Public figures seen in search summaries on 2026-12-06. They conflict and may not fit your market.', 2)
bk.head(bm, 5, 2, ['Reference', 'Figure', 'Source type', 'Confidence'])
BM = [('Generic occupancy ranges for small lodging', '60-80% (blogs also say about 65%, range 50-85%)', 'Software vendor blogs', 'Low'), ('Generic ADR ranges', 'Urban $140-$200, tourist $160-$250, rural $90-$130', 'Software vendor blog', 'Low'), ('One local lodging report (Door County, WI)', 'B&B occupancy 20% year to date 2026, ADR $212.99', 'Local tourism report, via search summary', 'Low-Medium'), ('OTA commissions quoted by vendors', '15-30%', 'Vendor claim', 'Low')]
for i, rw in enumerate(BM):
    for j, v in enumerate(rw): c = bm.cell(6 + i, 2 + j, v); c.font = Font(name=FONT, size=10); c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical='top')
    bm.row_dimensions[6 + i].height = 34
bm.cell(11, 2, 'These are not targets. Local seasonality, room count and rates make your own numbers the right ones to watch.').font = Font(name=FONT, size=10, italic=True)
# expected
RR = {r[0]: r[1] for r in ROOMS}; CM = {'Direct': 0.0, 'OTA': 0.15, 'Directory': 0.0}
def mkey(d): return (d.year, d.month)
months = [(2026, 9), (2026, 10), (2026, 11)]; days = {m: [30, 31, 30][i] for i, m in enumerate(months)}
EX = {}
for i, m in enumerate(months):
    bs = [b for b in rows if mkey(b[0]) == m]; occ = sum(b[3] for b in bs); rev = sum(b[4] for b in bs); avail = 4 * days[m]; adr = rev / occ if occ else 0; com = sum(b[4] * CM[b[2]] for b in bs)
    r = 6 + i; EX.update({('Monthly', 'D%d' % r): avail, ('Monthly', 'E%d' % r): occ, ('Monthly', 'F%d' % r): rev, ('Monthly', 'G%d' % r): occ / avail, ('Monthly', 'H%d' % r): adr, ('Monthly', 'I%d' % r): adr * occ / avail, ('Monthly', 'J%d' % r): com, ('Monthly', 'K%d' % r): rev - com, ('Monthly', 'L%d' % r): com / rev if rev else 0})
tot_days = sum(days.values()); tr = sum(b[4] for b in rows)
for i, rm_ in enumerate([r[0] for r in ROOMS]):
    bs = [b for b in rows if b[1] == rm_]; o = sum(b[3] for b in bs); rv = sum(b[4] for b in bs); r = 6 + i
    EX.update({('By Room', 'C%d' % r): o, ('By Room', 'D%d' % r): rv, ('By Room', 'E%d' % r): o / tot_days, ('By Room', 'F%d' % r): rv / o if o else 0})
for i, c in enumerate(['Direct', 'OTA', 'Directory']):
    bs = [b for b in rows if b[2] == c]; n = sum(b[3] for b in bs); rv = sum(b[4] for b in bs); r = 6 + i
    EX.update({('Channels', 'C%d' % r): n, ('Channels', 'D%d' % r): rv, ('Channels', 'G%d' % r): rv * CM[c], ('Channels', 'H%d' % r): rv * (1 - CM[c]), ('Channels', 'E%d' % r): rv / tr})
tcom = sum(b[4] * CM[b[2]] for b in rows); ota = [b for b in rows if b[2] == 'OTA']; on = sum(b[3] for b in ota); orv = sum(b[4] for b in ota)
EX.update({('Channels', 'D12'): tr, ('Channels', 'G12'): tcom, ('Channels', 'D13'): tcom / tr, ('What-If', 'C10'): .2 * on, ('What-If', 'C11'): .2 * orv, ('What-If', 'C14'): .2 * orv * .85, ('What-If', 'C15'): .2 * orv, ('What-If', 'C16'): .2 * orv * .15, ('What-If', 'C18'): tr - tcom + .2 * orv * .15, ('What-If', 'C20'): (tcom - .2 * orv * .15) / tr})
for (s, c), v in EX.items(): bk.check(s, c, round(v, 6), 0.001, 'hand-computed in Python from the 36 sample bookings')
lock(bk); p = bk.save(OUT); meta.append({'id': bk.id, 'file': p, 'checks': bk.checks, 'na_ok': []})
# ===================== D06 SITE RATE CARD AND SEASONAL PRICING =====================
Book.REG.clear()
bk = Book('d20261206-D06', 'Site Rate Card and Seasonal Pricing Planner', '#166534', '$19', 'Build a rate card by site type and season, then see what each price change does to revenue.')
bk.start('Enter your site types with base rates and counts, define seasons and their multipliers, set a weekend uplift, holiday minimum stays and a weekly discount, and the sheet builds a printable rate card. The Scenario sheet compares projected revenue at your current flat rates with the new rate card, for the occupancy you assume.',
  ['Open Settings: edit site types (count, base rate, hookup add-on, current flat rate), seasons (multiplier, dates, occupancy you assume), the weekend uplift, holidays and the weekly discount.', 'Read Rate Card: nightly weekday and weekend rates by site type and season, the 7-night price and holiday prices.', 'Open Scenario: compare projected revenue for the current flat rates with the new rate card. Use the demand drop cell to be careful about price increases.', 'Print the Rate Card sheet (it is set to fit on a landscape page).'],
  ['Season multipliers (1.00 peak, 0.75 shoulder, 0.60 off), the 20% weekend uplift, the 25% holiday surcharge and the 10% weekly discount are EXAMPLES only. Public guides suggest a wide range of values: set your own.', 'Nightly rate = (base + hookup add-on) x season multiplier, rounded to your step. Weekend nights (Fri and Sat) add the weekend uplift. Holidays add a surcharge on the weekend rate of the season the date falls in.', 'Revenue = sites x nights in season x occupancy x average rate. Occupancy is your assumption, not a forecast. Higher prices may lower occupancy: the demand drop cell lets you test that.', 'This planner is not tax or legal advice. Check local rules on taxes and posted rates.'])
st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3
for k, w in zip('BCDEFG', [30, 14, 14, 16, 16, 40]): st.column_dimensions[k].width = w
bk.banner(st, 'Settings', 'Yellow = yours. Examples shown.', 2)
bk.head(st, 5, 2, ['Site type', 'Sites', 'Base rate ($/night)', 'Hookup add-on ($/night)', 'Your current flat rate ($)'])
TYPES = [('Tent site', 4, 30, 0, 30), ('RV site with hookups', 4, 45, 5, 48), ('Cabin', 2, 90, 0, 95)]
for i in range(6):
    r = 6 + i; t = TYPES[i] if i < 3 else (None,) * 5
    bk.inp(st, r, 2, t[0]); bk.inp(st, r, 3, t[1], '0'); bk.inp(st, r, 4, t[2], MONEY); bk.inp(st, r, 5, t[3], MONEY); bk.inp(st, r, 6, t[4], MONEY)
dv_num(st, 'C6:F11', 0)
bk.head(st, 14, 2, ['Season', 'Multiplier', 'Start date', 'End date', 'Occupancy you assume', 'Nights in season'])
SEAS = [('Peak', 1.00, D(2027, 6, 15), D(2027, 9, 6), .80), ('Shoulder', 0.75, D(2027, 4, 15), D(2027, 6, 14), .50), ('Off', 0.60, D(2027, 9, 7), D(2027, 10, 31), .20)]
for i, s in enumerate(SEAS):
    r = 15 + i; bk.inp(st, r, 2, s[0]); bk.inp(st, r, 3, s[1], '0.00'); bk.inp(st, r, 4, s[2], DATE); bk.inp(st, r, 5, s[3], DATE); bk.inp(st, r, 6, s[4], '0%'); bk.calc(st, r, 7, '=IF(AND(D%d<>"",E%d<>""),E%d-D%d+1,0)' % (r, r, r, r), '0')
note(st, 18, 2, 'Season dates should not overlap. Multipliers are examples.')
dv_num(st, 'C15:C17', 0, 5); dv_num(st, 'F15:F17', 0, 1)
RULES = [('Weekend uplift (Fri and Sat nights)', 0.20, '0%'), ('Weekly discount (%)', 0.10, '0%'), ('Weekly discount starts at this many nights', 7, '0'), ('Holiday surcharge (% on weekend rate)', 0.25, '0%'), ('Round rates to the nearest ($)', 1, MONEY), ('Weekend share of nights (for projections)', '=2/7', '0.0%'), ('Demand drop if rates rise (%, your guess)', 0.0, '0%')]
bk.label(st, 20, 2, 'RULES', color=bk.accent, size=12)
for i, (lab, v, f) in enumerate(RULES): r = 21 + i; bk.label(st, r, 2, lab, bold=False); bk.inp(st, r, 3, v, f)
dv_num(st, 'C21:C22', 0, 1); dv_num(st, 'C23', 1); dv_num(st, 'C24', 0, 3); dv_num(st, 'C25', 0); dv_num(st, 'C26:C27', 0, 1)
bk.head(st, 30, 2, ['Holiday', 'Date', 'Minimum nights'])
HOL = [('Memorial Day weekend (Sat)', D(2027, 5, 29), 3), ('Fourth of July weekend (Sat)', D(2027, 7, 3), 3), ('Labor Day weekend (Sat)', D(2027, 9, 4), 3)]
for i in range(5):
    r = 31 + i; h = HOL[i] if i < 3 else (None,) * 3; bk.inp(st, r, 2, h[0]); bk.inp(st, r, 3, h[1], DATE); bk.inp(st, r, 4, h[2], '0')
rc = bk.sheet('Rate Card'); rc.column_dimensions['A'].width = 3
for k, w in zip('BCDEFGHIJKLM', [26, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13]): rc.column_dimensions[k].width = w
rc.cell(2, 2, 'Rate Card').font = Font(name=FONT, bold=True, size=22, color=bk.accent); rc.cell(3, 2, 'Per night. Weekend = Friday and Saturday nights.').font = Font(name=FONT, size=11, italic=True, color='6B7280')
heads = ['Site type']
for i in range(3): heads += ['Weekday', 'Weekend', '7-night stay']
bk.head(rc, 6, 2, heads)
for i in range(3): rc.merge_cells(start_row=5, start_column=3 + 3 * i, end_row=5, end_column=5 + 3 * i); x = rc.cell(5, 3 + 3 * i, '=Settings!B%d&" (x"&TEXT(Settings!C%d,"0.00")&")"' % (15 + i, 15 + i)); x.font = Font(name=FONT, bold=True, color='FFFFFF'); x.fill = fill(bk.accent); x.alignment = Alignment(horizontal='center')
for k in range(6):
    r = 7 + k; s = 6 + k; bk.calc(rc, r, 2, '=IF(Settings!B%d="","",Settings!B%d)' % (s, s))
    for i in range(3):
        c0 = 3 + 3 * i; sr = 15 + i; wk = '=IF($B%d="","",ROUND((Settings!$D%d+Settings!$E%d)*Settings!$C$%d/Settings!$C$25,0)*Settings!$C$25)' % (r, s, s, sr)
        bk.calc(rc, r, c0, wk, MONEY0); bk.calc(rc, r, c0 + 1, '=IF($B%d="","",ROUND(%s*(1+Settings!$C$21)/Settings!$C$25,0)*Settings!$C$25)' % (r, CL(c0) + str(r)), MONEY0)
        bk.calc(rc, r, c0 + 2, '=IF($B%d="","",(5*%s%d+2*%s%d)*(1-Settings!$C$22))' % (r, CL(c0), r, CL(c0 + 1), r), MONEY0)
rc.cell(14, 2, '="7-night stays get "&TEXT(Settings!C22,"0%")&" off from "&Settings!C23&" nights."').font = Font(name=FONT, size=10, italic=True)
bk.label(rc, 16, 2, 'HOLIDAYS', color=bk.accent, size=12)
bk.head(rc, 17, 2, ['Holiday', 'Date', 'Min nights', 'Season multiplier', 'Surcharge'] + [None] * 0)
for k in range(6): pass
hd = ['Holiday', 'Date', 'Minimum nights', 'Season multiplier', 'Surcharge']
for j in range(6): x = rc.cell(17, 7 + j, '=IF(Settings!B%d="","",Settings!B%d)' % (6 + j, 6 + j)); x.font = Font(name=FONT, bold=True, color='FFFFFF', size=9); x.fill = fill(bk.accent); x.alignment = Alignment(horizontal='center', wrap_text=True)
rc.row_dimensions[17].height = 34
for k in range(5):
    r = 18 + k; s = 31 + k
    bk.calc(rc, r, 2, '=IF(Settings!B%d="","",Settings!B%d)' % (s, s)); bk.calc(rc, r, 3, '=IF(Settings!C%d="","",Settings!C%d)' % (s, s), DATE); bk.calc(rc, r, 4, '=IF(Settings!B%d="","",Settings!D%d)' % (s, s), '0')
    bk.calc(rc, r, 5, '=IF(Settings!C%d="","",SUMPRODUCT((C%d>=Settings!$D$15:$D$17)*(C%d<=Settings!$E$15:$E$17)*Settings!$C$15:$C$17))' % (s, r, r), '0.00'); bk.calc(rc, r, 6, '=IF(B%d="","",Settings!$C$24)' % r, '0%')
    for j in range(6):
        bk.calc(rc, r, 7 + j, '=IF(OR($B%d="",%s$17="",$E%d=0),"",ROUND((Settings!$D$%d+Settings!$E$%d)*$E%d*(1+Settings!$C$21)*(1+$F%d)/Settings!$C$25,0)*Settings!$C$25)' % (r, CL(7 + j), r, 6 + j, 6 + j, r, r), MONEY0)
rc.cell(24, 2, 'Holiday price = (base + hookup) x multiplier of the season the date is in x weekend uplift x (1 + surcharge). "0.00" multiplier means the date is outside your seasons.').font = Font(name=FONT, size=9, italic=True, color='6B7280')
sc = bk.sheet('Scenario'); sc.column_dimensions['A'].width = 3
for k, w in zip('BCDEFGHIJ', [26, 14, 15, 15, 15, 16, 16, 16, 16]): sc.column_dimensions[k].width = w
bk.banner(sc, 'Scenario: current flat rates vs the new rate card', 'Projected revenue for the season dates and occupancy you assumed.', 2)
bk.head(sc, 5, 2, ['Site type', 'Sites', 'Current flat rate', 'Revenue now: ' + 'Peak', 'Shoulder', 'Off', 'Revenue now: total', 'Revenue new: total', 'Change'])
for i in range(3): sc.cell(5, 5 + i, '="Now: "&Settings!B%d' % (15 + i))
for k in range(6):
    r = 6 + k; s = 6 + k; bk.calc(sc, r, 2, '=IF(Settings!B%d="","",Settings!B%d)' % (s, s)); bk.calc(sc, r, 3, '=IF(B%d="","",Settings!C%d)' % (r, s), '0'); bk.calc(sc, r, 4, '=IF(B%d="","",Settings!F%d)' % (r, s), MONEY)
    for i in range(3): bk.calc(sc, r, 5 + i, '=IF($B%d="","",$C%d*Settings!$G$%d*Settings!$F$%d*$D%d)' % (r, r, 15 + i, 15 + i, r), MONEY0)
    bk.calc(sc, r, 8, '=IF(B%d="","",SUM(E%d:G%d))' % (r, r, r), MONEY0)
    newf = '+'.join('$C%d*Settings!$G$%d*Settings!$F$%d*(1-Settings!$C$27)*((1-Settings!$C$26)*\'Rate Card\'!%s%d+Settings!$C$26*\'Rate Card\'!%s%d)' % (r, 15 + i, 15 + i, CL(3 + 3 * i), 7 + k, CL(4 + 3 * i), 7 + k) for i in range(3))
    bk.calc(sc, r, 9, '=IF(B%d="","",%s)' % (r, newf), MONEY0); bk.calc(sc, r, 10, '=IF(B%d="","",I%d-H%d)' % (r, r, r), MONEY0)
bk.label(sc, 13, 2, 'TOTAL'); bk.calc(sc, 13, 8, '=SUM(H6:H11)', MONEY0, bold=True); bk.calc(sc, 13, 9, '=SUM(I6:I11)', MONEY0, bold=True); bk.calc(sc, 13, 10, '=I13-H13', MONEY0, bold=True); bk.cf_neg(sc, 'J6:J13')
sc.cell(15, 2, 'Occupancy and demand are assumptions. The scenario does not know how your guests will react to prices.').font = Font(name=FONT, size=10, italic=True)
# expected
def hu(x): return math.floor(x + .5)
def rate(base, hk, mult, step=1): return hu((base + hk) * mult / step) * step
def wkend(w): return hu(w * 1.2)
exp = {}
mults = [1.0, .75, .6]; nights_s = [(D(2027, 9, 6) - D(2027, 6, 15)).days + 1, (D(2027, 6, 14) - D(2027, 4, 15)).days + 1, (D(2027, 10, 31) - D(2027, 9, 7)).days + 1]; occ = [.8, .5, .2]
tot_now = tot_new = 0
for k, (nm, n, base, hk, cur) in enumerate(TYPES):
    r = 7 + k; sr = 6 + k
    for i in range(3):
        wd = hu((base + hk) * mults[i]); we = hu(wd * 1.2) if False else hu((base + hk) * mults[i] * 1.2)
        # workbook: weekend = ROUND(weekday_cell*(1.2)) where weekday_cell is already rounded
        we = hu(wd * 1.2); wk7 = (5 * wd + 2 * we) * .9
        exp[('Rate Card', '%s%d' % (CL(3 + 3 * i), r))] = wd; exp[('Rate Card', '%s%d' % (CL(4 + 3 * i), r))] = we; exp[('Rate Card', '%s%d' % (CL(5 + 3 * i), r))] = wk7
    now = sum(n * nights_s[i] * occ[i] * cur for i in range(3)); new = sum(n * nights_s[i] * occ[i] * ((5 / 7) * hu((base + hk) * mults[i]) + (2 / 7) * hu(hu((base + hk) * mults[i]) * 1.2)) for i in range(3))
    exp[('Scenario', 'H%d' % sr)] = now; exp[('Scenario', 'I%d' % sr)] = new; tot_now += now; tot_new += new
exp[('Scenario', 'H13')] = tot_now; exp[('Scenario', 'I13')] = tot_new; exp[('Scenario', 'J13')] = tot_new - tot_now
exp[('Settings', 'G15')] = nights_s[0]; exp[('Settings', 'G16')] = nights_s[1]; exp[('Settings', 'G17')] = nights_s[2]
# holiday prices: July 4 (Sat 2027-07-03) in Peak (mult 1.0), tent
exp[('Rate Card', 'E19')] = 1.0; exp[('Rate Card', 'G19')] = hu(30 * 1.0 * 1.2 * 1.25); exp[('Rate Card', 'H19')] = hu(50 * 1.0 * 1.2 * 1.25); exp[('Rate Card', 'I19')] = hu(90 * 1.2 * 1.25)
exp[('Rate Card', 'E18')] = .75; exp[('Rate Card', 'G18')] = hu(30 * .75 * 1.2 * 1.25)
for (s, c), v in exp.items(): bk.check(s, c, round(v, 6), 0.001, 'hand-computed in Python: 10 sites, 3 seasons')
lock(bk); p = bk.save(OUT); meta.append({'id': bk.id, 'file': p, 'checks': bk.checks, 'na_ok': []})
json.dump(meta, open('meta.json', 'w'), indent=1, default=str); print('built', [m['id'] for m in meta])
