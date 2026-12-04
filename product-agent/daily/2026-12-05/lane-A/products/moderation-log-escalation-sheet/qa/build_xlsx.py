"""Builds Moderation-Log-and-Escalation-Sheet.xlsx with the shared sheets framework (tools/sheets/xl.py).  Run: python3 build_xlsx.py"""
import os, sys, json, datetime as dtm
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '../../../../../../tools/sheets')))
from xl import *

OUT = os.path.abspath(os.path.join(HERE, '..'))
FILE = os.path.join(OUT, 'Moderation-Log-and-Escalation-Sheet.xlsx')
b = Book('moderation-log', 'Moderation Log and Escalation Sheet', '#334155', 19,
         'Log every incident, keep decisions consistent with your own action ladder, flag repeat offenders and see the hours moderation takes')
b.start('A log for community moderators and community managers (a team of 1 to 5). Write your community rules and an action ladder for each (for example note, warn, mute, remove). Log each incident with the member, the rule, the channel, a link or screenshot reference, the action you took, who handled it, the minutes it took, whether it was escalated and the outcome. The sheet shows how many times each member has been involved, what your own ladder suggests as the next step, whether the action you took differs from it, which members are repeat offenders, which rules are hit most often, how much moderator time it takes each month and how often you escalate.',
        ['On the Settings sheet list your moderators and the actions you use, set the first month for the monthly summary and the two thresholds (repeat and review-for-escalation).',
         'On the Rules sheet write each rule and its action ladder: what you do the first, second, third and fourth time a member breaks that rule.',
         'On the Incidents sheet add one line per incident IN DATE ORDER (oldest first). The grey columns show the member\'s earlier incidents under that rule, the action your ladder suggests, whether your action matches, the member\'s total incidents and a repeat flag.',
         'Read the Members sheet (one line per member with incident count, minutes, last incident and status) and the Summary sheet (totals, incidents and hours per month, most-hit rules, minutes per moderator, escalation rate and the repeat-offender list).'],
        ['Sample members, rules and incidents are fictional (handles are made up). The thresholds and the ladder are examples: set your own. No vendor figures or targets are used.',
         'Suggested action = the step of the rule\'s ladder that matches how many incidents this member already has under that rule (the 1st incident gets step 1, and the 4th or later gets step 4). It is a consistency aid, not a rule: moderators can and should use judgement, and the "Differs from ladder" flag just makes the difference visible.',
         'Keep incidents in date order: the ladder counts earlier lines. Member handles must be typed the same way each time.',
         'Moderation logs can contain personal information. Store this file safely, keep to your community\'s privacy rules and delete old entries you no longer need. This is a record-keeping tool, not legal advice.'])

NI, NM, NRULE = 200, 100, 15
I0, I1 = 6, 6 + NI - 1
M0, M1 = 6, 6 + NM - 1
def IR(c): return 'Incidents!$%s$%d:$%s$%d' % (c, I0, c, I1)
def MR(c): return 'Members!$%s$%d:$%s$%d' % (c, M0, c, M1)

# ---------------- Settings
ST = b.sheet('Settings', '6B7280'); b.banner(ST, 'Settings', 'Yellow cells are yours. The sample values are examples', 2)
ST.column_dimensions['A'].width = 3; ST.column_dimensions['B'].width = 48; ST.column_dimensions['C'].width = 16; ST.column_dimensions['D'].width = 60
def srow(r, lab, v, fmt, note=''):
    b.label(ST, r, 2, lab, bold=False); b.inp(ST, r, 3, v, fmt); ST.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
srow(5, 'First month of the monthly summary', dtm.date(2026, 9, 1), DATE, 'The summary shows 12 months from this date')
srow(6, 'Repeat threshold (incidents per member)', 3, '0', 'A member at or above this is flagged Repeat')
srow(7, 'Review-for-escalation threshold (incidents)', 4, '0', 'A member at or above this is flagged Review for escalation')
b.label(ST, 9, 2, 'Moderators (up to 6)', size=12, color=b.accent)
MODS = ['Mod A', 'Mod B', 'Mod C']
for k in range(6): b.inp(ST, 10 + k, 2, MODS[k] if k < len(MODS) else None)
b.label(ST, 17, 2, 'Actions you use (up to 7)', size=12, color=b.accent)
ACTS = ['Note', 'Warn', 'Mute', 'Remove', 'Ban']
for k in range(7): b.inp(ST, 18 + k, 2, ACTS[k] if k < len(ACTS) else None)

# ---------------- Rules
RL = b.sheet('Rules'); b.banner(RL, 'Rules and action ladder', 'What you do the 1st, 2nd, 3rd and 4th (or later) time a member breaks each rule', 1)
RULES = [['R1', 'No harassment or personal attacks', 'Note', 'Warn', 'Mute', 'Remove'], ['R2', 'No spam or self-promotion', 'Note', 'Warn', 'Mute', 'Remove'], ['R3', 'Stay on topic', 'Note', 'Note', 'Warn', 'Mute'],
         ['R4', 'No sharing of private information', 'Warn', 'Remove', 'Ban', 'Ban'], ['R5', 'Use the right channel', 'Note', 'Note', 'Warn', 'Mute']]
r0, r1 = b.table(RL, 5, 1, ['Rule ID', 'Rule', '1st incident', '2nd incident', '3rd incident', '4th or later'], RULES, [10, 44, 14, 14, 14, 14], None, None, extra=NRULE - len(RULES),
                 validations={2: '=Settings!$B$18:$B$24', 3: '=Settings!$B$18:$B$24', 4: '=Settings!$B$18:$B$24', 5: '=Settings!$B$18:$B$24'})
assert (r0, r1) == (6, 20)
RL.row_dimensions[5].height = 30

# ---------------- Incidents
def d(m, dd): return dtm.date(2026, m, dd)
INC = [  # date, handle, rule, channel, ref, action, mod, minutes, escalated, notes
    [d(9, 3), '@river_01', 'R3', '#general', 'ref-001', 'Note', 'Mod A', 5, 'N', 'Reminded about the topic'], [d(9, 5), '@sparkfox', 'R2', '#general', 'ref-002', 'Note', 'Mod B', 8, 'N', 'Link removed'],
    [d(9, 9), '@river_01', 'R3', '#general', 'ref-003', 'Note', 'Mod A', 4, 'N', ''], [d(9, 12), '@pine_88', 'R1', '#chat', 'ref-004', 'Note', 'Mod C', 15, 'N', ''],
    [d(9, 15), '@sparkfox', 'R2', '#promo', 'ref-005', 'Warn', 'Mod B', 10, 'N', ''], [d(9, 18), '@pine_88', 'R1', '#chat', 'ref-006', 'Warn', 'Mod A', 25, 'Y', 'Discussed in the mod channel'],
    [d(9, 22), '@oak_tree', 'R5', '#help', 'ref-007', 'Note', 'Mod C', 3, 'N', ''], [d(9, 27), '@lumen', 'R4', '#general', 'ref-008', 'Warn', 'Mod B', 20, 'Y', 'Post deleted'],
    [d(10, 2), '@river_01', 'R3', '#general', 'ref-009', 'Warn', 'Mod A', 6, 'N', ''], [d(10, 4), '@sparkfox', 'R2', '#promo', 'ref-010', 'Mute', 'Mod B', 12, 'N', '24 hour mute'],
    [d(10, 7), '@quill', 'R1', '#chat', 'ref-011', 'Note', 'Mod C', 14, 'N', ''], [d(10, 8), '@quill', 'R1', '#chat', 'ref-012', 'Mute', 'Mod C', 30, 'Y', 'Escalated: second incident in a day'],
    [d(10, 11), '@oak_tree', 'R5', '#help', 'ref-013', 'Note', 'Mod A', 4, 'N', ''], [d(10, 14), '@pine_88', 'R1', '#chat', 'ref-014', 'Mute', 'Mod B', 35, 'Y', ''],
    [d(10, 19), '@delta', 'R2', '#promo', 'ref-015', 'Note', 'Mod C', 6, 'N', ''], [d(10, 23), '@lumen', 'R4', '#dm-reports', 'ref-016', 'Remove', 'Mod B', 40, 'Y', 'Removed after a report'],
    [d(10, 29), '@sparkfox', 'R2', '#promo', 'ref-017', 'Remove', 'Mod A', 18, 'N', ''], [d(11, 2), '@maple', 'R3', '#general', 'ref-018', 'Note', 'Mod C', 3, 'N', ''],
    [d(11, 5), '@pine_88', 'R1', '#chat', 'ref-019', 'Remove', 'Mod A', 45, 'Y', ''], [d(11, 9), '@delta', 'R2', '#promo', 'ref-020', 'Note', 'Mod B', 5, 'N', 'Gave a second chance'],
    [d(11, 12), '@river_01', 'R3', '#off-topic', 'ref-021', 'Mute', 'Mod A', 10, 'N', ''], [d(11, 16), '@maple', 'R3', '#general', 'ref-022', 'Note', 'Mod C', 4, 'N', ''],
    [d(11, 20), '@echo', 'R5', '#help', 'ref-023', 'Note', 'Mod B', 2, 'N', ''], [d(11, 24), '@quill', 'R1', '#chat', 'ref-024', 'Warn', 'Mod C', 22, 'N', ''], [d(11, 28), '@oak_tree', 'R5', '#help', 'ref-025', 'Warn', 'Mod A', 7, 'N', '']]
HD = ['Date', 'Member handle', 'Rule ID', 'Platform / channel', 'Link or screenshot ref', 'Action taken', 'Moderator', 'Minutes spent', 'Escalated (Y/N)', 'Outcome notes',
      'Earlier incidents, same member and rule', 'Action your ladder suggests', 'Consistency', 'Member total incidents', 'Member flag', 'Month', 'New member #']
f = {10: '=IF(OR(A{r}="",B{r}="",C{r}=""),"",COUNTIFS(B$6:B{r},B{r},C$6:C{r},C{r})-1)',
     11: '=IF(K{r}="","",IFERROR(IF(INDEX(Rules!$C$6:$F$20,MATCH(C{r},Rules!$A$6:$A$20,0),MIN(4,K{r}+1))="","",INDEX(Rules!$C$6:$F$20,MATCH(C{r},Rules!$A$6:$A$20,0),MIN(4,K{r}+1))),""))',
     12: '=IF(OR(F{r}="",L{r}=""),"",IF(F{r}=L{r},"Matches ladder","Differs from ladder"))', 13: '=IF(B{r}="","",COUNTIF($B$6:$B$205,B{r}))',
     14: '=IF(N{r}="","",IF(N{r}>=Settings!$C$7,"Review for escalation",IF(N{r}>=Settings!$C$6,"Repeat","")))', 15: '=IF(ISNUMBER(A{r}),DATE(YEAR(A{r}),MONTH(A{r}),1),"")',
     16: '=IF(B{r}="","",IF(COUNTIF(B$6:B{r},B{r})=1,MAX(Q$5:Q%s)+1,""))'}
IN = b.sheet('Incidents'); b.banner(IN, 'Incidents', 'One line per incident, oldest first. Yellow = you type, grey = fills itself', 1)
# the member-number formula refers to the cell above, so write it per row after the table is built
i0, i1 = b.table(IN, 5, 1, HD, INC, [14, 16, 8, 16, 18, 12, 11, 9, 10, 32, 14, 14, 18, 11, 20, 11, 9], {0: DATE, 7: '0', 15: 'mmm yyyy'},
                 {k: v for k, v in f.items() if k != 16}, extra=NI - len(INC), validations={2: '=Rules!$A$6:$A$20', 5: '=Settings!$B$18:$B$24', 6: '=Settings!$B$10:$B$15', 8: ['Y', 'N']})
assert (i0, i1) == (I0, I1)
for r in range(I0, I1 + 1):
    c = IN.cell(r, 17, '=IF(B%d="","",IF(COUNTIF(B$6:B%d,B%d)=1,MAX(Q$5:Q%d)+1,""))' % (r, r, r, r - 1)); c.fill = fill('F3F4F6'); c.border = BOX; c.font = Font(name=FONT, size=10)
IN.row_dimensions[5].height = 66; IN.freeze_panes = 'C6'
IN.conditional_formatting.add('M6:M205', FormulaRule(formula=['$M6="Differs from ladder"'], fill=fill('FEF3C7'), font=Font(color='B45309', bold=True)))
IN.conditional_formatting.add('O6:O205', FormulaRule(formula=['$O6="Review for escalation"'], fill=fill('FEE2E2'), font=Font(color='B91C1C', bold=True)))
IN.conditional_formatting.add('O6:O205', FormulaRule(formula=['$O6="Repeat"'], fill=fill('FEF3C7'), font=Font(color='B45309', bold=True)))

# ---------------- Members
MB = b.sheet('Members'); b.banner(MB, 'Members', 'One line per member who appears in the log (fills itself)', 1)
mf = {0: '=IFERROR(INDEX(%s,MATCH(ROW()-5,%s,0)),"")' % (IR('B'), IR('Q')), 1: '=IF(A{r}="","",COUNTIF(%s,A{r}))' % IR('B'), 2: '=IF(A{r}="","",SUMIFS(%s,%s,A{r}))' % (IR('H'), IR('B')),
      3: '=IF(A{r}="","",COUNTIFS(%s,A{r},%s,"Y"))' % (IR('B'), IR('I')), 4: '=IF(A{r}="","",SUMPRODUCT(MAX((%s=A{r})*%s)))' % (IR('B'), IR('A')),
      5: '=IF(A{r}="","",IF(B{r}>=Settings!$C$7,"Review for escalation",IF(B{r}>=Settings!$C$6,"Repeat","")))', 6: '=IF(OR(A{r}="",F{r}=""),"",B{r}+(1000-ROW())/100000)'}
m0, m1 = b.table(MB, 5, 1, ['Member handle', 'Incidents', 'Minutes spent', 'Escalated', 'Last incident', 'Status', 'Sort key (helper)'], [], [20, 11, 12, 11, 14, 22, 14], {1: '0', 2: '0', 3: '0', 4: DATE, 6: '0.00000'}, mf, extra=NM)
assert (m0, m1) == (M0, M1)
MB.freeze_panes = 'B6'
MB.conditional_formatting.add('F6:F105', FormulaRule(formula=['$F6="Review for escalation"'], fill=fill('FEE2E2'), font=Font(color='B91C1C', bold=True)))
MB.conditional_formatting.add('F6:F105', FormulaRule(formula=['$F6="Repeat"'], fill=fill('FEF3C7'), font=Font(color='B45309', bold=True)))

# ---------------- Summary
SM = b.sheet('Summary'); b.banner(SM, 'Summary', 'Updates from the Incidents, Rules and Members sheets', 1)
SM.column_dimensions['A'].width = 44
tot = [(5, 'Incidents logged', '=COUNT(%s)' % IR('A'), '0'), (6, 'Total moderation minutes', '=SUM(%s)' % IR('H'), '#,##0'), (7, 'Total moderation hours', '=B6/60', '0.0'),
       (8, 'Average minutes per incident', '=IF(B5>0,B6/B5,"")', '0.0'), (9, 'Escalated incidents', '=COUNTIF(%s,"Y")' % IR('I'), '0'), (10, 'Escalation rate', '=IF(B5>0,B9/B5,"")', PCT),
       (11, 'Members with incidents', '=MAX(%s)' % IR('Q'), '0'), (12, 'Members at or above the repeat threshold', '=COUNTIF(%s,"?*")' % MR('F'), '0'), (13, 'Actions that differ from your ladder', '=COUNTIF(%s,"Differs from ladder")' % IR('M'), '0')]
for r, lab, fm, fmt in tot:
    b.label(SM, r, 1, lab, bold=False); b.calc(SM, r, 2, fm, fmt, bold=r in (5, 7))
b.label(SM, 15, 1, 'Incidents and moderation time per month', size=12, color=b.accent)
b.head(SM, 16, 1, ['Month', 'Incidents', 'Minutes', 'Escalated'], [44, 12, 12, 12])
for k in range(12):
    r = 17 + k
    b.calc(SM, r, 1, '=EDATE(Settings!$C$5,%d)' % k, 'mmm yyyy'); b.calc(SM, r, 2, '=COUNTIFS(%s,">="&A%d,%s,"<"&EDATE(A%d,1))' % (IR('A'), r, IR('A'), r), '0')
    b.calc(SM, r, 3, '=SUMIFS(%s,%s,">="&A%d,%s,"<"&EDATE(A%d,1))' % (IR('H'), IR('A'), r, IR('A'), r), '0'); b.calc(SM, r, 4, '=COUNTIFS(%s,">="&A%d,%s,"<"&EDATE(A%d,1),%s,"Y")' % (IR('A'), r, IR('A'), r, IR('I')), '0')
b.label(SM, 31, 1, 'Rules: how often each is hit', size=12, color=b.accent)
b.head(SM, 32, 1, ['Rule', 'Rule text', 'Incidents', 'Minutes', 'Rank'], [44, 34, 12, 12, 8])
for k in range(NRULE):
    r = 33 + k; rr = 6 + k
    b.calc(SM, r, 1, '=IF(Rules!A%d="","",Rules!A%d)' % (rr, rr), None); b.calc(SM, r, 2, '=IF(A%d="","",Rules!B%d)' % (r, rr), None)
    b.calc(SM, r, 3, '=IF(A%d="","",COUNTIF(%s,A%d))' % (r, IR('C'), r), '0'); b.calc(SM, r, 4, '=IF(A%d="","",SUMIFS(%s,%s,A%d))' % (r, IR('H'), IR('C'), r), '0')
    b.calc(SM, r, 5, '=IF(A%d="","",IF(C%d=0,"",RANK(C%d,$C$33:$C$47,0)+COUNTIF(C$32:C%d,C%d)))' % (r, r, r, r - 1, r), '0')
b.label(SM, 49, 1, 'Top 5 rules by incidents', size=12, color=b.accent)
b.head(SM, 50, 1, ['Rank', 'Rule', 'Rule text', 'Incidents'], None)
for k in range(5):
    r = 51 + k; b.calc(SM, r, 1, k + 1, '0')
    b.calc(SM, r, 2, '=IFERROR(INDEX($A$33:$A$47,MATCH(A%d,$E$33:$E$47,0)),"")' % r, None); b.calc(SM, r, 3, '=IFERROR(INDEX($B$33:$B$47,MATCH(A%d,$E$33:$E$47,0)),"")' % r, None); b.calc(SM, r, 4, '=IFERROR(INDEX($C$33:$C$47,MATCH(A%d,$E$33:$E$47,0)),"")' % r, '0')
b.label(SM, 58, 1, 'Moderator workload', size=12, color=b.accent)
b.head(SM, 59, 1, ['Moderator', 'Incidents', 'Minutes', 'Average minutes', 'Escalated'], None)
for k in range(6):
    r = 60 + k; b.calc(SM, r, 1, '=IF(Settings!B%d="","",Settings!B%d)' % (10 + k, 10 + k), None)
    b.calc(SM, r, 2, '=IF(A%d="","",COUNTIF(%s,A%d))' % (r, IR('G'), r), '0'); b.calc(SM, r, 3, '=IF(A%d="","",SUMIFS(%s,%s,A%d))' % (r, IR('H'), IR('G'), r), '0')
    b.calc(SM, r, 4, '=IF(A%d="","",IF(B%d>0,C%d/B%d,""))' % (r, r, r, r), '0.0'); b.calc(SM, r, 5, '=IF(A%d="","",COUNTIFS(%s,A%d,%s,"Y"))' % (r, IR('G'), r, IR('I')), '0')
b.label(SM, 68, 1, 'Repeat offenders (most incidents first)', size=12, color=b.accent)
b.head(SM, 69, 1, ['Member handle', 'Incidents', 'Last incident', 'Status'], None)
for k in range(15):
    r = 70 + k; key = 'LARGE(%s,%d)' % (MR('G'), k + 1)
    b.calc(SM, r, 1, '=IFERROR(INDEX(%s,MATCH(%s,%s,0)),"")' % (MR('A'), key, MR('G')), None); b.calc(SM, r, 2, '=IFERROR(INDEX(%s,MATCH(%s,%s,0)),"")' % (MR('B'), key, MR('G')), '0')
    b.calc(SM, r, 3, '=IFERROR(INDEX(%s,MATCH(%s,%s,0)),"")' % (MR('E'), key, MR('G')), DATE); b.calc(SM, r, 4, '=IFERROR(INDEX(%s,MATCH(%s,%s,0)),"")' % (MR('F'), key, MR('G')), None)

# ---------------- independent expected values (plain Python)
LAD = {x[0]: x[2:] for x in RULES}
def monday(x): return x
checks = []; cnt = {}; per_member = {}
def serial(x): return (x - dtm.date(1899, 12, 30)).days
rows = []
for i, (dt, h, rule, ch, ref, act, mod, mins, esc, notes) in enumerate(INC):
    r = 6 + i; key = (h, rule); prior = cnt.get(key, 0); cnt[key] = prior + 1; sug = LAD[rule][min(4, prior + 1) - 1]
    per_member[h] = per_member.get(h, 0) + 1
    rows.append(dict(r=r, dt=dt, h=h, rule=rule, act=act, mod=mod, mins=mins, esc=esc, prior=prior, sug=sug))
newidx = {}
for x in rows:
    if x['h'] not in newidx: newidx[x['h']] = len(newidx) + 1
for x in rows:
    r = x['r']; tot_h = per_member[x['h']]; flag = 'Review for escalation' if tot_h >= 4 else ('Repeat' if tot_h >= 3 else '')
    checks += [('Incidents', 'K%d' % r, x['prior'], 0, 'prior'), ('Incidents', 'L%d' % r, x['sug'], 0, 'suggested'), ('Incidents', 'M%d' % r, 'Matches ladder' if x['act'] == x['sug'] else 'Differs from ladder', 0, 'consistency'),
               ('Incidents', 'N%d' % r, tot_h, 0, 'member total'), ('Incidents', 'O%d' % r, flag, 0, 'flag'), ('Incidents', 'P%d' % r, serial(dtm.date(x['dt'].year, x['dt'].month, 1)), 0, 'month')]
    if newidx[x['h']] and [y for y in rows if y['h'] == x['h']][0] is x: checks.append(('Incidents', 'Q%d' % r, newidx[x['h']], 0, 'member idx'))
handles = list(newidx)
for k, h in enumerate(handles):
    r = 6 + k; mine = [x for x in rows if x['h'] == h]; n = len(mine); flag = 'Review for escalation' if n >= 4 else ('Repeat' if n >= 3 else '')
    checks += [('Members', 'A%d' % r, h, 0, 'handle'), ('Members', 'B%d' % r, n, 0, 'count'), ('Members', 'C%d' % r, sum(x['mins'] for x in mine), 0, 'minutes'), ('Members', 'D%d' % r, sum(x['esc'] == 'Y' for x in mine), 0, 'escalated'),
               ('Members', 'E%d' % r, serial(max(x['dt'] for x in mine)), 0, 'last'), ('Members', 'F%d' % r, flag, 0, 'status')]
N = len(rows); tm = sum(x['mins'] for x in rows); ne = sum(x['esc'] == 'Y' for x in rows)
checks += [('Summary', 'B5', N, 0, 'n'), ('Summary', 'B6', tm, 0, 'minutes'), ('Summary', 'B7', tm / 60, 1e-12, 'hours'), ('Summary', 'B8', tm / N, 1e-12, 'avg'), ('Summary', 'B9', ne, 0, 'escalated'), ('Summary', 'B10', ne / N, 1e-12, 'esc rate'),
           ('Summary', 'B11', len(handles), 0, 'members'), ('Summary', 'B12', sum(1 for h in handles if per_member[h] >= 3), 0, 'repeat members'), ('Summary', 'B13', sum(1 for x in rows if x['act'] != x['sug']), 0, 'differs')]
for k in range(12):
    ms = dtm.date(2026 + (8 + k) // 12, (8 + k) % 12 + 1, 1); me = dtm.date(2026 + (9 + k) // 12, (9 + k) % 12 + 1, 1); sel = [x for x in rows if ms <= x['dt'] < me]; r = 17 + k
    checks += [('Summary', 'A%d' % r, serial(ms), 0, 'month'), ('Summary', 'B%d' % r, len(sel), 0, 'inc'), ('Summary', 'C%d' % r, sum(x['mins'] for x in sel), 0, 'min'), ('Summary', 'D%d' % r, sum(x['esc'] == 'Y' for x in sel), 0, 'esc')]
rcount = {rid: sum(1 for x in rows if x['rule'] == rid) for rid in LAD}; order = sorted(LAD, key=lambda rid: (-rcount[rid], list(LAD).index(rid)))
for k, rid in enumerate(LAD):
    r = 33 + k; checks += [('Summary', 'C%d' % r, rcount[rid], 0, 'rule count'), ('Summary', 'D%d' % r, sum(x['mins'] for x in rows if x['rule'] == rid), 0, 'rule min'), ('Summary', 'E%d' % r, order.index(rid) + 1, 0, 'rank')]
for k in range(5):
    r = 51 + k
    if k < len(order): checks += [('Summary', 'B%d' % r, order[k], 0, 'top rule'), ('Summary', 'D%d' % r, rcount[order[k]], 0, 'top count')]
for k, mname in enumerate(MODS):
    r = 60 + k; mine = [x for x in rows if x['mod'] == mname]
    checks += [('Summary', 'B%d' % r, len(mine), 0, 'mod n'), ('Summary', 'C%d' % r, sum(x['mins'] for x in mine), 0, 'mod min'), ('Summary', 'D%d' % r, sum(x['mins'] for x in mine) / len(mine), 1e-12, 'mod avg'), ('Summary', 'E%d' % r, sum(x['esc'] == 'Y' for x in mine), 0, 'mod esc')]
flagged = sorted([h for h in handles if per_member[h] >= 3], key=lambda h: (-per_member[h], handles.index(h)))
for k, h in enumerate(flagged):
    r = 70 + k; checks += [('Summary', 'A%d' % r, h, 0, 'offender'), ('Summary', 'B%d' % r, per_member[h], 0, 'offender n'), ('Summary', 'D%d' % r, 'Review for escalation' if per_member[h] >= 4 else 'Repeat', 0, 'offender status')]
for ws in b.wb.worksheets:
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
b.wb.active = 5
b.wb.save(FILE)
json.dump({'file': FILE, 'checks': checks, 'flagged': flagged, 'order': order}, open(os.path.join(HERE, 'checks.json'), 'w'), indent=1)
print('built', FILE, len(checks), 'checks; incidents', N, 'minutes', tm, 'members', len(handles), 'flagged', flagged, 'top rules', order[:3])
