# Lane C 2026-12-05 build2: C07 Launch Runway Planner, C10 Game Dev Runway and Budget Planner. usage: python3 lanec2.py <outdir>  (run from tools/sheets/d20261205)
import sys, os, json, datetime, math
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); META = []
D = datetime.date; LAUNCH = D(2027, 4, 15); TODAY_T = D(2027, 1, 25)
TASKS = [  # phase, task, offset weeks, owner, status(sample)
 ('Foundation', 'Write the one-sentence pitch and 3 key selling points', -16, 'Me', 'Done'), ('Foundation', 'Decide launch date and platforms', -16, 'Me', 'Done'), ('Foundation', 'Pick target audience, 3 comparable games and their tags', -15, 'Me', 'Done'),
 ('Foundation', 'Set up business and payout details with the store', -14, 'Me', 'Done'), ('Foundation', 'Register a domain and set up a mailing list or Discord', -14, 'Me', 'Done'),
 ('Store page', 'Capsule art drafts (all required sizes)', -13, 'Artist', 'Done'), ('Store page', 'Write short and long descriptions', -13, 'Me', 'Done'), ('Store page', 'Capture first 5 screenshots', -13, 'Me', 'In progress'),
 ('Store page', 'Record and edit the trailer', -12, 'Me', 'In progress'), ('Store page', 'Submit store page for review', -12, 'Me', 'Not started'), ('Store page', 'Store page live: start collecting wishlists', -11, 'Me', 'Not started'), ('Store page', 'Add tags, genres and languages; check them against comparables', -11, 'Me', 'Not started'),
 ('Press kit', 'Build press kit page: fact sheet, logo, screenshots, trailer link', -12, 'Me', 'Not started'), ('Press kit', 'Write the launch announcement draft', -10, 'Me', 'Not started'), ('Press kit', 'Prepare key request process for press and creators', -9, 'Me', 'Not started'),
 ('Demo', 'Choose demo scope and cut line', -10, 'Me', 'Not started'), ('Demo', 'Demo build feature complete', -8, 'Me', 'Not started'), ('Demo', 'Demo playtest with 5 outside players', -7, 'Me', 'Not started'), ('Demo', 'Fix top demo issues; upload demo build', -6, 'Me', 'Not started'),
 ('Festival', 'Check festival dates and entry rules', -9, 'Me', 'Not started'), ('Festival', 'Demo live for festival', -6, 'Me', 'Not started'), ('Festival', 'Festival week: daily posts and Q&A', -5, 'Me', 'Not started'), ('Festival', 'Review festival results: wishlists, feedback', -4, 'Me', 'Not started'),
 ('Outreach', 'Build the press and creator list (use the Press list tab)', -9, 'Me', 'Not started'), ('Outreach', 'Send first wave of emails with press kit', -6, 'Me', 'Not started'), ('Outreach', 'Follow up with non-replies', -5, 'Me', 'Not started'), ('Outreach', 'Send review keys to confirmed contacts', -2, 'Me', 'Not started'), ('Outreach', 'Contact streamers and curators with demo link', -5, 'Me', 'Not started'),
 ('Community', 'Weekly dev update post', -8, 'Me', 'Not started'), ('Community', 'Wishlist call-to-action in every post', -8, 'Me', 'Not started'), ('Community', 'Reply to every comment and email within 48 hours', -4, 'Me', 'Not started'),
 ('Build and QA', 'Release candidate build', -4, 'Me', 'Not started'), ('Build and QA', 'Final bug triage: only blockers', -3, 'Me', 'Not started'), ('Build and QA', 'Submit build for store review', -3, 'Me', 'Not started'), ('Build and QA', 'Launch pricing and discount decided', -3, 'Me', 'Not started'),
 ('Launch week', 'Schedule launch announcement posts', -1, 'Me', 'Not started'), ('Launch week', 'Press embargo lifts / reviews expected', -1, 'Me', 'Not started'), ('Launch week', 'Press release button day: build set live', 0, 'Me', 'Not started'), ('Launch week', 'Launch day: monitor reviews, bugs and refunds', 0, 'Me', 'Not started'),
 ('Post launch', 'Hotfix any blocker within 48 hours', 1, 'Me', 'Not started'), ('Post launch', 'Thank-you post with first-week numbers you want to share', 1, 'Me', 'Not started'), ('Post launch', 'Review first-two-week sales vs your plan', 2, 'Me', 'Not started'), ('Post launch', 'Plan first update and discount', 3, 'Me', 'Not started')]
def c07(fixed):
    bk = Book('LaunchRunway' + ('_test' if fixed else ''), 'Launch Runway Planner', '#7048e8', 19, 'Enter your launch date. Get dated tasks for the 16 weeks before it.')
    bk.start('A 12-to-16-week pre-launch schedule for an indie game. Type your launch date and every task gets a due date. Mark each task Not started, In progress, Done or Skipped; the sheet flags what is overdue or due this week, shows a week-by-week timeline, and tracks your press and creator outreach with follow-up dates.',
      ['Settings: type your launch date. Optionally change the follow-up delay for outreach (days).', 'Tasks: change the offsets (weeks before launch; negative = before, 0 = launch week, positive = after), owners and status. Add your own tasks in the empty rows.',
       'Timeline: see how many tasks fall in each week and how many are still open. The week you are in is marked.', 'Press list: add each contact, the date you sent your email, and whether they replied. The follow-up date and status are calculated.'],
      ['The task list is a general starting point, not a guarantee of results. Timing advice (a store page about 12 weeks out, a press kit ready early) comes from public guides; adapt it to your game and platform rules.',
       'Settings has an As-of date. It is =TODAY() in the shipped file. The sample is built for a launch on 2027-04-15 as of 2027-01-25: type 2027-01-25 in the As-of cell to see the sample as designed.'])
    st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 34; st.column_dimensions['C'].width = 16; st.column_dimensions['D'].width = 60
    bk.banner(st, 'Settings', 'Yellow = your inputs.', 2)
    bk.label(st, 6, 2, 'Launch date', bold=False); bk.inp(st, 6, 3, LAUNCH, DATE); bk.label(st, 7, 2, 'As-of date', bold=False); bk.inp(st, 7, 3, TODAY_T if fixed else '=TODAY()', DATE)
    bk.label(st, 8, 2, 'Outreach follow-up after (days)', bold=False); bk.inp(st, 8, 3, 7, '0'); bk.label(st, 9, 2, 'Days to launch', bold=True); bk.calc(st, 9, 3, '=C6-C7', '0', bold=True)
    T0, T1 = 7, 86; TR = lambda c: 'Tasks!$%s$%d:$%s$%d' % (c, T0, c, T1)
    tk = bk.sheet('Tasks'); bk.banner(tk, 'Tasks', 'Offsets are weeks relative to launch (negative = before).', 1)
    rows = [[i + 1, ph, tx, off, ow, None, stt, None, None, None] for i, (ph, tx, off, ow, stt) in enumerate(TASKS)]
    AS = 'Settings!$C$7'
    F = {5: '=IF(D{r}="","",Settings!$C$6+7*D{r})', 7: '=IF(OR(C{r}="",G{r}="Done",G{r}="Skipped",F{r}=""),"",F{r}-%s)' % AS,
         8: '=IF(OR(C{r}="",G{r}="Done",G{r}="Skipped",F{r}=""),"",IF(F{r}<%s,"OVERDUE",IF(F{r}-%s<=7,"DUE THIS WEEK","")))' % (AS, AS)}
    bk.table(tk, 6, 1, ['#', 'Phase', 'Task', 'Offset (weeks)', 'Owner', 'Due date', 'Status', 'Days until due', 'Flag', 'Notes'], rows, widths=[5, 14, 56, 11, 11, 13, 13, 12, 16, 28], fmts={3: '+0;-0;0', 5: DATE, 7: '0'}, formulas=F, extra=(T1 - T0 + 1) - len(rows),
             validations={6: ['Not started', 'In progress', 'Done', 'Skipped']})
    for i in range(len(rows), T1 - T0 + 1): pass
    tk.conditional_formatting.add('I7:I86', FormulaRule(formula=['I7="OVERDUE"'], fill=fill('FEE2E2'), font=Font(color='B91C1C', bold=True))); tk.conditional_formatting.add('I7:I86', FormulaRule(formula=['I7="DUE THIS WEEK"'], fill=fill('FEF3C7'), font=Font(color='92400E', bold=True)))
    tl = bk.sheet('Timeline'); bk.banner(tl, 'Timeline', 'Week by week. Week 0 is launch week.', 1)
    kp = [('Tasks', '=COUNTA(%s)' % TR('C'), '0'), ('Done', '=COUNTIF(%s,"Done")' % TR('G'), '0'), ('OVERDUE', '=COUNTIF(%s,"OVERDUE")' % TR('I'), '0'), ('Due this week', '=COUNTIF(%s,"DUE THIS WEEK")' % TR('I'), '0'), ('Days to launch', '=Settings!C9', '0'), ('Press contacts replied', "=COUNTIF('Press list'!$H$7:$H$86,\"REPLIED\")", '0')]
    for i, (lab, fx, fmt) in enumerate(kp): bk.kpi(tl, 5 + 3 * (i // 3), 1 + 2 * (i % 3), lab, fx, fmt, span=2)
    bk.head(tl, 12, 1, ['Week (0 = launch)', 'Week starts', 'Tasks due', 'Done', 'Skipped', 'Open', 'Main phase', 'Now'], [14, 14, 11, 9, 9, 9, 18, 14])
    for k, off in enumerate(range(-16, 5)):
        r = 13 + k; bk.inp(tl, r, 1, off, '+0;-0;0')
        bk.calc(tl, r, 2, '=Settings!$C$6+7*A%d' % r, DATE); bk.calc(tl, r, 3, '=COUNTIFS(%s,A%d,%s,"<>")' % (TR('D'), r, TR('C')), '0'); bk.calc(tl, r, 4, '=COUNTIFS(%s,A%d,%s,"Done")' % (TR('D'), r, TR('G')), '0')
        bk.calc(tl, r, 5, '=COUNTIFS(%s,A%d,%s,"Skipped")' % (TR('D'), r, TR('G')), '0'); bk.calc(tl, r, 6, '=C%d-D%d-E%d' % (r, r, r), '0'); bk.calc(tl, r, 7, '=IFERROR(INDEX(%s,MATCH(A%d,%s,0))&"","")' % (TR('B'), r, TR('D')))
        bk.calc(tl, r, 8, '=IF(AND(%s>=B%d,%s<B%d+7),"<< this week","")' % (AS, r, AS, r))
    bk.bar(tl, 'J12', 'Tasks per week: done vs open', Reference(tl, min_col=1, min_row=13, max_row=33), [Reference(tl, min_col=4, min_row=12, max_row=33), Reference(tl, min_col=6, min_row=12, max_row=33)], w=17, h=9, stacked=True, colors=['10B981', 'F59E0B'])
    pr = bk.sheet('Press list'); bk.banner(pr, 'Press and creator list', 'Add each contact. Follow-up date and status are calculated.', 1)
    contacts = [('Alex Rivera', 'Indie Gaming Weekly', 'Press', 'alex@example.com', D(2027, 2, 15), 'Y'), ('Sam Okoro', 'PixelCast (YouTube)', 'YouTuber', 'sam@example.com', D(2027, 1, 20), 'N'), ('Jo Lindqvist', 'Co-op Corner', 'Streamer', 'jo@example.com', D(2027, 1, 22), 'N'), ('Priya Nair', 'Curator: Cozy Puzzlers', 'Curator', 'priya@example.com', None, None)]
    rows = [list(c) + [None, None] for c in contacts]
    bk.table(pr, 6, 1, ['Contact', 'Outlet', 'Type', 'Email or link', 'Date sent', 'Replied (Y/N)', 'Follow-up due', 'Status', 'Notes'], [r[:6] + [None, None, None] for r in rows], widths=[18, 26, 12, 26, 13, 12, 14, 14, 28], fmts={4: DATE, 6: DATE},
             formulas={6: '=IF(OR(A{r}="",E{r}="",F{r}="Y"),"",E{r}+Settings!$C$8)', 7: '=IF(A{r}="","",IF(E{r}="","TO SEND",IF(F{r}="Y","REPLIED",IF(G{r}<%s,"FOLLOW UP","WAITING"))))' % AS}, extra=76, validations={2: ['Press', 'YouTuber', 'Streamer', 'Curator', 'Other'], 5: ['Y', 'N']})
    pr.conditional_formatting.add('H7:H86', FormulaRule(formula=['H7="FOLLOW UP"'], fill=fill('FEE2E2'), font=Font(color='B91C1C', bold=True)))
    if fixed:
        due = lambda off: LAUNCH + datetime.timedelta(days=7 * off)
        stat = lambda t: t[4]; overdue = sum(1 for t in TASKS if t[4] not in ('Done', 'Skipped') and due(t[2]) < TODAY_T)
        soon = sum(1 for t in TASKS if t[4] not in ('Done', 'Skipped') and due(t[2]) >= TODAY_T and (due(t[2]) - TODAY_T).days <= 7)
        bk.check('Tasks', 'F7', due(-16)); bk.check('Tasks', 'F%d' % (7 + 42), due(0)); bk.check('Settings', 'C9', (LAUNCH - TODAY_T).days)
        bk.check('Timeline', 'A6', len(TASKS)); bk.check('Timeline', 'C6', sum(1 for t in TASKS if t[4] == 'Done')); bk.check('Timeline', 'E6', overdue); bk.check('Timeline', 'A9', soon); bk.check('Timeline', 'C9', (LAUNCH - TODAY_T).days)
        wk = lambda off: [t for t in TASKS if t[2] == off]
        bk.check('Timeline', 'C13', len(wk(-16))); bk.check('Timeline', 'D13', sum(1 for t in wk(-16) if t[4] == 'Done')); bk.check('Timeline', 'C14', len(wk(-15)))
        bk.check('Timeline', 'C%d' % (13 + 16 + 0), len(wk(0))); bk.check('Timeline', 'F%d' % (13 + 4), len(wk(-12)) - sum(1 for t in wk(-12) if t[4] in ('Done', 'Skipped')))
        # week of 2027-01-25: launch-84 = 2027-01-21 (offset -12) starts Jan 21, +7 -> Jan 28: today is inside week -12
        bk.check('Timeline', 'H%d' % (13 + 4), '<< this week'); bk.check('Timeline', 'G%d' % (13 + 4), 'Store page')
        # press: Alex replied; Sam sent 01-20 +7 = 01-27 >= today -> WAITING; Jo sent 01-22 +7=01-29 WAITING; Priya TO SEND
        bk.check('Press list', 'H7', 'REPLIED'); bk.check('Press list', 'H8', 'WAITING'); bk.check('Press list', 'G8', D(2027, 1, 27)); bk.check('Press list', 'H10', 'TO SEND'); bk.check('Timeline', 'K6', 1) if False else None
        bk.check('Timeline', 'E9', 1)
    bk.checks = [(a, b, (e - D(1899, 12, 30)).days if isinstance(e, D) else e, t, n) for (a, b, e, t, n) in bk.checks]
    p = bk.save(OUT); META.append(dict(id=bk.id, file=p, checks=bk.checks, na_ok=[])); return bk

# ================= C10 Game Dev Runway and Budget Planner =================
def c10():
    bk = Book('GameDevRunway', 'Game Dev Runway and Budget Planner', '#1c7ed6', 22, 'How many months can you keep building before the money runs out?')
    bk.start('A runway planner for an indie game developer. Enter your savings, your monthly costs (living, tools, contractors, marketing) with start and end months, and optional other income. Then enter units, price and the platform, refund and tax percentages for three launch scenarios. The workbook shows the cash balance month by month under each scenario and how many months of runway you have.',
      ['Inputs: savings, other monthly income, the month you plan to launch, how many months launch income arrives over, and the scenario numbers (units, price, discount, platform share, refunds, tax).', 'Monthly burn: one line per cost with monthly amount, start month and end month (month 1 is your first month; leave the end blank to run to the end of the plan).',
       'Income scenarios: read the net income after platform cut, refunds and tax for low, median and high units.', 'Runway tab: 36-month balance under each scenario with a chart and the runway in months.'],
      ['Every number in the sample is made up. The units are placeholders for you to replace: launch results vary enormously and many games earn little. The three scenarios are for planning, not predictions.',
       'Platform share and tax percentages are placeholders: check your current store agreement and your own tax situation. This is a planning tool, not tax or financial advice.',
       'Net income arrives as an even payment over the number of months you set, starting the month after launch.'])
    ip = bk.sheet('Inputs'); ip.column_dimensions['A'].width = 3; ip.column_dimensions['B'].width = 46; ip.column_dimensions['C'].width = 14; ip.column_dimensions['D'].width = 14; ip.column_dimensions['E'].width = 14; ip.column_dimensions['F'].width = 40
    bk.banner(ip, 'Inputs', 'Yellow = you type. Amounts in your own currency.', 2)
    def row(r, lab, v, fmt, note=''):
        bk.label(ip, r, 2, lab, bold=False); bk.inp(ip, r, 3, v, fmt)
        if note: ip.cell(r, 6, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
    row(6, 'Savings available now', 24000, MONEY0); row(7, 'Other income per month (job, contracting, partner)', 800, MONEY0); row(8, 'Starting month (first day)', D(2027, 1, 1), DATE)
    row(9, 'Launch month (month number, 1 = first month)', 14, '0', 'Income starts the month after this one.'); row(10, 'Months over which launch income arrives', 3, '0'); row(11, 'Contingency added to all costs', 0.10, '0%', 'A buffer on top of the burn lines.')
    bk.label(ip, 13, 2, 'LAUNCH SCENARIOS', color=bk.accent, size=12)
    for j, h in enumerate(['Low', 'Median', 'High']): bk.head(ip, 14, 3 + j, [h], None)
    rowsS = [('Units sold (in the period)', [600, 3000, 12000], '#,##0'), ('Price per unit', [14.99, 14.99, 14.99], MONEY), ('Average discount / regional pricing %', [0.20, 0.20, 0.20], '0%'), ('Platform share %', [0.30, 0.30, 0.30], '0%'), ('Refund % of units', [0.08, 0.08, 0.08], '0%'), ('Tax % you set aside on income after platform share', [0.25, 0.25, 0.25], '0%')]
    for i, (lab, vals, fmt) in enumerate(rowsS):
        r = 15 + i; bk.label(ip, r, 2, lab, bold=False)
        for j, v in enumerate(vals): bk.inp(ip, r, 3 + j, v, fmt)
    ip.cell(21, 2, 'Sample units are placeholders, not forecasts. Platform share and tax are placeholders: check your own terms.').font = Font(name=FONT, size=9, italic=True, color='B91C1C')
    bb = bk.sheet('Monthly burn'); bk.banner(bb, 'Monthly burn', 'One line per cost. Start and end are month numbers (1 = first month).', 1)
    lines = [('Living costs', 2100, 1, None), ('Software and tool subscriptions', 160, 1, None), ('Artist contractor', 900, 2, 10), ('Audio / music contractor', 450, 8, 13), ('Marketing: ads and trailer polish', 600, 11, 14), ('Store fees, legal and accounting', 120, 1, None), ('Conventions / demo events', 400, 12, 13)]
    bk.table(bb, 6, 1, ['Cost line', 'Per month', 'Start month', 'End month (blank = to the end)', 'Months active in plan', 'Total in plan'], [list(l) + [None, None] for l in lines], widths=[34, 13, 12, 18, 16, 14], fmts={1: MONEY0, 2: '0', 3: '0', 4: '0', 5: MONEY0},
             formulas={4: '=IF(A{r}="","",MAX(0,MIN(IF(D{r}="",36,D{r}),36)-C{r}+1))', 5: '=IF(A{r}="","",B{r}*E{r})'}, extra=10, freeze=False)
    inc = bk.sheet('Income scenarios'); bk.banner(inc, 'Net launch income', 'From units to money you keep.', 2); inc.column_dimensions['A'].width = 3; inc.column_dimensions['B'].width = 44
    for c in 'CDE': inc.column_dimensions[c].width = 16
    for j, h in enumerate(['Low', 'Median', 'High']): bk.head(inc, 5, 3 + j, [h], None)
    L = [('Units', lambda c: '=Inputs!%s15' % c, '#,##0'), ('Gross sales', lambda c: '=Inputs!%s15*Inputs!%s16*(1-Inputs!%s17)' % (c, c, c), MONEY0), ('Refunds', lambda c: '=-%s7*Inputs!%s19' % (CL(ord(c) - 64), c), MONEY0),
         ('After refunds', lambda c: '=%s7+%s8' % (CL(ord(c) - 64), CL(ord(c) - 64)), MONEY0), ('Platform share', lambda c: '=-%s9*Inputs!%s18' % (CL(ord(c) - 64), c), MONEY0), ('After platform share', lambda c: '=%s9+%s10' % (CL(ord(c) - 64), CL(ord(c) - 64)), MONEY0),
         ('Tax set aside', lambda c: '=-%s11*Inputs!%s20' % (CL(ord(c) - 64), c), MONEY0), ('NET INCOME YOU KEEP', lambda c: '=%s11+%s12' % (CL(ord(c) - 64), CL(ord(c) - 64)), MONEY0), ('Net per unit sold', lambda c: '=IF(%s6=0,0,%s13/%s6)' % ((CL(ord(c) - 64),) * 3), MONEY),
         ('Per month for the payout period', lambda c: '=%s13/Inputs!$C$10' % CL(ord(c) - 64), MONEY0)]
    for i, (lab, fx, fmt) in enumerate(L):
        r = 6 + i; bk.label(inc, r, 2, lab, bold=lab.startswith('NET'))
        for j, c in enumerate('CDE'): bk.calc(inc, r, 3 + j, fx(chr(65 + 2 + j)), fmt, bold=lab.startswith('NET'))
    rw = bk.sheet('Runway'); bk.banner(rw, 'Runway', 'Cash balance by month under each scenario. Balance below 0 = money has run out.', 1)
    bk.head(rw, 6, 1, ['Month #', 'Month', 'Burn (with contingency)', 'Other income', 'Launch income: low', 'Launch income: median', 'Launch income: high', 'Balance: low', 'Balance: median', 'Balance: high', 'Out? low', 'Out? median', 'Out? high'], [9, 12, 14, 12, 14, 14, 14, 14, 14, 14, 8, 8, 8])
    BR = lambda c: "'Monthly burn'!$%s$7:$%s$22" % (c, c)
    for m in range(1, 37):
        r = 6 + m; bk.calc(rw, r, 1, m, '0'); bk.calc(rw, r, 2, '=EDATE(Inputs!$C$8,A%d-1)' % r, 'mmm yy')
        bk.calc(rw, r, 3, '=SUMPRODUCT((%s<=A%d)*((%s="")+(%s>=A%d)>0)*%s)*(1+Inputs!$C$11)' % (BR('C'), r, BR('D'), BR('D'), r, BR('B')), MONEY0); bk.calc(rw, r, 4, '=Inputs!$C$7', MONEY0)
        for j, c in enumerate('CDE'): bk.calc(rw, r, 5 + j, "=IF(AND(A%d>Inputs!$C$9,A%d<=Inputs!$C$9+Inputs!$C$10),'Income scenarios'!%s$13/Inputs!$C$10,0)" % (r, r, c), MONEY0)
        for j in range(3):
            prev = 'Inputs!$C$6' if m == 1 else '%s%d' % (CL(8 + j), r - 1)
            bk.calc(rw, r, 8 + j, '=%s+D%d+%s%d-C%d' % (prev, r, CL(5 + j), r, r), MONEY0); bk.calc(rw, r, 11 + j, '=IF(%s%d<0,1,0)' % (CL(8 + j), r), '0')
    bk.cf_neg(rw, 'H7:J42')
    bk.label(rw, 4, 1, 'Runway (months before the balance goes below 0):', bold=True, size=10)
    for j, nm in enumerate(['Low', 'Median', 'High']):
        bk.label(rw, 3, 8 + j, nm, bold=True, size=10); bk.calc(rw, 4, 8 + j, '=IFERROR(MATCH(1,%s7:%s42,0)-1,"36+")' % (CL(11 + j), CL(11 + j)), '0', bold=True)
    bk.line(rw, 'O6', 'Cash balance by month', Reference(rw, min_col=2, min_row=7, max_row=42), [Reference(rw, min_col=8 + j, min_row=6, max_row=42) for j in range(3)], w=18, h=9)
    # ---- checks
    inc_ = lambda u, pr, dsc, sh, rf, tx: u * pr * (1 - dsc) * (1 - rf) * (1 - sh) * (1 - tx)
    nets = [inc_(600, 14.99, .2, .3, .08, .25), inc_(3000, 14.99, .2, .3, .08, .25), inc_(12000, 14.99, .2, .3, .08, .25)]
    for j, c in enumerate('CDE'): bk.check('Income scenarios', '%s13' % c, nets[j]); bk.check('Income scenarios', '%s15' % c, nets[j] / 3)
    bk.check('Income scenarios', 'C7', 600 * 14.99 * .8)
    def burn(m): return sum(a for (n, a, s, e) in lines if s <= m and (e is None or e >= m)) * 1.10
    bal = [24000.0] * 3; run = [None] * 3; B = []
    for m in range(1, 37):
        for j in range(3):
            inc_m = nets[j] / 3 if (14 < m <= 17) else 0
            bal[j] = bal[j] + 800 + inc_m - burn(m)
            if run[j] is None and bal[j] < 0: run[j] = m - 1
        B.append(list(bal))
    for m in (1, 12, 20, 36):
        r = 6 + m; bk.check('Runway', 'C%d' % r, burn(m)); 
        for j in range(3): bk.check('Runway', '%s%d' % (CL(8 + j), r), B[m - 1][j])
    for j in range(3): bk.check('Runway', '%s4' % CL(8 + j), run[j] if run[j] is not None else '36+')
    bk.check('Monthly burn', 'E9', 9); bk.check('Monthly burn', 'F9', 900 * 9); bk.check('Monthly burn', 'E7', 36)
    p = bk.save(OUT); META.append(dict(id='GameDevRunway', file=p, checks=bk.checks, na_ok=[]))
c07(True); c07(False); c10()
json.dump(META, open('meta_lanec2.json', 'w')); print('built', [m['id'] for m in META])
