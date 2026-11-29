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
CB = [['Furniture', 23000], ['Lighting', 4500], ['Rugs and textiles', 4000], ['Window treatments', 1500], ['Art and accessories', 2500], ['Other', None]]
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
# 1. markup 0 on the sofa: price equals cost, profit 0, margin 0
def e1(w): w['Items']['I6'] = 0
scen('zero markup line', e1, lambda r: (abs(r['Items']['L6'].value - r['Items']['K6'].value) < 1e-9 and abs(r['Items']['M6'].value) < 1e-9 and r['Items']['N6'].value == 0 and r['Items']['P6'].value in (None, ''), 'L6 %s M6 %s' % (r['Items']['L6'].value, r['Items']['M6'].value)))
# 2. blank markup is flagged and priced at cost: the mirror line
scen('blank markup flagged', lambda w: None, lambda r: (r['Items']['P16'].value == 'Markup blank' and abs(r['Items']['L16'].value - r['Items']['K16'].value) < 1e-9 and r['Summary']['B11'].value == 1, 'flag %r count %s' % (r['Items']['P16'].value, r['Summary']['B11'].value)))
# 3. quantity 0: line cost is only shipping, no price each, no errors
def e3(w): w['Items']['E7'] = 0
scen('quantity zero', e3, lambda r: (abs(r['Items']['K7'].value - 120) < 1e-9 and r['Items']['O7'].value in (None, ''), 'K7 %s O7 %r' % (r['Items']['K7'].value, r['Items']['O7'].value)))
# 4. category not on the list: that line is not in any category and shows as unallocated
def e4(w): w['Items']['B14'] = 'Mystery'
scen('unlisted category', e4, lambda r: (abs(r['Summary']['B18'].value - r['Items']['L14'].value) < 1e-6 and r['Summary']['B18'].value > 0, 'unallocated %s vs line %s' % (r['Summary']['B18'].value, r['Items']['L14'].value)))
# 5. overall budget blank: uses the sum of category budgets (32000)
def e5(w): w['Inputs']['C7'] = None
scen('budget from categories', e5, lambda r: (r['Summary']['B15'].value == 33000 or abs(r['Summary']['B15'].value - sum(x[1] for x in CB if x[1])) < 1e-9, 'budget %s' % r['Summary']['B15'].value))
# 6. no budgets at all: variance blank and status says so
def e6(w):
    w['Inputs']['C7'] = None
    for i in range(6, 12): w['Categories']['B%d' % i] = None
scen('no budget', e6, lambda r: (r['Summary']['B16'].value in (None, '') and r['Summary']['B17'].value == 'No budget entered', 'status %r' % r['Summary']['B17'].value))
# 7. a tiny budget flips the status and the category status
def e7(w): w['Inputs']['C7'] = 10000; w['Categories']['B6'] = 5000
scen('over budget', e7, lambda r: (r['Summary']['B17'].value == 'Over budget' and r['Summary']['B16'].value < 0 and r['Categories']['H6'].value == 'Over budget', 'var %s' % r['Summary']['B16'].value))
# 8. schedule over 100% and under 100% messages
def e8(w): w['Schedule']['B8'] = 0.40
scen('schedule over 100%', e8, lambda r: ('over 100%' in r['Schedule']['A13'].value and r['Summary']['B20'].value < 0, r['Schedule']['A13'].value))
def e8b(w): w['Schedule']['B8'] = 0.10
scen('schedule under 100%', e8b, lambda r: ('under 100%' in r['Schedule']['A13'].value and r['Summary']['B20'].value > 0, r['Schedule']['A13'].value))
# 9. 100% discount: net cost 0, cost is shipping only, no division errors
def e9(w): w['Items']['G6'] = 1.0
scen('100% discount', e9, lambda r: (r['Items']['J6'].value == 0 and abs(r['Items']['K6'].value - 180) < 1e-9, 'K6 %s' % r['Items']['K6'].value))
# 10. all items deleted: zeros, no errors, margin blank
def e10(w):
    for rr in range(6, 46):
        for c in 'ABCDEFGHI': w['Items']['%s%d' % (c, rr)] = None
scen('no items', e10, lambda r: (r['Summary']['B6'].value == 0 and r['Summary']['B8'].value in (None, '') and r['Summary']['B12'].value in (None, '') and r['Summary']['B10'].value == 0, 'price %s margin %r' % (r['Summary']['B6'].value, r['Summary']['B8'].value)))
# 11. raising every markup by 10 points raises price by cost x 0.10 in total
def e11(w):
    for rr in range(6, 17): w['Items']['I%d' % rr] = (w['Items']['I%d' % rr].value or 0) + 0.10
scen('markup +10 points', e11, lambda r: (abs(r['Summary']['B6'].value - (M['tot_price'] + 0.10 * M['tot_cost'])) < 1e-6 and r['Summary']['B11'].value == 0, 'price %s' % r['Summary']['B6'].value))
print('ALL OK' if not bad else 'FAILED'); sys.exit(1 if bad else 0)
