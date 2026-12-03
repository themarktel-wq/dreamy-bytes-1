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
def clear_shock(w):
    for r in (6, 7, 8):
        for c in 'ABC': w['Shock']['%s%d' % (c, r)] = None
u10 = 40 / (10 * 0.92)
# 1. shock cleared: no deltas, nothing affected; products already below target stay on the list
def e1(w): clear_shock(w)
scen('shock cleared', e1, lambda r: (val(r, 'Shock', 'B10') == 0 and abs(val(r, 'Shock', 'E33')) < 1e-12 and abs(val(r, 'Shock', 'D33') - val(r, 'Costing', 'G6')) < 1e-12 and val(r, 'Shock', 'B11') == 2 and val(r, 'Shock', 'B12') == 0 and blank(val(r, 'Shock', 'D6')), 'affected %s reprice %s' % (val(r, 'Shock', 'B10'), val(r, 'Shock', 'B11'))))
# 2. a new pack price instead of a percentage: silver wire 40 -> 50
def e2(w): clear_shock(w); w['Shock']['A6'] = 'M10'; w['Shock']['B6'] = 50
scen('new pack price', e2, lambda r: (abs(val(r, 'Shock', 'E6') - 50 / 9.2) < 1e-12 and abs(val(r, 'Shock', 'F6') - (50 / 9.2 / u10 - 1)) < 1e-12 and abs(val(r, 'Shock', 'E38') - 0.8 * (50 / 9.2 - u10) / 8) < 1e-12 and val(r, 'Shock', 'B10') == 2 and blank(val(r, 'Shock', 'B33')) and val(r, 'Shock', 'B38') == 'Yes', 'unit after %s earrings delta %s' % (val(r, 'Shock', 'E6'), val(r, 'Shock', 'E38'))))
# 3. two shocks at once: wax +20% and soap base +50%
def e3(w): w['Shock']['A7'] = 'M06'; w['Shock']['C7'] = 0.5
scen('two shocks', e3, lambda r: (val(r, 'Shock', 'B10') == 6 and abs(val(r, 'Shock', 'E36') - (1.8 * 28 / 1.94 * 0.5 + 20 * 0 + 0) / 12) < 1e-9, 'affected %s soap delta %s' % (val(r, 'Shock', 'B10'), val(r, 'Shock', 'E36'))))
# 4. the plan's candle: wax 2.00, wick 0.30, jar 1.50 and 10 minutes at 18/hour = 3.00 -> 6.80, plus overhead 0.50 and packaging 0.70 = 8.00
scen('candle example', lambda w: None, lambda r: (abs(val(r, 'Costing', 'C6') - 3.8) < 1e-12 and abs(val(r, 'Costing', 'D6') - 3.0) < 1e-12 and abs(val(r, 'Costing', 'C6') + val(r, 'Costing', 'D6') - 6.8) < 1e-12 and abs(val(r, 'Costing', 'G6') - 8.0) < 1e-12 and abs(val(r, 'Costing', 'H6') - 2 / 3) < 1e-12 and val(r, 'Costing', 'L6') == 'Under 2 x cost', 'COGS %s' % val(r, 'Costing', 'G6')))
# 5. waste on wax 5% -> 10%: unit cost 38 / (5 x 0.9)
def e5(w): w['Materials']['F6'] = 0.10
scen('waste raised', e5, lambda r: (abs(val(r, 'Materials', 'G6') - 38 / 4.5) < 1e-12 and abs(val(r, 'Costing', 'C6') - (2.5 * 38 / 4.5 + 3 + 15) / 10) < 1e-12, 'unit %s' % val(r, 'Materials', 'G6')))
# 6. an unknown material ID: flagged, excluded from the sum, no errors
def e6(w): w['Recipes']['B6'] = 'M99'
scen('unknown material id', e6, lambda r: (val(r, 'Recipes', 'D6') == 'Check material ID' and blank(val(r, 'Recipes', 'E6')) and abs(val(r, 'Costing', 'B6') - (3 + 15)) < 1e-12, 'D6 %r B6 %s' % (val(r, 'Recipes', 'D6'), val(r, 'Costing', 'B6'))))
# 7. batch yield 0: no division by zero
def e7(w): w['Products']['B6'] = 0
scen('yield zero', e7, lambda r: (blank(val(r, 'Costing', 'C6')) and blank(val(r, 'Costing', 'G6')) and blank(val(r, 'Costing', 'K6')) and blank(val(r, 'Shock', 'D33')), 'G6 %r' % val(r, 'Costing', 'G6')))
# 8. retail price 0: margin blank
def e8(w): w['Products']['H6'] = 0
scen('retail zero', e8, lambda r: (blank(val(r, 'Costing', 'H6')) and blank(val(r, 'Shock', 'G33')) and blank(val(r, 'Shock', 'J33')), 'H6 %r' % val(r, 'Costing', 'H6')))
# 9. wax +100%: more products fall below target; the list is complete and in product order
def e9(w): w['Shock']['C6'] = 1.0
def c9(r):
    n = val(r, 'Shock', 'B11'); names = [val(r, 'Shock', 'A%d' % (15 + k)) for k in range(15)]; listed = [x for x in names if x]
    flagged = [val(r, 'Shock', 'A%d' % (33 + i)) for i in range(8) if val(r, 'Shock', 'K%d' % (33 + i)) == 'Reprice']
    return n >= 4 and len(listed) == n and listed == flagged, 'reprice %s listed %s' % (n, len(listed))
scen('wax doubled', e9, c9)
# 10. a lower target margin removes a product from the list
def e10(w): w['Products']['J7'] = 0.5
scen('target lowered', e10, lambda r: (val(r, 'Shock', 'B11') == 3 and val(r, 'Costing', 'K7') == 'OK' and val(r, 'Shock', 'K34') == 'OK', 'reprice %s' % val(r, 'Shock', 'B11')))
# 11. a product with no recipe lines: labour + overhead + packaging only, no errors
def e11(w):
    w['Products']['A14'] = 'Test product'; w['Products']['B14'] = 1; w['Products']['C14'] = 60; w['Products']['D14'] = 10; w['Products']['H14'] = 20; w['Products']['J14'] = 0.5
scen('product without recipe', e11, lambda r: (abs(val(r, 'Costing', 'G14') - 10) < 1e-12 and abs(val(r, 'Costing', 'H14') - 0.5) < 1e-12 and val(r, 'Costing', 'K14') == 'OK' and blank(val(r, 'Shock', 'B41')), 'G14 %s' % val(r, 'Costing', 'G14')))
# 12. a material renamed and repriced: every product using it follows
def e12(w): clear_shock(w); w['Materials']['D7'] = 60
scen('pack price changed in Materials', e12, lambda r: (abs(val(r, 'Materials', 'G7') - 0.6) < 1e-12 and abs(val(r, 'Costing', 'C6') - (20 + 6 + 15) / 10) < 1e-12, 'wick unit %s' % val(r, 'Materials', 'G7')))
print('ALL OK' if not bad else 'FAILED'); sys.exit(1 if bad else 0)
