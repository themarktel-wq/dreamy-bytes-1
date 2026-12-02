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
def blank(v): return v in (None, '')
# 1. petrol +30%: fuel per delivery scales exactly and equals the 30% scenario row
def e1(w): I(w)['C5'] = 390
scen('petrol +30% typed in', e1, lambda r: (abs(val(r, 'Calc', 'B5') - 78) < 1e-9 and abs(val(r, 'Calc', 'B15') - val(r, 'Scenarios', 'E6') ) < 1e-9 and abs(val(r, 'Scenarios', 'E6') - (25 * (150 - 98) - 160 + 300)) < 1e-9, 'fuel %s daily %s' % (val(r, 'Calc', 'B5'), val(r, 'Calc', 'B15'))))
# 2. payout below fuel+maintenance: break-even not reachable, no errors
def e2(w): I(w)['C9'] = 70
scen('payout below variable cost', e2, lambda r: (str(val(r, 'Calc', 'B17')).startswith('Not reachable') and blank(val(r, 'Calc', 'B18')) and val(r, 'Calc', 'B15') < 0 and val(r, 'Scenarios', 'G6') == 'Not reachable', 'B17 %r G6 %r' % (val(r, 'Calc', 'B17'), val(r, 'Scenarios', 'G6'))))
# 3. payout = break-even payout: daily take-home is exactly zero
def e3(w): I(w)['C9'] = M['M0']['beP']
scen('payout at break-even payout', e3, lambda r: (abs(val(r, 'Calc', 'B15')) < 1e-9, 'daily %s' % val(r, 'Calc', 'B15')))
# 4. payout = payout needed for the target take-home: daily take-home equals the target
def e4(w): I(w)['C9'] = M['M0']['takeP']
scen('payout at needed payout', e4, lambda r: (abs(val(r, 'Calc', 'B15') - 2000) < 1e-9 and abs(val(r, 'Calc', 'B21')) < 1e-9, 'daily %s gap %s' % (val(r, 'Calc', 'B15'), val(r, 'Calc', 'B21'))))
# 5. target deliveries 0: no errors, per-target figures blank
def e5(w): I(w)['C8'] = 0
scen('target zero', e5, lambda r: (blank(val(r, 'Calc', 'B9')) and blank(val(r, 'Calc', 'B19')) and blank(val(r, 'Scenarios', 'H6')), 'B9 %r B19 %r' % (val(r, 'Calc', 'B9'), val(r, 'Calc', 'B19'))))
# 6. km per litre 0: fuel blank and everything downstream blank, no errors
def e6(w): I(w)['C6'] = 0
scen('km per litre zero', e6, lambda r: (blank(val(r, 'Calc', 'B5')) and blank(val(r, 'Calc', 'B15')) and blank(val(r, 'Scenarios', 'E6')) and blank(val(r, 'Scenarios', 'B14')), 'B5 %r B15 %r' % (val(r, 'Calc', 'B5'), val(r, 'Calc', 'B15'))))
# 7. bonus 0: daily take-home drops by exactly the bonus; required payouts rise
def e7(w): I(w)['C10'] = 0
scen('no bonus', e7, lambda r: (abs(val(r, 'Calc', 'B15') - (M['M0']['daily'] - 300)) < 1e-9 and abs(val(r, 'Calc', 'B19') - (160 / 25 + 80)) < 1e-9, 'daily %s B19 %s' % (val(r, 'Calc', 'B15'), val(r, 'Calc', 'B19'))))
# 8. edit a scenario percentage: the row and the grid follow
def e8(w): w['Scenarios']['A8'] = 0.5
scen('scenario percent edited', e8, lambda r: (abs(val(r, 'Scenarios', 'B8') - 450) < 1e-9 and abs(val(r, 'Scenarios', 'D8') - (8 / 40 * 450 + 20)) < 1e-9 and abs(val(r, 'Scenarios', 'D17') - (25 * (150 - (8 / 40 * 450 + 20)) - 160 + 300)) < 1e-9, 'B8 %s D17 %s' % (val(r, 'Scenarios', 'B8'), val(r, 'Scenarios', 'D17'))))
# 9. grid at the target number of deliveries equals the scenario take-home at that petrol price
scen('grid equals scenario at target', lambda w: None, lambda r: (all(abs(val(r, 'Scenarios', '%s17' % c) - val(r, 'Scenarios', 'E%d' % (6 + i))) < 1e-9 for i, c in enumerate('BCDE')), 'row 17 = scenario take-home'))
# 10. blank grid row: blank results; 5 deliveries added in a spare row
def e10(w): w['Scenarios']['A21'] = 5
scen('spare grid row used', e10, lambda r: (abs(val(r, 'Scenarios', 'B21') - (5 * 70 - 160)) < 1e-9 and blank(val(r, 'Scenarios', 'B22')), 'B21 %s' % val(r, 'Scenarios', 'B21')))
# 11. zero payout and zero distance
def e11(w): I(w)['C9'] = 0; I(w)['C7'] = 0
scen('zero payout and distance', e11, lambda r: (blank(val(r, 'Calc', 'B13')) and val(r, 'Calc', 'B15') is not None, 'B13 %r' % val(r, 'Calc', 'B13')))
print('ALL OK' if not bad else 'FAILED'); sys.exit(1 if bad else 0)
