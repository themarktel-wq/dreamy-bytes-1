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
I = lambda w: w['Inputs']
# 1. no ads and nobody on a payment plan: likely buyers 100, gross 30,000, refunds 8% = 2,400, fees 5% = 1,500
def e1(w): I(w)['C10'] = 0; I(w)['C6'] = 0
scen('plan example: 100 buyers at 300', e1, lambda r: (abs(val(r, 'Calc', 'C8') - 100) < 1e-9 and abs(val(r, 'Calc', 'C11') - 30000) < 1e-9 and abs(val(r, 'Calc', 'C13') - 2400) < 1e-9 and abs(val(r, 'Calc', 'C15') - 1500) < 1e-9 and abs(val(r, 'Calc', 'C16') - 900) < 1e-9 and abs(val(r, 'Calc', 'C17') - 1380) < 1e-9 and abs(val(r, 'Calc', 'C22') - 23020) < 1e-6, 'buyers %s profit %s' % (val(r, 'Calc', 'C8'), val(r, 'Calc', 'C22'))))
# 2. at the break-even purchase rate the profit is zero
def e2(w): w['Scenarios']['C8'] = M['M']['C']['bec']
scen('profit zero at break-even rate', e2, lambda r: (abs(val(r, 'Calc', 'C22')) < 1e-6 and abs(val(r, 'Calc', 'C29')) < 1e-9, 'profit %s gap %s' % (val(r, 'Calc', 'C22'), val(r, 'Calc', 'C29'))))
# 3. cost per visit blank: ads cost money but bring no visits
def e3(w): I(w)['C11'] = None
scen('cost per visit blank', e3, lambda r: (val(r, 'Calc', 'C6') == 0 and abs(val(r, 'Calc', 'C18') - 500) < 1e-12 and abs(val(r, 'Calc', 'C5') - 4000 * 0.4 * 0.25) < 1e-9, 'ads visits %s' % val(r, 'Calc', 'C6')))
# 4. your time not counted
def e4(w): I(w)['C21'] = 'N'
scen('time not counted', e4, lambda r: (val(r, 'Calc', 'C20') == 0 and abs(val(r, 'Calc', 'C22') - (M['M']['C']['profit'] + 400)) < 1e-6, 'profit %s' % val(r, 'Calc', 'C22')))
# 5. no list and no ad visits: zero buyers, blank ratios, no errors
def e5(w): I(w)['C9'] = 0; I(w)['C11'] = None
scen('zero buyers', e5, lambda r: (val(r, 'Calc', 'C8') == 0 and blank(val(r, 'Calc', 'C23')) and blank(val(r, 'Calc', 'C24')) and blank(val(r, 'Calc', 'C27')) and blank(val(r, 'Calc', 'C28')) and abs(val(r, 'Calc', 'C22') + (500 + 400 + 400)) < 1e-9, 'profit %s' % val(r, 'Calc', 'C22')))
# 6. refund window 45 days: refunds are paid back in month 2 on the cash received by then
def e6(w): I(w)['C17'] = 45
def c6(r):
    m = M['M']['C']; cash1 = m['full'] * 300 + m['plan'] * 110; cash2 = cash1 + m['plan'] * 110
    return val(r, 'Calc', 'E33') == 0 and abs(val(r, 'Calc', 'E34') - 0.08 * cash2) < 1e-9 and abs(val(r, 'Calc', 'F34') - cash2 * 0.92) < 1e-9, 'E34 %s' % val(r, 'Calc', 'E34')
scen('refund window 45 days', e6, c6)
# 7. one instalment equal to the full price: a payment plan changes nothing
def e7(w): I(w)['C7'] = 1; I(w)['C8'] = 300
scen('one instalment at full price', e7, lambda r: (abs(val(r, 'Calc', 'C11') - val(r, 'Calc', 'C8') * 300) < 1e-9 and abs(val(r, 'Calc', 'C33') - val(r, 'Calc', 'C11')) < 1e-9 and val(r, 'Calc', 'C34') == 0, 'gross %s' % val(r, 'Calc', 'C11')))
# 8. everyone on the payment plan: month 1 cash is one instalment per buyer
def e8(w): I(w)['C6'] = 1
scen('everyone on the plan', e8, lambda r: (abs(val(r, 'Calc', 'C33') - val(r, 'Calc', 'C8') * 110) < 1e-9 and abs(val(r, 'Calc', 'C11') - val(r, 'Calc', 'C8') * 330) < 1e-9 and val(r, 'Calc', 'C36') == 0, 'cash1 %s' % val(r, 'Calc', 'C33')))
# 9. no affiliates
def e9(w): I(w)['C12'] = 0
scen('no affiliate sales', e9, lambda r: (val(r, 'Calc', 'C17') == 0, 'aff %s' % val(r, 'Calc', 'C17')))
# 10. very high ad spend: a loss, buyers far below break-even
def e10(w): I(w)['C10'] = 50000; I(w)['C11'] = 500
scen('ad spend that does not pay back', e10, lambda r: (val(r, 'Calc', 'C22') < 0 and val(r, 'Calc', 'C29') < 0 and val(r, 'Calc', 'C27') > val(r, 'Calc', 'C8'), 'profit %s gap %s' % (val(r, 'Calc', 'C22'), val(r, 'Calc', 'C29'))))
# 11. price 0 and nobody on the plan: nothing to contribute, break-even not reachable
def e11(w): I(w)['C5'] = 0; I(w)['C6'] = 0
scen('price zero', e11, lambda r: (val(r, 'Calc', 'C27') == 'Not reachable' and blank(val(r, 'Calc', 'C28')) and blank(val(r, 'Calc', 'C29')), 'BE %r' % val(r, 'Calc', 'C27')))
# 12. worst scenario better than likely: columns are independent
def e12(w): w['Scenarios']['B8'] = 0.60
scen('worst column edited', e12, lambda r: (abs(val(r, 'Calc', 'B8') - (4000 * 0.25 * 0.15 + 100) * 0.6) < 1e-9 and abs(val(r, 'Calc', 'C8') - 125) < 1e-9, 'worst buyers %s' % val(r, 'Calc', 'B8')))
print('ALL OK' if not bad else 'FAILED'); sys.exit(1 if bad else 0)
