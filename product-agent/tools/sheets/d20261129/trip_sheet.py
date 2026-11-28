# Trip Planning Fee and Hourly Rate Sheet. usage: python3 trip_sheet.py <outdir>
import sys, os, subprocess, shutil, math
sys.path.insert(0, '..')
from xl import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
# name, planning fee, commission received, research h, itinerary/booking h, client comms/admin h, commission chasing h, other costs
TR = [('Honeymoon, Italy (couple)', 300, 650, 6, 10, 6, 3, 0), ('Family cruise (4 people)', 0, 420, 3, 4, 3, 2, 0), ('Anniversary weekend, local', 150, 90, 2, 3, 2, 0.5, 0), ('Group trip, 12 people', 500, 900, 8, 14, 12, 4, 40), ('Safari, 2 weeks', 600, 1300, 14, 22, 14, 5, 0), ('Disney week, family', 0, 380, 4, 6, 5, 1.5, 0), ('Corporate retreat', 800, 700, 10, 12, 10, 3, 60)]
DEF = dict(T=40, F=0.03, S=80, O=900, cap=900, G=30000, tr=TR)
def model(v):
    rows = []
    for name, fee, com, rs, it, cm, ch, oc in v['tr']:
        hrs = rs + it + cm + ch; inc = fee * (1 - v['F']) + com - oc
        need = max(0, (v['T'] * hrs + oc - com) / (1 - v['F'])) if v['F'] < 1 else 0
        rows.append(dict(hrs=hrs, inc=inc, hourly=inc / hrs if hrs > 0 else 0, nochase=inc / (hrs - ch) if hrs - ch > 0 else 0, need=need, gap=fee - need, ok=(inc / hrs >= v['T'] if hrs > 0 else False), ch=ch, fee=fee, com=com))
    tinc = sum(r['inc'] for r in rows); thrs = sum(r['hrs'] for r in rows); chase = sum(r['ch'] for r in rows); net = tinc - v['S'] * 12 - v['O']
    return dict(rows=rows, trips=len([r for r in rows if r['hrs'] > 0]), hours=thrs, inc=tinc, avg=tinc / thrs if thrs > 0 else 0, chase=chase, share=chase / thrs if thrs > 0 else 0, net=net, nph=net / thrs if thrs > 0 else 0, use=thrs / v['cap'] if v['cap'] > 0 else 0, vs=net - v['G'], fees=sum(r['fee'] for r in rows), com=sum(r['com'] for r in rows), below=sum(1 for r in rows if r['hrs'] > 0 and not r['ok']))
def build(v, name):
    bk = Book('trip', 'Trip Planning Fee and Hourly Rate Sheet', '#0b7285', 24, 'What each trip really pays per hour')
    bk.start('Shows what each trip earns per hour for an independent travel advisor once all the hours are counted (research, itinerary and booking, client communication and admin, and chasing commission), combining the planning fee you charge with the commission you receive. It flags trips below your target hourly income, shows the planning fee needed to reach it, and what chasing commission costs you in hours.',
             ['Settings tab: enter your target hourly income, payment fee % on planning fees, monthly software and membership costs, other yearly costs, hours you can work per year and your yearly income target.', 'Trips tab: one row per trip with the planning fee, commission received, hours per phase, and any other costs for that trip.', 'Read the true hourly income, the "vs target" flag, the planning fee needed, and the hourly rate if you had not had to chase commission.', 'Starting numbers are EXAMPLES, not benchmarks. Track real hours for a few trips and update them.'],
             ['Commission is counted when received. Commission that never arrives is not income: enter what you actually received (or expect to receive for finished trips).', 'No earnings benchmark is used: every number is yours.', 'Income is before income tax. Not tax, legal or financial advice.'])
    st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 56; st.column_dimensions['C'].width = 16; st.column_dimensions['D'].width = 4; st.column_dimensions['E'].width = 54; st.column_dimensions['F'].width = 16
    bk.banner(st, 'Settings and year summary', 'Yellow = your inputs. Grey = results.', 2); bk.label(st, 5, 2, 'YOUR BUSINESS', color='0B7285', size=12)
    ins = [('T', 'Target hourly income (after fees and trip costs)', MONEY), ('F', 'Payment fee % on planning fees (enter yours)', PCT), ('S', 'Software, host agency and memberships per month', MONEY), ('O', 'Other costs per year (insurance, marketing, education)', MONEY0), ('cap', 'Hours you can work per year on trips', INT), ('G', 'Target income per year after all costs', MONEY0)]
    A = {}
    for i, (k, lab, fm) in enumerate(ins): r = 6 + i; bk.label(st, r, 2, lab, bold=False); bk.inp(st, r, 3, v[k], fm); A[k] = 'Settings!$C$%d' % r
    dvp = DataValidation(type='decimal', operator='between', formula1='0', formula2='1', showErrorMessage=True, error='Enter a percentage between 0% and 100%'); st.add_data_validation(dvp); dvp.add('C7')
    dvn = DataValidation(type='decimal', operator='greaterThanOrEqual', formula1='0', showErrorMessage=True, error='Enter a number that is 0 or more'); st.add_data_validation(dvn); dvn.add('C6'); dvn.add('C8:C11')
    bk.label(st, 5, 5, 'YOUR TRIPS AND YEAR', color='0B7285', size=12); R = {}
    def res(r, lab, f, fm, bold=False, key=None):
        bk.label(st, r, 5, lab, bold=bold, size=10 if not bold else 11); bk.calc(st, r, 6, f, fm, bold=bold); R[key] = 'F%d' % r
    res(6, 'Trips counted', '=COUNTIF(Trips!I6:I25,">0")', INT, key='trips'); res(7, 'Planning fees (before payment fees)', '=SUM(Trips!B6:B25)', MONEY0, key='fees'); res(8, 'Commission received', '=SUM(Trips!C6:C25)', MONEY0, key='com'); res(9, 'Trip income after payment fees and trip costs', '=SUM(Trips!J6:J25)', MONEY0, key='inc')
    res(10, 'Hours worked on these trips', '=SUM(Trips!I6:I25)', NUM, key='hours'); res(11, 'AVERAGE HOURLY INCOME ACROSS TRIPS', '=IF(F10>0,F9/F10,0)', MONEY, True, key='avg'); res(12, 'Hours spent chasing commission', '=SUM(Trips!G6:G25)', NUM, key='chase'); res(13, 'Share of all hours spent chasing commission', '=IF(F10>0,F12/F10,0)', PCT, key='share')
    res(14, 'Net income after software and yearly costs', '=F9-C8*12-C9', MONEY0, True, key='net'); res(15, 'NET INCOME PER HOUR WORKED', '=IF(F10>0,F14/F10,0)', MONEY, True, key='nph'); res(16, 'Share of your yearly hours used', '=IF(C10>0,F10/C10,0)', PCT, key='use'); res(17, 'Net income vs your yearly target', '=F14-C11', MONEY0, key='vs'); res(18, 'Trips below your target hourly income', '=COUNTIF(Trips!O6:O25,"Below target")', INT, key='below')
    bk.cf_neg(st, 'F14:F17'); bk.cf_formula(st, 'F15', '$F$15<$C$6')
    st.cell(20, 5, 'These rows describe the trips you list, not a full year unless you list all of them. Not tax, legal or financial advice.').font = Font(name=FONT, size=9, italic=True, color='6B7280')
    tp = bk.sheet('Trips'); bk.banner(tp, 'Trips', 'Yellow = you type. Grey = calculated. Hours are real hours for the whole trip.', 1)
    rows = [list(t) for t in v['tr']]; T, FE = A['T'], A['F']
    bk.table(tp, 5, 1, ['Trip', 'Planning fee charged', 'Commission received', 'Research hours', 'Itinerary and booking hours', 'Client comms and admin hours', 'Commission chasing hours', 'Other costs for the trip', 'Total hours', 'Trip income (after fees and costs)', 'TRUE HOURLY INCOME', 'Hourly income without chasing time', 'Planning fee needed for target', 'Your fee minus needed', 'vs target'],
             rows, [28, 12, 12, 10, 12, 12, 12, 12, 9, 14, 13, 14, 14, 13, 13], {1: MONEY0, 2: MONEY0, 3: NUM, 4: NUM, 5: NUM, 6: NUM, 7: MONEY0, 8: NUM, 9: MONEY0, 10: MONEY, 11: MONEY, 12: MONEY0, 13: MONEY0}, {}, extra=20 - len(rows))
    # calculated columns I..O are written explicitly below
    for r in range(6, 26):
        f = {8: '=IF(A{r}="",0,SUM(D{r}:G{r}))', 9: '=IF(A{r}="",0,B{r}*(1-%s)+C{r}-H{r})' % FE, 10: '=IF(OR(A{r}="",I{r}=0),"",J{r}/I{r})', 11: '=IF(OR(A{r}="",I{r}-G{r}<=0),"",J{r}/(I{r}-G{r}))', 12: '=IF(OR(A{r}="",I{r}=0,%s>=1),"",MAX(0,(%s*I{r}+H{r}-C{r})/(1-%s)))' % (FE, T, FE), 13: '=IF(M{r}="","",B{r}-M{r})', 14: '=IF(OR(A{r}="",I{r}=0),"",IF(K{r}>=%s,"OK","Below target"))' % T}
        for j, tpl in f.items():
            c = tp.cell(r, 1 + j); c.value = tpl.replace('{r}', str(r)); c.fill = fill('F3F4F6')
    tp.row_dimensions[5].height = 50; bk.cf_neg(tp, 'J6:N25'); bk.cf_formula(tp, 'O6:O25', 'O6="Below target"')
    p = bk.save(OUT); fn = os.path.join(OUT, name); os.replace(p, fn); return fn, R
def verify(fn, v, R):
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
    m = model(v); st = wb['Settings']; tp = wb['Trips']; bad = []
    for k in ('trips', 'fees', 'com', 'hours', 'inc', 'avg', 'chase', 'share', 'net', 'nph', 'use', 'vs', 'below'):
        got = st[R[k]].value; e = m[k]
        if got is None or abs(got - e) > 0.005 + 1e-6 * abs(e): bad.append((k, got, e))
    for i, r in enumerate(m['rows']):
        x = 6 + i
        for col, key in ((9, 'hrs'), (10, 'inc'), (11, 'hourly'), (12, 'nochase'), (13, 'need'), (14, 'gap')):
            got = tp.cell(x, col).value
            if r['hrs'] == 0 and key in ('hourly', 'nochase', 'need', 'gap'):
                if got not in (None, ''): bad.append(('zero-hours', x, key, got))
                continue
            if key == 'nochase' and r['hrs'] - r['ch'] <= 0:
                if got not in (None, ''): bad.append(('nochase-blank', x, got))
                continue
            if v['F'] >= 1 and key in ('need', 'gap'):
                if got not in (None, ''): bad.append(('fee100', x, key))
                continue
            if got is None or got == '' or abs(got - r[key]) > 0.005 + 1e-6 * abs(r[key]): bad.append((i, key, got, r[key]))
        if r['hrs'] > 0 and tp.cell(x, 15).value != ('OK' if r['ok'] else 'Below target'): bad.append((i, 'flag', tp.cell(x, 15).value))
    print('%s: formulas=%d errors=%d mismatches=%d' % (os.path.basename(fn), nform, len(errs), len(bad)), errs[:3], bad[:3]); return not errs and not bad, m
if __name__ == '__main__':
    allok = True; fn, R = build(DEF, 'Trip-Planning-Fee-and-Hourly-Rate-Sheet.xlsx'); ok, m = verify(fn, DEF, R); allok &= ok
    print('default: avg hourly %.2f, chasing %.1f h (%.0f%% of hours), net %.0f, net/hour %.2f, below target %d' % (m['avg'], m['chase'], m['share'] * 100, m['net'], m['nph'], m['below']))
    for t, r in zip(DEF['tr'], m['rows']): print('  %-26s hours %.1f hourly %.2f (no chasing %.2f) fee needed %.0f %s' % (t[0], r['hrs'], r['hourly'], r['nochase'], r['need'], 'OK' if r['ok'] else 'BELOW'))
    V2 = dict(DEF, F=0, S=0, O=0, cap=0, tr=[('Zero hours', 100, 50, 0, 0, 0, 0, 0), ('Only chasing', 0, 100, 0, 0, 0, 4, 10), ('Loss maker', 50, 10, 5, 5, 5, 0, 200)]); f2, R2 = build(V2, 'edge-zero.xlsx'); allok &= verify(f2, V2, R2)[0]
    V3 = dict(DEF, F=1.0); f3, R3 = build(V3, 'edge-fee100.xlsx'); allok &= verify(f3, V3, R3)[0]
    print('ALL OK' if allok else 'FAILURES'); sys.exit(0 if allok else 1)
