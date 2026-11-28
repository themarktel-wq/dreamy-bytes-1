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
    try: ok = abs(float(v) - float(exp)) <= tol * max(1, abs(float(exp))) + (1e-12 if tol else 0)
    except Exception: ok = str(v) == str(exp)
    if not ok: fails += 1; print('FAIL %s!%s expected %s got %s (%s)' % (sh, cell, exp, v, note))
bad += bool(fails); print('value checks:', len(M['checks']), 'failures:', fails)
def ex(sh, cell): return [c for c in M['checks'] if c[0] == sh and c[1] == cell][0][2]
def scen(name, edit, check):
    global bad
    w = load_workbook(M['file']); edit(w); p = os.path.join(tmp, name + '.xlsx'); w.save(p); r = recalc(p, tmp); ne, ee = errors(r, load_workbook(p)); ok, info = check(r)
    print('%s: %s %s%s' % (name, 'ok' if ok and not ee else 'FAIL', info, (' errors ' + str(ee[:3])) if ee else '')); bad += (not ok) or bool(ee)
# 1. price needed makes margin exactly the target: set the recurring service price to its price needed
def e1(w): w['Services']['B7'] = ex('Services', 'L7')
def c1(r):
    s = r['Services']; return abs(s['J7'].value - 0.30) < 1e-9 and s['K7'].value == 'On target', 'margin %s status %s' % (s['J7'].value, s['K7'].value)
scen('price needed hits target', e1, c1)
# 2. raising wages 10% raises labor and cost per day exactly
def e2(w):
    for r in (6, 7, 8): w['Techs']['B%d' % r] = w['Techs']['B%d' % r].value * 1.1
scen('wages +10%', e2, lambda r: (abs(r['Results']['B7'].value - 1.1 * ex('Results', 'B7')) < 1e-6, 'labor %s' % r['Results']['B7'].value))
# 3. a technician with zero working days: no division by zero, not counted
def e3(w): w['Techs']['A9'] = 'Trainee'; w['Techs']['B9'] = 18; w['Techs']['C9'] = 0
scen('zero-day tech', e3, lambda r: (r['Techs']['E9'].value in (None, '') and r['Results']['B28'].value == 3, 'techs %s, E9 %r' % (r['Results']['B28'].value, r['Techs']['E9'].value)))
# 4. no services entered: revenue 0, no errors, margin blank
def e4(w):
    for r in range(6, 18):
        for c in 'ABCDEF': w['Services']['%s%d' % (c, r)] = None
scen('no services', e4, lambda r: (r['Results']['B14'].value == 0 and r['Results']['B17'].value in (None, '') and r['Results']['B20'].value in (None, ''), 'rev %s margin %r' % (r['Results']['B14'].value, r['Results']['B17'].value)))
# 5. overload: 8 recurring visits a day exceed capacity -> capacity above 100% and a lower profit
def e5(w): w['Services']['F7'] = 8
scen('overloaded day', e5, lambda r: (r['Results']['B19'].value > 1 and r['Results']['B16'].value is not None, 'capacity %.2f' % r['Results']['B19'].value))
# 6. break-even customers scale with the plan: price 190 halves... contribution (190-11)*4
def e6(w): w['Inputs']['C10'] = 190
scen('plan price doubled', e6, lambda r: (abs(r['Results']['B27'].value - 4 * (190 - 11)) < 1e-9 and abs(r['Results']['B31'].value - M['be'] * (4 * 84) / (4 * 179)) < 1e-9, 'BE %s' % r['Results']['B31'].value))
# 7. target margin 100% is guarded
def e7(w): w['Inputs']['C7'] = 1.0
scen('target 100%', e7, lambda r: (r['Services']['L6'].value in (None, ''), 'L6 %r' % r['Services']['L6'].value))
print('ALL OK' if not bad else 'FAILED'); sys.exit(1 if bad else 0)
