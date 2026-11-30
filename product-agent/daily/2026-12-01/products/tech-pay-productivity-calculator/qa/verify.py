"""Independent verification: LibreOffice recalculation, error scan, comparison with Python-computed values, and scenarios."""
import json, os, subprocess, sys, tempfile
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
I = lambda w: w['Inputs']
def val(r, sh, c): return r[sh][c].value
# 1. efficiency 100%: hybrid is its base only; flat rate = F x clocked hours; billed = clocked
def e1(w): I(w)['C7'] = 1.0
scen('efficiency 100%', e1, lambda r: (abs(val(r, 'Compare', 'B8') - 800) < 1e-9 and abs(val(r, 'Compare', 'B7') - 1000) < 1e-9 and abs(val(r, 'Inputs', 'C21') - 40) < 1e-9, 'hybrid %s flat %s' % (val(r, 'Compare', 'B8'), val(r, 'Compare', 'B7'))))
# 2. efficiency 120%: hybrid bonus = 22 x 8 billed hours above clocked
def e2(w): I(w)['C7'] = 1.2
scen('efficiency 120%', e2, lambda r: (abs(val(r, 'Compare', 'B8') - (800 + 22 * 8)) < 1e-9, 'hybrid %s' % val(r, 'Compare', 'B8')))
# 3. efficiency 60%: the guarantee binds in plan 4 (18 x 40 = 720 > 26 x 24 = 624)
def e3(w): I(w)['C7'] = 0.6
scen('guarantee binds', e3, lambda r: (abs(val(r, 'Compare', 'B9') - 720) < 1e-9, 'plan4 %s' % val(r, 'Compare', 'B9')))
# 4. at the break-even efficiency W/F, hourly and flat-rate pay are equal
def e4(w): I(w)['C7'] = 28 / 25
scen('flat equals hourly at breakeven', e4, lambda r: (abs(val(r, 'Compare', 'B6') - val(r, 'Compare', 'B7')) < 1e-9, 'p1 %s p2 %s' % (val(r, 'Compare', 'B6'), val(r, 'Compare', 'B7'))))
# 5. at the hybrid crossover efficiency, hybrid equals hourly
def e5(w): I(w)['C7'] = 1 + (28 - 20) / 22
scen('hybrid equals hourly at crossover', e5, lambda r: (abs(val(r, 'Compare', 'B6') - val(r, 'Compare', 'B8')) < 1e-9, 'p1 %s p3 %s' % (val(r, 'Compare', 'B6'), val(r, 'Compare', 'B8'))))
# 6. zero clocked hours: no errors, per-hour cells blank
def e6(w): I(w)['C6'] = 0
scen('zero clocked hours', e6, lambda r: (val(r, 'Compare', 'C6') in (None, '') and val(r, 'Compare', 'D7') in (None, '') and val(r, 'Compare', 'H6') in (None, ''), 'C6 %r D7 %r H6 %r' % (val(r, 'Compare', 'C6'), val(r, 'Compare', 'D7'), val(r, 'Compare', 'H6'))))
# 7. hybrid bonus 0: crossover cell blank; base at least wage message
def e7(w): I(w)['C14'] = 0
scen('no bonus', e7, lambda r: (val(r, 'Compare', 'D14') in (None, ''), 'D14 %r' % val(r, 'Compare', 'D14')))
def e7b(w): I(w)['C13'] = 30
scen('hybrid base above wage', e7b, lambda r: (isinstance(val(r, 'Compare', 'D14'), str) and 'at every efficiency' in val(r, 'Compare', 'D14'), 'D14 %r' % val(r, 'Compare', 'D14')))
# 8. burden 0: margin = revenue - pay
def e8(w): I(w)['C8'] = 0
scen('burden 0', e8, lambda r: (all(abs(val(r, 'Compare', 'G%d' % k) - (5700 - val(r, 'Compare', 'B%d' % k))) < 1e-9 for k in range(6, 10)), 'G6 %s' % val(r, 'Compare', 'G6')))
# 9. scenario at 0% / 0%: scenario margin equals current margin
def e9(w): I(w)['C18'] = 0; I(w)['C19'] = 0
scen('scenario zero', e9, lambda r: (all(abs(val(r, 'Compare', 'F%d' % k)) < 1e-9 for k in range(18, 22)), 'F18 %s' % val(r, 'Compare', 'F18')))
# 10. blank efficiency row: blank outputs, no errors
def e10(w): w['Efficiency']['A8'] = None
scen('blank efficiency row', e10, lambda r: (all(val(r, 'Efficiency', c + '8') in (None, '') for c in 'BCDEFGHIJKLMNO'), 'row 8 blank'))
# 11. raising the labor rate 10% raises revenue by exactly 10%
def e11(w): I(w)['C5'] = 165
scen('rate +10%', e11, lambda r: (abs(val(r, 'Compare', 'F6') - 1.1 * M['rev0']) < 1e-9, 'rev %s' % val(r, 'Compare', 'F6')))
# 12. labor rate 0: margin % blank, no errors
def e12(w): I(w)['C5'] = 0
scen('rate zero', e12, lambda r: (val(r, 'Compare', 'H6') in (None, '') and val(r, 'Efficiency', 'L6') in (None, ''), 'H6 %r' % val(r, 'Compare', 'H6')))
print('ALL OK' if not bad else 'FAILED'); sys.exit(1 if bad else 0)
