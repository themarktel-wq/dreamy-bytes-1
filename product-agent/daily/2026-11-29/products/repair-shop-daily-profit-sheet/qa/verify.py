import subprocess, shutil, os, sys, datetime as dt
from openpyxl import load_workbook
from sample import SAMPLE, TYPES
SRC = sys.argv[1] if len(sys.argv) > 1 else 'Repair-Shop-Daily-Profit-Sheet.xlsx'
shutil.rmtree('chk', ignore_errors=True); os.makedirs('chk'); subprocess.run(['soffice', '--headless', '--calc', '--convert-to', 'xlsx', '--outdir', 'chk', SRC], capture_output=True, timeout=180)
wb = load_workbook('chk/' + os.path.basename(SRC), data_only=True); wf = load_workbook(SRC)
lab, ovh, feep, retc, target, minT = 18, 4, .029, 12, .4, 3; day = dt.date(2026, 11, 24); wk = dt.date(2026, 11, 23); assert wk.weekday() == 0
def serial(d): return (d - dt.date(1899, 12, 30)).days
bad = 0; n = 0
def chk(sh, cell, exp, tol=1e-6):
    global bad, n
    n += 1; v = wb[sh][cell].value
    if isinstance(v, dt.datetime): v = serial(v.date())
    if exp == '' and v is None: v = ''
    ok = (v == exp) if isinstance(exp, str) else (v is not None and not isinstance(v, str) and abs(v - exp) <= tol * max(1, abs(exp)))
    if not ok: bad += 1; print('MISMATCH', sh, cell, 'got', v, 'expected', exp)
T = []
for i, (d, tk, ty, price, parts, mins, ret) in enumerate(SAMPLE):
    r = 6 + i; labc = mins / 60 * lab; fee = price * feep; rc = retc if ret == 'Yes' else 0; tot = parts + labc + fee + rc + ovh; prof = price - tot; mg = prof / price
    st = 'Loss' if prof < 0 else ('Below target' if mg < target else 'OK')
    for col, v in (('I', labc), ('J', fee), ('K', rc), ('L', tot), ('M', prof), ('N', mg), ('O', st), ('P', serial(d - dt.timedelta(days=d.weekday()))), ('Q', 1)): chk('Tickets', '%s%d' % (col, r), v)
    T.append(dict(d=d, ty=ty, price=price, parts=parts, mins=mins, ret=ret, lab=labc, tot=tot, prof=prof))
ranked = {}; rr = {}
for i, ty in enumerate(TYPES):
    r = 6 + i; g = [x for x in T if x['ty'] == ty]; c = len(g); rev = sum(x['price'] for x in g); prof = sum(x['prof'] for x in g); rets = sum(x['ret'] == 'Yes' for x in g); mins = sum(x['mins'] for x in g)
    vals = {'C': c, 'D': rev, 'E': sum(x['parts'] for x in g), 'F': sum(x['lab'] for x in g), 'G': prof, 'H': prof / rev if rev else 0, 'I': prof / c if c else 0, 'J': prof / (mins / 60) if mins else 'n/a', 'K': rets, 'L': rets / c if c else 0}
    for col, v in vals.items(): chk('Repair Types', '%s%d' % (col, r), v)
    chk('Repair Types', 'M%d' % r, vals['I'] if c >= minT else ''); chk('Repair Types', 'N%d' % r, vals['L'] if c >= minT else '')
    if c >= minT: ranked[ty] = vals['I']; rr[ty] = vals['L']
for i in range(len(TYPES), 10): chk('Repair Types', 'C%d' % (6 + i), '')
chk('Repair Types', 'E17', max(ranked, key=ranked.get)); chk('Repair Types', 'E18', min(ranked, key=ranked.get)); chk('Repair Types', 'E19', max(rr, key=rr.get))
dd = [x for x in T if x['d'] == day]; ww = [x for x in T if wk <= x['d'] <= wk + dt.timedelta(days=6)]
for col, g in (('C', dd), ('D', ww)):
    rev = sum(x['price'] for x in g); cost = sum(x['tot'] for x in g); c = len(g)
    for r_, v in ((7, c), (8, rev), (9, cost), (10, rev - cost), (11, (rev - cost) / rev if rev else 0), (12, sum(x['ret'] == 'Yes' for x in g)), (13, (rev - cost) / c if c else 0)): chk('Daily and Weekly', '%s%d' % (col, r_), v)
chk('Daily and Weekly', 'C6', serial(day)); chk('Daily and Weekly', 'D6', serial(wk))
for i in range(7):
    d = wk + dt.timedelta(days=i); g = [x for x in T if x['d'] == d]; r = 17 + i
    chk('Daily and Weekly', 'C%d' % r, serial(d)); chk('Daily and Weekly', 'D%d' % r, len(g)); chk('Daily and Weekly', 'E%d' % r, sum(x['price'] for x in g)); chk('Daily and Weekly', 'F%d' % r, sum(x['prof'] for x in g))
nform = errs = 0
for ws in wf.worksheets:
    for row in ws.iter_rows():
        for cell in row:
            if isinstance(cell.value, str) and cell.value.startswith('='):
                nform += 1; val = wb[ws.title][cell.coordinate].value
                if isinstance(val, str) and (val.startswith('#') or val.startswith('Err')): errs += 1; print('ERR', ws.title, cell.coordinate, val)
print('formulas', nform, 'error cells', errs, 'value checks', n, 'mismatches', bad, '| tickets', len(T), 'best', max(ranked, key=ranked.get), 'worst', min(ranked, key=ranked.get), 'highest returns', max(rr, key=rr.get), 'statuses', {s: sum(1 for x in T if (x['prof'] < 0 and s == 'Loss')) for s in ['Loss']})
sys.exit(1 if bad or errs else 0)
