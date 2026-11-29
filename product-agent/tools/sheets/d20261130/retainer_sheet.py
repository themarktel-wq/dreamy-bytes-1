# Retainer Hours Tracker. usage: python3 retainer_sheet.py <outdir>
import sys, os, subprocess, shutil, math, datetime
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = datetime.date
# client: name, fee, included hours, rule, cap, overage rate, opening carried hours
CLIENTS = [('Northwind Studio', 1500, 20, 'Roll over', 10, 85, 4), ('Bluebird Cafe', 800, 10, 'None', None, 80, 0), ('Harbor Legal Co', 2400, 30, 'Roll over', None, 95, 0), ('Pixel Forge', 1200, 15, 'None', None, 90, 0), ('Maple Dental', 600, 8, 'Roll over', 4, 75, 2)]
LOG = [(D(2026, 9, 3), 'Northwind Studio', 'Homepage updates', 6), (D(2026, 9, 10), 'Northwind Studio', 'Blog setup', 8.5), (D(2026, 9, 21), 'Bluebird Cafe', 'Menu redesign', 7), (D(2026, 9, 5), 'Harbor Legal Co', 'Newsletter', 12), (D(2026, 9, 19), 'Harbor Legal Co', 'SEO audit', 15.5),
       (D(2026, 9, 8), 'Pixel Forge', 'Landing page', 16), (D(2026, 9, 17), 'Maple Dental', 'Photos', 5), (D(2026, 10, 2), 'Northwind Studio', 'Landing page', 14), (D(2026, 10, 15), 'Northwind Studio', 'Analytics setup', 9), (D(2026, 10, 7), 'Bluebird Cafe', 'Email campaign', 12.5),
       (D(2026, 10, 9), 'Harbor Legal Co', 'Content calendar', 20), (D(2026, 10, 24), 'Harbor Legal Co', 'Ads review', 6), (D(2026, 10, 12), 'Pixel Forge', 'Revisions', 11), (D(2026, 10, 28), 'Maple Dental', 'Site fixes', 9), (D(2026, 11, 4), 'Northwind Studio', 'Quarterly report', 13), (D(2026, 11, 18), 'Northwind Studio', 'Revisions', 8),
       (D(2026, 11, 6), 'Bluebird Cafe', 'Photo shoot admin', 4), (D(2026, 11, 12), 'Harbor Legal Co', 'Case study', 18), (D(2026, 11, 26), 'Harbor Legal Co', 'Webinar support', 11), (D(2026, 11, 14), 'Pixel Forge', 'New feature', 17), (D(2026, 11, 20), 'Maple Dental', 'Booking page', 6.5)]
DEF = dict(start=D(2026, 9, 1), cl=CLIENTS, log=LOG, t=(0.75, 0.90, 1.00), sel=None)
def keys(start): 
    y, m = start.year, start.month; out = []
    for k in range(12): out.append('%04d-%02d' % (y + (m - 1 + k) // 12, (m - 1 + k) % 12 + 1))
    return out
def model(v):
    ks = keys(v['start']); res = []
    for name, fee, inc, rule, cap, rate, opening in v['cl']:
        used = [sum(h for (d, c, t, h) in v['log'] if c == name and d.strftime('%Y-%m') == k) for k in ks]
        cin = []; avail = []; rem = []
        for i in range(12):
            if i == 0: ci = opening if rule == 'Roll over' else 0
            else: ci = min(cap if cap is not None else 1e9, max(0, rem[i - 1])) if rule == 'Roll over' else 0
            cin.append(ci); av = inc + ci; avail.append(av); rem.append(av - used[i])
        over = [max(0, used[i] - avail[i]) for i in range(12)]; bill = [o * rate for o in over]; pct = [used[i] / avail[i] if avail[i] > 0 else 0 for i in range(12)]
        eff = [(fee + bill[i]) / used[i] if used[i] > 0 else 0 for i in range(12)]
        res.append(dict(name=name, fee=fee, used=used, cin=cin, avail=avail, rem=rem, over=over, bill=bill, pct=pct, eff=eff))
    return dict(keys=ks, clients=res)
def build(v, name, sel):
    bk = Book('retainer', 'Retainer Hours Tracker', '#364fc7', 24, 'Hours included vs used, rollover and overage per client')
    bk.start('Tracks the hours each retainer client has included, used, rolled over and gone over, month by month, and works out overage billing, usage percentage, alerts at the thresholds you set, and the effective hourly rate you really earn from each retainer.',
             ['Clients tab: list each client with the monthly retainer fee, included hours, the rollover rule (None or Roll over), a rollover cap, the overage rate per hour and any hours already carried in at the start.', 'Time Log tab: log every work session with date, client, task and hours (the client name must match the Clients tab).', 'Monthly tab: see used, carried-in, available, remaining, overage hours and billing, usage % and effective hourly rate for 12 months from the start month on the Month View tab.', 'Month View tab: pick a month to see each client\'s status and alerts at your thresholds (default 75%, 90%, 100%).'],
             ['Rollover: when a client\'s rule is "Roll over", unused hours move to the next month up to the cap you set (leave the cap blank for no cap). With "None" unused hours expire each month.', 'Overage hours = hours used beyond the hours available that month; overage billing = overage hours x the client\'s overage rate.', 'Effective hourly rate = (retainer fee + overage billing) / hours used. Starting data is an EXAMPLE agency.'])
    cl = bk.sheet('Clients'); bk.banner(cl, 'Clients', 'Yellow = you type. Up to 10 clients.', 1)
    rows = [[c[0], c[1], c[2], c[3], c[4], c[5], c[6]] for c in v['cl']]
    bk.table(cl, 5, 1, ['Client', 'Monthly retainer fee', 'Included hours per month', 'Rollover rule', 'Rollover cap (hours, blank = none)', 'Overage rate per hour', 'Hours already carried in at start'], rows, [26, 16, 16, 14, 18, 16, 18], {1: MONEY0, 2: NUM, 4: NUM, 5: MONEY, 6: NUM}, {}, extra=10 - len(rows), validations={3: ['None', 'Roll over']})
    cl.row_dimensions[5].height = 48
    lg = bk.sheet('Time Log'); bk.banner(lg, 'Time log', 'One row per work session. Client names must match the Clients tab.', 1)
    bk.table(lg, 5, 1, ['Date', 'Client', 'Task', 'Hours', 'Month'], [[a, b, c, d] for (a, b, c, d) in v['log']], [14, 26, 34, 10, 12], {0: 'yyyy-mm-dd', 3: NUM}, {4: '=IF(A{r}="","",TEXT(A{r},"yyyy-mm"))'}, extra=300 - len(v['log']), validations={1: 'Clients!$A$6:$A$15'})
    mv = bk.sheet('Month View'); mv.column_dimensions['A'].width = 3; mv.column_dimensions['B'].width = 52; mv.column_dimensions['C'].width = 16; bk.banner(mv, 'Month view and alerts', 'Pick a month. Alerts use your thresholds.', 2)
    bk.label(mv, 5, 2, 'Start month of the 12-month window (first of the month)', bold=False); bk.inp(mv, 5, 3, v['start'], 'yyyy-mm-dd'); bk.label(mv, 6, 2, 'Month to view', bold=True); bk.inp(mv, 6, 3, sel)
    dvm = DataValidation(type='list', formula1='Monthly!$B$4:$M$4', allow_blank=False); mv.add_data_validation(dvm); dvm.add('C6')
    for i, (lab, tv) in enumerate(zip(['Alert 1 at usage of', 'Alert 2 at usage of', 'Alert 3 at usage of'], v['t'])): bk.label(mv, 7 + i, 2, lab, bold=False); bk.inp(mv, 7 + i, 3, tv, PCT)
    bk.label(mv, 10, 2, 'Month number in the window', bold=False); bk.calc(mv, 10, 3, '=IFERROR(MATCH(C6,Monthly!B4:M4,0),0)', INT)
    heads = ['Client', 'Retainer fee', 'Hours used', 'Hours available', 'Hours remaining', 'Usage %', 'Alert', 'Overage hours', 'Overage billing', 'Effective hourly rate']
    bk.head(mv, 12, 2, heads, [52, 16, 12, 14, 14, 10, 20, 12, 14, 16])
    mo = bk.sheet('Monthly'); mo.column_dimensions['A'].width = 28; bk.banner(mo, 'Monthly detail', 'Calculated from Clients and Time Log.', 1)
    mo.cell(4, 1, 'Month').font = Font(name=FONT, bold=True)
    for k in range(12): c = mo.cell(4, 2 + k, '=TEXT(EDATE(\'Month View\'!$C$5,%d),"yyyy-mm")' % k); c.font = Font(name=FONT, bold=True, color='FFFFFF'); c.fill = fill(bk.accent); c.alignment = Alignment(horizontal='center'); c.border = BOX; mo.column_dimensions[CL(2 + k)].width = 10
    mo.column_dimensions['N'].width = 12
    names = ['Hours used', 'Carried in (hours)', 'Hours available', 'Hours remaining', 'Overage hours', 'Overage billing', 'Usage %', 'Effective hourly rate']; starts = [6 + 13 * b for b in range(8)]; B = {n: s for n, s in zip(names, starts)}
    def hdr(b):
        r = B[names[b]]; t = mo.cell(r, 1, names[b].upper()); t.font = Font(name=FONT, bold=True, color=bk.accent, size=11)
        for k in range(12): c = mo.cell(r, 2 + k, '=%s$4' % CL(2 + k)); c.font = Font(name=FONT, size=9, color='6B7280'); c.alignment = Alignment(horizontal='center')
    for b in range(8): hdr(b)
    fm = {'Hours used': NUM, 'Carried in (hours)': NUM, 'Hours available': NUM, 'Hours remaining': NUM, 'Overage hours': NUM, 'Overage billing': MONEY0, 'Usage %': PCT, 'Effective hourly rate': MONEY}
    for i in range(10):
        r_cl = 6 + i
        for b, nm in enumerate(names):
            r = B[nm] + 1 + i; a = mo.cell(r, 1, '=IF(Clients!$A%d="","",Clients!$A%d)' % (r_cl, r_cl)); a.font = Font(name=FONT, size=10); a.border = BOX; a.fill = fill('F3F4F6')
            for k in range(12):
                c = CL(2 + k); p = CL(1 + k); ru = B['Hours used'] + 1 + i; rc = B['Carried in (hours)'] + 1 + i; ra = B['Hours available'] + 1 + i; rr = B['Hours remaining'] + 1 + i; ro = B['Overage hours'] + 1 + i; rb = B['Overage billing'] + 1 + i
                if nm == 'Hours used': f = "=IF($A%d=\"\",0,SUMIFS('Time Log'!$D$6:$D$305,'Time Log'!$B$6:$B$305,$A%d,'Time Log'!$E$6:$E$305,%s$4))" % (ru, ru, c)
                elif nm == 'Carried in (hours)': f = ('=IF($A%d="",0,IF(Clients!$D%d="Roll over",N(Clients!$G%d),0))' % (rc, r_cl, r_cl)) if k == 0 else ('=IF($A%d="",0,IF(Clients!$D%d="Roll over",MIN(IF(Clients!$E%d="",1000000000,Clients!$E%d),MAX(0,%s%d)),0))' % (rc, r_cl, r_cl, r_cl, p, rr))
                elif nm == 'Hours available': f = '=IF($A%d="",0,N(Clients!$C%d)+%s%d)' % (ra, r_cl, c, rc)
                elif nm == 'Hours remaining': f = '=%s%d-%s%d' % (c, ra, c, ru)
                elif nm == 'Overage hours': f = '=MAX(0,%s%d-%s%d)' % (c, ru, c, ra)
                elif nm == 'Overage billing': f = '=%s%d*N(Clients!$F%d)' % (c, ro, r_cl)
                elif nm == 'Usage %': f = '=IF(%s%d>0,%s%d/%s%d,0)' % (c, ra, c, ru, c, ra)
                else: f = '=IF(%s%d>0,(N(Clients!$B%d)+%s%d)/%s%d,0)' % (c, ru, r_cl, c, rb, c, ru)
                x = mo.cell(r, 2 + k, f); x.number_format = fm[nm]; x.font = Font(name=FONT, size=10); x.border = BOX; x.fill = fill('F3F4F6')
            if nm in ('Hours used', 'Overage hours', 'Overage billing'): y = mo.cell(r, 14, '=SUM(B%d:M%d)' % (r, r)); y.number_format = fm[nm]; y.font = Font(name=FONT, size=10, bold=True); y.border = BOX; y.fill = fill('E5E7EB')
    mo.cell(5, 14, 'Year').font = Font(name=FONT, bold=True); mo.freeze_panes = 'B5'
    # Month view rows
    S = 'Monthly!'; idx = "'Month View'!$C$10"
    for i in range(10):
        r = 13 + i; mrow = lambda nm: B[nm] + 1 + i
        def pick(nm): return 'IF(%s=0,0,INDEX(Monthly!$B$%d:$M$%d,1,%s))' % (idx, mrow(nm), mrow(nm), idx)
        vals = [('=IF(Clients!$A%d="","",Clients!$A%d)' % (6 + i, 6 + i), None), ('=IF(B%d="","",N(Clients!$B%d))' % (r, 6 + i), MONEY0), ('=IF(B%d="","",%s)' % (r, pick('Hours used')), NUM), ('=IF(B%d="","",%s)' % (r, pick('Hours available')), NUM), ('=IF(B%d="","",%s)' % (r, pick('Hours remaining')), NUM),
                ('=IF(B%d="","",%s)' % (r, pick('Usage %')), PCT), ('=IF(B%d="","",IF(E%d<=0,"No hours included",IF(G%d>=$C$9,"At or over "&TEXT($C$9,"0%%"),IF(G%d>=$C$8,"Over "&TEXT($C$8,"0%%"),IF(G%d>=$C$7,"Over "&TEXT($C$7,"0%%"),"OK")))))' % (r, r, r, r, r), None),
                ('=IF(B%d="","",%s)' % (r, pick('Overage hours')), NUM), ('=IF(B%d="","",%s)' % (r, pick('Overage billing')), MONEY0), ('=IF(B%d="","",%s)' % (r, pick('Effective hourly rate')), MONEY)]
        for j, (f, nf) in enumerate(vals):
            x = mv.cell(r, 2 + j, f); x.font = Font(name=FONT, size=10); x.border = BOX; x.fill = fill('F3F4F6')
            if nf: x.number_format = nf
    bk.label(mv, 24, 2, 'TOTALS FOR THE MONTH', color='364FC7', size=11)
    tot = [(25, 'Retainer fees', '=SUM(C13:C22)', MONEY0), (26, 'Overage billing', '=SUM(J13:J22)', MONEY0), (27, 'Revenue for the month', '=C25+C26', MONEY0), (28, 'Hours used', '=SUM(D13:D22)', NUM), (29, 'Average effective hourly rate', '=IF(C28>0,C27/C28,0)', MONEY)]
    for r, lab, f, nf in tot: bk.label(mv, r, 2, lab, bold=(r in (27, 29))); bk.calc(mv, r, 3, f, nf, bold=(r in (27, 29)))
    bk.cf_formula(mv, 'H13:H22', 'LEFT($H13,2)="At"'); mv.conditional_formatting.add('H13:H22', FormulaRule(formula=['LEFT($H13,4)="Over"'], fill=fill('FEF3C7'), font=Font(color='92400E', bold=True)))
    p = bk.save(OUT); fn = os.path.join(OUT, name); os.replace(p, fn); return fn
def verify(fn, v, sel):
    d = os.path.join(OUT, 'recalc_' + os.path.basename(fn)[:-5]); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    subprocess.run(['soffice', '--headless', '--calc', '--convert-to', 'xlsx', '--outdir', d, fn], capture_output=True, timeout=180)
    from openpyxl import load_workbook
    wb = load_workbook(os.path.join(d, os.path.basename(fn)), data_only=True); wf = load_workbook(fn); errs = []; nform = 0
    for ws in wb.worksheets:
        for row in wf[ws.title].iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith('='):
                    nform += 1; val = ws[c.coordinate].value
                    if isinstance(val, str) and val.startswith('#'): errs.append((ws.title, c.coordinate, val))
    m = model(v); mo = wb['Monthly']; mv = wb['Month View']; bad = []
    names = ['used', 'cin', 'avail', 'rem', 'over', 'bill', 'pct', 'eff']
    for k in range(12):
        if mo.cell(4, 2 + k).value != m['keys'][k]: bad.append(('key', k, mo.cell(4, 2 + k).value, m['keys'][k]))
    for i, cm in enumerate(m['clients']):
        for b, nm in enumerate(names):
            r = 6 + 13 * b + 1 + i
            for k in range(12):
                got = mo.cell(r, 2 + k).value
                if got is None or abs(got - cm[nm][k]) > 0.0005 + 1e-6 * abs(cm[nm][k]): bad.append((cm['name'], nm, m['keys'][k], got, cm[nm][k]))
    # blank client rows are zero
    for i in range(len(m['clients']), 10):
        for b in range(8):
            for k in range(12):
                got = mo.cell(6 + 13 * b + 1 + i, 2 + k).value
                if got not in (0, None, ''): bad.append(('blank row', i, b, k, got))
    # month view
    k = m['keys'].index(sel) if sel in m['keys'] else -1; t1, t2, t3 = v['t']
    for i, cm in enumerate(m['clients']):
        r = 13 + i; g = lambda col: mv.cell(r, col).value
        if k < 0: continue
        exp = [cm['fee'], cm['used'][k], cm['avail'][k], cm['rem'][k], cm['pct'][k], None, cm['over'][k], cm['bill'][k], cm['eff'][k]]
        for j, e in enumerate(exp):
            if e is None: continue
            got = g(3 + j)
            if got is None or abs(got - e) > 0.0005 + 1e-6 * abs(e): bad.append(('view', cm['name'], j, got, e))
        p = cm['pct'][k]; av = cm['avail'][k]
        text = 'No hours included' if av <= 0 else ('At or over %d%%' % round(t3 * 100) if p >= t3 else 'Over %d%%' % round(t2 * 100) if p >= t2 else 'Over %d%%' % round(t1 * 100) if p >= t1 else 'OK')
        if g(8) != text: bad.append(('alert', cm['name'], g(8), text))
    if k >= 0:
        fees = sum(c['fee'] for c in m['clients']); bills = sum(c['bill'][k] for c in m['clients']); hrs = sum(c['used'][k] for c in m['clients'])
        for cell, e in (('C25', fees), ('C26', bills), ('C27', fees + bills), ('C28', hrs), ('C29', (fees + bills) / hrs if hrs > 0 else 0)):
            if abs(mv[cell].value - e) > 0.005: bad.append(('total', cell, mv[cell].value, e))
    print('%s: formulas=%d errors=%d mismatches=%d' % (os.path.basename(fn), nform, len(errs), len(bad)), errs[:3], bad[:3]); return not errs and not bad, m
if __name__ == '__main__':
    allok = True; sel = '2026-11'; fn = build(DEF, 'Retainer-Hours-Tracker.xlsx', sel); ok, m = verify(fn, DEF, sel); allok &= ok
    k = m['keys'].index(sel)
    for c in m['clients']: print('  %-18s used %.1f avail %.1f rem %.1f over %.1f bill %.0f eff %.2f pct %.0f%%' % (c['name'], c['used'][k], c['avail'][k], c['rem'][k], c['over'][k], c['bill'][k], c['eff'][k], c['pct'][k] * 100))
    V2 = dict(DEF, start=D(2026, 12, 1), cl=[('Solo', 500, 0, 'Roll over', None, 100, 0), ('Cap0', 900, 10, 'Roll over', 0, 80, 5), ('NoRule', 700, 12, 'None', None, 70, 3)], log=[(D(2027, 1, 5), 'Solo', 'x', 2), (D(2026, 12, 20), 'Cap0', 'y', 4), (D(2027, 1, 10), 'Cap0', 'z', 14), (D(2027, 2, 2), 'NoRule', 'w', 20), (D(2026, 11, 30), 'NoRule', 'outside window', 99), (D(2027, 1, 1), 'Unknown client', 'ignored', 50)])
    f2 = build(V2, 'edge.xlsx', '2027-01'); allok &= verify(f2, V2, '2027-01')[0]
    print('ALL OK' if allok else 'FAILURES'); sys.exit(0 if allok else 1)
