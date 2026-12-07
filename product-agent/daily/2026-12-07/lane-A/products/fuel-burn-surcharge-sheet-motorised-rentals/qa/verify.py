"""Independent verification: LibreOffice recalculation, error scan, comparison with Python-computed values, and scenarios."""
import json, os, subprocess, sys, tempfile, datetime as dtm
from openpyxl import load_workbook
HERE = os.path.dirname(os.path.abspath(__file__)); M = json.load(open(HERE + '/checks.json')); bad = 0
def recalc(src, tmp):
    out = os.path.join(tmp, 'out'); os.makedirs(out, exist_ok=True)
    subprocess.run(['soffice', '--headless', '--calc', '--convert-to', 'xlsx', '--outdir', out, src], capture_output=True, timeout=240)
    return load_workbook(os.path.join(out, os.path.basename(src)), data_only=True)
def errors(wb, wf):
    n, e = 0, []
    for ws in wb.worksheets:
        for row in wf[ws.title].iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith('='):
                    n += 1; v = ws[c.coordinate].value
                    if isinstance(v, str) and (v.startswith('#') or v.startswith('Err:')): e.append('%s!%s %s' % (ws.title, c.coordinate, v))
    return n, e
tmp = tempfile.mkdtemp(); wb = recalc(M['file'], tmp); wf = load_workbook(M['file'])
n, e = errors(wb, wf); print('formulas:', n, 'errors:', e[:5]); bad += bool(e)
fails = 0
for sh, cell, exp, tol, note in M['checks']:
    v = wb[sh][cell].value
    if isinstance(v, dtm.datetime): v = (v - dtm.datetime(1899, 12, 30)).total_seconds() / 86400
    if exp == '' and v is None: continue
    try: ok = abs(float(v) - float(exp)) <= tol * max(1, abs(float(exp))) + (1e-12 if tol else 0)
    except Exception: ok = str(v) == str(exp)
    if not ok: fails += 1; print('FAIL %s!%s expected %s got %s (%s)' % (sh, cell, exp, v, note))
bad += bool(fails); print('value checks:', len(M['checks']), 'failures:', fails)
def ex(sh, cell): return [c for c in M['checks'] if c[0] == sh and c[1] == cell][0][2]
def scen(name, edit, check):
    global bad
    w = load_workbook(M['file']); edit(w); p = os.path.join(tmp, name + '.xlsx'); w.save(p); r = recalc(p, tmp); ne, ee = errors(r, load_workbook(p)); ok, info = check(r)
    print('%s: %s %s%s' % (name, 'ok' if ok and not ee else 'FAIL', info, (' errors ' + str(ee[:3])) if ee else '')); bad += (not ok) or bool(ee)
def val(r, sh, c):
    v = r[sh][c].value
    if isinstance(v, dtm.datetime): v = (v - dtm.datetime(1899, 12, 30)).days
    return v
def blank(v): return v in (None, '')
def val(r, sh, c):
    v = r[sh][c].value
    if isinstance(v, dtm.datetime): v = (v - dtm.datetime(1899, 12, 30)).days
    return v
def blank(v): return v in (None, '')
close = lambda a, b: a is not None and a != '' and abs(float(a) - b) < 1e-9
# 1. the plan's example: 15 units/h x 1.50 = 22.50 fuel per hour; margin 35.50 on a 70 price
scen('example: jet ski', lambda w: None, lambda r: (close(val(r, 'Calc', 'B6'), 22.5) and close(val(r, 'Calc', 'D6'), 35.5) and close(val(r, 'Calc', 'K6'), 34.5 / 0.45) and close(val(r, 'Calc', 'L6'), 34.5 / 0.45 - 70), 'B6 %s D6 %s K6 %s' % (val(r, 'Calc', 'B6'), val(r, 'Calc', 'D6'), val(r, 'Calc', 'K6'))))
# 2. fuel now = baseline: no change in margin
def e2(w): w['Inputs']['C7'] = 1.5
scen('fuel now equals baseline', e2, lambda r: (all(abs(val(r, 'Calc', 'H%d' % k)) < 1e-12 for k in (6, 7, 8)), 'H6'))
# 3. fuel price doubled: break-even fuel price unchanged, surcharge grows
def e3(w): w['Inputs']['C6'] = 3.0
scen('fuel price doubled', e3, lambda r: (close(val(r, 'Calc', 'M6'), 58 / 15) and close(val(r, 'Calc', 'B6'), 45) and close(val(r, 'Calc', 'L6'), 57 / 0.45 - 70) and val(r, 'Calc', 'J6') == 'Below target', 'L6 %s' % val(r, 'Calc', 'L6')))
# 4. target margin 100%: price needed blank, no error
def e4(w): w['Inputs']['E11'] = 1
scen('target 100%', e4, lambda r: (blank(val(r, 'Calc', 'K6')) and blank(val(r, 'Calc', 'L6')) and blank(val(r, 'Scenarios', 'G11')), 'K6 %r' % val(r, 'Calc', 'K6')))
# 5. burn blank: that craft's fuel figures blank, others unaffected
def e5(w): w['Inputs']['B12'] = None
scen('burn blank', e5, lambda r: (blank(val(r, 'Calc', 'B7')) and blank(val(r, 'Calc', 'E7')) and blank(val(r, 'Calc', 'M7')) and close(val(r, 'Calc', 'E6'), 35.5 / 70), 'E7 %r' % val(r, 'Calc', 'E7')))
# 6. craft removed: its row is blank everywhere
def e6(w):
    for c in 'ABCDE': w['Inputs']['%s13' % c] = None
scen('craft removed', e6, lambda r: (blank(val(r, 'Calc', 'A8')) and blank(val(r, 'Calc', 'B8')) and blank(val(r, 'Scenarios', 'A24')) and blank(val(r, 'Scenarios', 'B24')), 'A8 %r' % val(r, 'Calc', 'A8')))
# 7. engine hours zero in the log: burn per line blank, totals still fine
def e7(w): w['Log']['E6'] = 0
scen('log engine hours zero', e7, lambda r: (blank(val(r, 'Log', 'G6')) and close(val(r, 'Calc', 'O6'), 135 / 6.5), 'O6 %s' % val(r, 'Calc', 'O6')))
# 8. other variable cost blank = 0
def e8(w): w['Inputs']['D11'] = None
scen('other cost blank', e8, lambda r: (close(val(r, 'Calc', 'D6'), 70 - 22.5) and close(val(r, 'Calc', 'M6'), 70 / 15), 'D6 %s' % val(r, 'Calc', 'D6')))
# 9. scenario craft switched to the skiff
def e9(w): w['Scenarios']['C4'] = 'Skiff (SAMPLE)'
scen('scenario craft skiff', e9, lambda r: (close(val(r, 'Scenarios', 'C5'), 8) and close(val(r, 'Scenarios', 'E11'), (45 - 8 * 1.2 - 8) / 45) and close(val(r, 'Scenarios', 'G13'), 5), 'E11 %s G13 %s' % (val(r, 'Scenarios', 'E11'), val(r, 'Scenarios', 'G13'))))
# 10. a log line for a craft that is not in the inputs is ignored by Calc
def e10(w): w['Log']['B14'] = 'Unknown craft'; w['Log']['C14'] = 100; w['Log']['D14'] = 2; w['Log']['E14'] = 5
scen('log unknown craft', e10, lambda r: (close(val(r, 'Calc', 'O6'), 135 / 8.5) and close(val(r, 'Log', 'F14'), 200), 'O6'))
# 11. hourly price zero: margin % blank, no error
def e11(w): w['Inputs']['C11'] = 0
scen('hourly price zero', e11, lambda r: (blank(val(r, 'Calc', 'E6')) and blank(val(r, 'Scenarios', 'B22')), 'E6 %r' % val(r, 'Calc', 'E6')))
# 12. empty inputs: no errors
def e12(w):
    for rr in range(11, 19):
        for c in 'ABCDE': w['Inputs']['%s%d' % (c, rr)] = None
scen('no craft', e12, lambda r: (blank(val(r, 'Calc', 'A6')) and blank(val(r, 'Scenarios', 'C5')) and blank(val(r, 'Scenarios', 'E11')), 'C5 %r' % val(r, 'Scenarios', 'C5')))
print('ALL OK' if not bad else 'FAILED'); sys.exit(1 if bad else 0)
