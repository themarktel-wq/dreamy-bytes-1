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
# 1. hand example: V01 depreciation (18000-11000)/36, fixed = dep + 280 + 110 + 40
scen('hand example: depreciation and fixed cost', lambda w: None, lambda r: (close(val(r, 'Fleet', 'I6'), 7000 / 36) and close(val(r, 'Fleet', 'J6'), 7000 / 36 + 430) and close(val(r, 'Monthly', 'N6'), 7000 / 36 + 430), 'I6 %s J6 %s' % (val(r, 'Fleet', 'I6'), val(r, 'Fleet', 'J6'))))
# 2. hand example: V01 January: 31 days, 78%-6% = 72% -> 22 rented at 42 + extras 6/day; maintenance 60, cleaning 3/day
scen('hand example: V01 January', lambda w: None, lambda r: (val(r, 'Monthly', 'D6') == 22 and close(val(r, 'Monthly', 'L6'), 22 * 48) and close(val(r, 'Monthly', 'M6'), 60 + 66) and close(val(r, 'Monthly', 'P6'), 22 / 31), 'L6 %s M6 %s' % (val(r, 'Monthly', 'L6'), val(r, 'Monthly', 'M6'))))
# 3. a vehicle with no monthly data: months 0, no status, no error, not ranked
def e3(w): w['Fleet']['A14'] = 'V09'; w['Fleet']['B14'] = 'Spare'; w['Fleet']['C14'] = 20000; w['Fleet']['D14'] = 12000; w['Fleet']['E14'] = 36
scen('vehicle without data', e3, lambda r: (val(r, 'Calc', 'A14') == 'V09' and val(r, 'Calc', 'C14') == 0 and blank(val(r, 'Calc', 'P14')) and blank(val(r, 'Calc', 'Q14')) and blank(val(r, 'Calc', 'F14')), 'C14 %s P14 %r' % (val(r, 'Calc', 'C14'), val(r, 'Calc', 'P14'))))
# 4. damage recovered above damage cost gives negative net damage (a gain), no error
def e4(w): w['Monthly']['I6'] = 100; w['Monthly']['J6'] = 400
scen('damage recovered above cost', e4, lambda r: (close(val(r, 'Monthly', 'M6'), 126 - 300), 'M6'))
# 5. expected months blank: depreciation and fixed cost blank, monthly fixed cost 0, no error
def e5(w): w['Fleet']['E6'] = None
scen('expected months blank', e5, lambda r: (blank(val(r, 'Fleet', 'I6')) and blank(val(r, 'Fleet', 'J6')) and val(r, 'Monthly', 'N6') == 0, 'N6 %s' % val(r, 'Monthly', 'N6')))
# 6. target utilization blank: no low-utilization flags
def e6(w): w['Settings']['C6'] = None
scen('utilization target blank', e6, lambda r: (all(val(r, 'Calc', 'P%d' % k) != 'Low utilization' for k in range(6, 14)) and val(r, 'Dashboard', 'K6') == 0, 'K6 %s' % val(r, 'Dashboard', 'K6')))
# 7. both targets blank: only Loss and OK remain
def e7(w): w['Settings']['C6'] = None; w['Settings']['C7'] = None
scen('both targets blank', e7, lambda r: (all(val(r, 'Calc', 'P%d' % k) in ('Loss', 'OK') for k in range(6, 14)) and val(r, 'Calc', 'P7') == 'OK', 'P7 %r' % val(r, 'Calc', 'P7')))
# 8. days available zero in a month: utilization blank for that line, no error
def e8(w): w['Monthly']['C6'] = 0; w['Monthly']['D6'] = 0
scen('days available zero', e8, lambda r: (blank(val(r, 'Monthly', 'P6')) and blank(val(r, 'Monthly', 'Q6')) and val(r, 'Dashboard', 'B20') == 31 * 8 - 31 and val(r, 'Dashboard', 'D20') is not None, 'B20 %s' % val(r, 'Dashboard', 'B20')))
# 9. a vehicle ID typo in Monthly: fixed cost 0, not counted for any vehicle, no error
def e9(w): w['Monthly']['B6'] = 'VXX'
scen('unknown vehicle ID', e9, lambda r: (val(r, 'Monthly', 'N6') == 0 and val(r, 'Calc', 'C6') == 5, 'N6 %s C6 %s' % (val(r, 'Monthly', 'N6'), val(r, 'Calc', 'C6'))))
# 10. all monthly lines removed: zeros and blanks, no error
def e10(w):
    for rr in range(6, 156):
        for c in 'ABCDEFGHIJK': w['Monthly']['%s%d' % (c, rr)] = None
scen('no monthly data', e10, lambda r: (val(r, 'Dashboard', 'G6') == 0 and blank(val(r, 'Dashboard', 'A6')) and blank(val(r, 'Dashboard', 'B11')) and blank(val(r, 'Dashboard', 'B20')) and blank(val(r, 'Calc', 'P6')), 'G6 %s' % val(r, 'Dashboard', 'G6')))
# 11. higher utilization target: more vehicles flagged (profit above zero and utilization below 75%)
def e11(w): w['Settings']['C6'] = 0.75
scen('utilization target 75%', e11, lambda r: (val(r, 'Dashboard', 'K6') == 4 and val(r, 'Calc', 'P6') == 'OK' and val(r, 'Calc', 'P7') == 'Low utilization', 'K6 %s' % val(r, 'Dashboard', 'K6')))
# 12. a fixed-cost change moves profit and break-even by the hand amount
def e12(w): w['Fleet']['F6'] = 380
scen('finance raised by 100', e12, lambda r: (close(val(r, 'Calc', 'I6'), 6 * (7000 / 36 + 430 + 100)) and abs(val(r, 'Calc', 'J6') - (ex('Calc', 'J6') - 600)) < 1e-6, 'J6 %s' % val(r, 'Calc', 'J6')))
print('ALL OK' if not bad else 'FAILED'); sys.exit(1 if bad else 0)
