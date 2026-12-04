# Lane C 2026-12-05 build1: C03 BuildLog. usage: python3 lanec1.py <outdir>
import sys, os, json, datetime, random
sys.path.insert(0, '..')
from xl import *
from openpyxl.chart import Reference
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date; META = []; rnd = random.Random(1205)
bk = Book('BuildLog', 'BuildLog', '#0c8599', 22, 'Quoted vs actual hours, effective hourly rate and scope-creep flags per project.')
bk.start('Log your fixed-price no-code projects and every hour you spend on them. BuildLog shows, per project, actual hours against the hours you quoted, your effective hourly rate, how many hours went on change requests and meetings, and flags projects that are over budget, drifting in scope or paying below your target rate.',
  ['Settings tab: set your target hourly rate and the flag thresholds (over-budget %, change-request share of hours).',
   'Projects tab: one row per project (yellow): id, client, project, platform, the price you quoted, deposit received, the hours you quoted and status.',
   'TimeLog tab: one row per work session (yellow): date, project id, hours, category (build, change, meeting, support) and a note.',
   'Read the grey columns on Projects (actual hours, overrun %, effective rate, change-request share, flag) and the Dashboard for totals and a chart.',
   'Delete the sample rows (select the yellow cells and press Delete) before entering your own.'],
  ['Effective hourly rate = project price / actual hours. Overrun % = actual hours / quoted hours - 1. Change-request share = hours logged as "change" / actual hours.',
   'Log change-request hours under the category "change" so scope creep shows up. If the contract lets you bill changes separately, add them to the quote on the Projects tab.',
   'Sample projects, clients and numbers are made up. This is a tracking template: it is not accounting or legal advice.'])
st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 46; st.column_dimensions['C'].width = 16; st.column_dimensions['E'].width = 22
bk.banner(st, 'Settings', 'Yellow = your inputs.', 2)
bk.label(st, 6, 2, 'Target effective hourly rate ($)', bold=False); bk.inp(st, 6, 3, 75, MONEY)
bk.label(st, 7, 2, 'Flag OVER BUDGET above this overrun %', bold=False); bk.inp(st, 7, 3, 0.20, PCT)
bk.label(st, 8, 2, 'Flag SCOPE CREEP above this change-request share of hours', bold=False); bk.inp(st, 8, 3, 0.25, PCT)
TGT, OVR, CRP = 'Settings!$C$6', 'Settings!$C$7', 'Settings!$C$8'
plats = ['Bubble', 'Webflow', 'Airtable', 'Zapier / Make', 'FlutterFlow', 'Softr', 'Other']
cats = ['build', 'change', 'meeting', 'support']
bk.label(st, 10, 2, 'PLATFORMS', color=bk.accent, size=12); bk.label(st, 10, 5, 'TIME CATEGORIES (fixed)', color=bk.accent, size=12)
for i, p in enumerate(plats + [''] * 3): bk.inp(st, 11 + i, 2, p or None)
for i, c in enumerate(cats): bk.calc(st, 11 + i, 5, c)
PL, CT = 'Settings!$B$11:$B$20', 'Settings!$E$11:$E$14'
proj = [['P01', 'Harbor Dental (example)', 'Patient intake portal', 'Bubble', 6500, 3250, 90, 'Done', D(2026, 8, 3)], ['P02', 'Greenleaf Studio (example)', 'Marketing site + CMS', 'Webflow', 3200, 1600, 45, 'Done', D(2026, 8, 20)],
        ['P03', 'Northline Logistics (example)', 'Dispatch dashboard', 'Airtable', 2400, 1200, 40, 'In progress', D(2026, 9, 14)], ['P04', 'Kite & Co (example)', 'Order sync automations', 'Zapier / Make', 1500, 750, 20, 'Done', D(2026, 9, 28)],
        ['P05', 'Brightpath Tutors (example)', 'Booking marketplace MVP', 'Bubble', 9800, 4900, 140, 'In progress', D(2026, 10, 12)], ['P06', 'Oakridge HOA (example)', 'Member portal', 'Softr', 2800, 1400, 35, 'In progress', D(2026, 11, 2)]]
# time log: design per-project hours
plan = {'P01': [('build', 62), ('change', 21), ('meeting', 14), ('support', 6)], 'P02': [('build', 30), ('change', 5), ('meeting', 6)], 'P03': [('build', 26), ('change', 8), ('meeting', 5)],
        'P04': [('build', 14), ('change', 7), ('meeting', 3), ('support', 4)], 'P05': [('build', 95), ('change', 41), ('meeting', 22)], 'P06': [('build', 21), ('change', 3), ('meeting', 4)]}
log = []
for pid, cl in plan.items():
    pr = [p for p in proj if p[0] == pid][0]; d0 = pr[8]
    for cat, hrs in cl:
        left = hrs; k = 0
        while left > 0:
            h = min(left, rnd.choice([2.5, 3, 4, 5, 6])); left -= h; k += 1
            log.append([d0 + datetime.timedelta(days=len(log) % 40 + k), pid, h, cat, {'build': 'Build and test', 'change': 'Client change request', 'meeting': 'Call with client', 'support': 'Post-launch fix'}[cat]])
log.sort(key=lambda r: (r[0], r[1]))
pj = bk.sheet('Projects'); bk.banner(pj, 'Projects', 'One row per project. Yellow = you type. Grey = calculated.', 1)
TL = lambda c: 'TimeLog!$%s$6:$%s$505' % (c, c)
hd = ['Project ID', 'Client', 'Project', 'Platform', 'Quote ($)', 'Deposit received ($)', 'Quoted hours', 'Status', 'Start date', 'Actual hours', 'Build hrs', 'Change-request hrs', 'Meeting hrs', 'Support hrs', 'Overrun vs quote', 'Effective $ / hour', 'Quoted $ / hour', 'Change-request share', 'Flag']
F = {9: '=IF(A{r}="","",SUMIFS(%s,%s,A{r}))' % (TL('C'), TL('B')), 10: '=IF(A{r}="","",SUMIFS(%s,%s,A{r},%s,"build"))' % (TL('C'), TL('B'), TL('D')), 11: '=IF(A{r}="","",SUMIFS(%s,%s,A{r},%s,"change"))' % (TL('C'), TL('B'), TL('D')),
     12: '=IF(A{r}="","",SUMIFS(%s,%s,A{r},%s,"meeting"))' % (TL('C'), TL('B'), TL('D')), 13: '=IF(A{r}="","",SUMIFS(%s,%s,A{r},%s,"support"))' % (TL('C'), TL('B'), TL('D')),
     14: '=IF(OR(A{r}="",G{r}="",G{r}=0),"",J{r}/G{r}-1)', 15: '=IF(OR(A{r}="",J{r}=0,NOT(ISNUMBER(J{r}))),"",E{r}/J{r})', 16: '=IF(OR(A{r}="",G{r}="",G{r}=0),"",E{r}/G{r})', 17: '=IF(OR(A{r}="",J{r}=0),"",L{r}/J{r})',
     18: '=IF(A{r}="","",IF(AND(ISNUMBER(O{r}),O{r}>%s,ISNUMBER(R{r}),R{r}>%s),"OVER BUDGET + SCOPE CREEP",IF(AND(ISNUMBER(O{r}),O{r}>%s),"OVER BUDGET",IF(AND(ISNUMBER(R{r}),R{r}>%s),"SCOPE CREEP",IF(AND(ISNUMBER(P{r}),P{r}<%s),"BELOW TARGET RATE","")))))' % (OVR, CRP, OVR, CRP, TGT)}
fm = {4: MONEY, 5: MONEY, 6: '0.0', 8: 'yyyy-mm-dd', 9: '0.0', 10: '0.0', 11: '0.0', 12: '0.0', 13: '0.0', 14: PCT, 15: MONEY, 16: MONEY, 17: PCT}
bk.table(pj, 5, 1, hd, proj, [9, 26, 26, 14, 11, 12, 10, 12, 12, 10, 9, 11, 9, 9, 11, 11, 11, 11, 28], fm, F, extra=60 - len(proj), validations={3: PL, 7: ['Quoted', 'In progress', 'Done', 'On hold']})
pj.row_dimensions[5].height = 44
bk.cf_formula(pj, 'A6:S65', 'LEFT($S6,4)="OVER"'); bk.cf_formula(pj, 'A6:S65', '$S6="SCOPE CREEP"', color='FEF3C7', font='92400E'); bk.cf_formula(pj, 'A6:S65', '$S6="BELOW TARGET RATE"', color='FFEDD5', font='9A3412')
tl = bk.sheet('TimeLog'); bk.banner(tl, 'TimeLog', 'One row per work session (yellow).', 1)
bk.table(tl, 5, 1, ['Date', 'Project ID', 'Hours', 'Category', 'Note', 'Project (lookup)'], log, [12, 11, 8, 12, 34, 30], {0: 'yyyy-mm-dd', 2: '0.0'},
         {5: '=IF(B{r}="","",IFERROR(INDEX(Projects!$C$6:$C$65,MATCH(B{r},Projects!$A$6:$A$65,0)),"UNKNOWN PROJECT ID"))'}, extra=500 - len(log), validations={1: 'Projects!$A$6:$A$65', 3: CT})
bk.cf_formula(tl, 'A6:F505', '$F6="UNKNOWN PROJECT ID"')
db = bk.sheet('Dashboard', tab='F59E0B'); bk.banner(db, 'Dashboard', 'All projects at a glance.', 2); db.column_dimensions['A'].width = 3
for c in 'BCDEFGHIJ': db.column_dimensions[c].width = 16
PR = lambda c: 'Projects!$%s$6:$%s$65' % (c, c)
kp = [('Projects', 'COUNTA(%s)' % PR('A'), INT), ('Total quoted ($)', 'SUM(%s)' % PR('E'), MONEY0), ('Hours logged', 'SUM(%s)' % PR('J'), '0.0'), ('Blended effective $ / hour', 'IFERROR(SUM(%s)/SUM(%s),0)' % (PR('E'), PR('J')), MONEY),
      ('Hours on change requests', 'SUM(%s)' % PR('L'), '0.0'), ('Change-request share of all hours', 'IFERROR(SUM(%s)/SUM(%s),0)' % (PR('L'), PR('J')), PCT), ('Projects flagged', 'COUNTIF(%s,"?*")-COUNTIF(%s,"")' % (PR('S'), PR('S')) if False else 'SUMPRODUCT(--(LEN(%s)>0))' % PR('S'), INT), ('Unbilled-looking hours (change + meeting)', 'SUM(%s)+SUM(%s)' % (PR('L'), PR('M')), '0.0')]
for i, (lab, fx, fmt) in enumerate(kp): bk.kpi(db, 5 + 3 * (i // 4), 2 + 2 * (i % 4), lab, '=' + fx, fmt, span=2)
ch = BarChart(); ch.type = 'col'; ch.title = 'Effective $ per hour by project'; ch.style = 10; ch.width, ch.height = 20, 8
ch.add_data(Reference(pj, min_col=16, min_row=5, max_row=20), titles_from_data=True); ch.set_categories(Reference(pj, min_col=1, min_row=6, max_row=20)); ch.legend = None
ch.series[0].graphicalProperties.solidFill = bk.accent; db.add_chart(ch, 'B12')
# checks
act = {p[0]: sum(l[2] for l in log if l[1] == p[0]) for p in proj}; chg = {p[0]: sum(l[2] for l in log if l[1] == p[0] and l[3] == 'change') for p in proj}
for i, p in enumerate(proj):
    r = 6 + i; pid = p[0]; bk.check('Projects', 'J%d' % r, act[pid]); bk.check('Projects', 'L%d' % r, chg[pid]); bk.check('Projects', 'O%d' % r, act[pid] / p[6] - 1, 0.001); bk.check('Projects', 'P%d' % r, p[4] / act[pid], 0.001); bk.check('Projects', 'R%d' % r, chg[pid] / act[pid], 0.001)
    over = act[pid] / p[6] - 1 > 0.20; cr = chg[pid] / act[pid] > 0.25; rate = p[4] / act[pid]
    flag = 'OVER BUDGET + SCOPE CREEP' if over and cr else 'OVER BUDGET' if over else 'SCOPE CREEP' if cr else 'BELOW TARGET RATE' if rate < 75 else ''
    if flag: bk.check('Projects', 'S%d' % r, flag)
tot = sum(act.values()); bk.check('Dashboard', 'B6', len(proj)); bk.check('Dashboard', 'D6', sum(p[4] for p in proj)); bk.check('Dashboard', 'F6', tot); bk.check('Dashboard', 'H6', sum(p[4] for p in proj) / tot, 0.001)
bk.check('Dashboard', 'B9', sum(chg.values())); bk.check('Dashboard', 'D9', sum(chg.values()) / tot, 0.001)
nfl = sum(1 for p in proj if (act[p[0]] / p[6] - 1 > 0.20) or (chg[p[0]] / act[p[0]] > 0.25) or (p[4] / act[p[0]] < 75)); bk.check('Dashboard', 'F9', nfl)
bk.check('Dashboard', 'H9', sum(chg.values()) + sum(l[2] for l in log if l[3] == 'meeting'))
p = bk.save(OUT); META.append(dict(id='BuildLog', file=p, checks=bk.checks, na_ok=[]))
json.dump(META, open('meta.json', 'w')); print('built', len(log), 'log rows', {k: round(act[k] / [p for p in proj if p[0] == k][0][6] - 1, 2) for k in act})
