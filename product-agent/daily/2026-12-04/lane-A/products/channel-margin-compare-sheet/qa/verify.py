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
CHs = lambda w: w['Channels']
# 1. the plan's example: price 30, COGS 8, marketplace fees 3.30 -> 18.70; wholesale 15 - 8 = 7
scen('plan example', lambda w: None, lambda r: (abs(val(r, 'Compare', 'D6') - 18.70) < 1e-12 and abs(val(r, 'Compare', 'G6') - 7) < 1e-12 and val(r, 'Compare', 'L6') == 'Marketplace' and abs(val(r, 'Compare', 'O6') - 15) < 1e-12, 'mp %s ws %s' % (val(r, 'Compare', 'D6'), val(r, 'Compare', 'G6'))))
# 2. own shop with no ads cost beats the marketplace for the candle
def e2(w): CHs(w)['C16'] = 0
scen('own shop without ad cost', e2, lambda r: (abs(val(r, 'Compare', 'E6') - (30 - 8 - (0.029 * 30 + 0.3))) < 1e-12 and val(r, 'Compare', 'L6') == 'Own shop' and val(r, 'Compare', 'P6') == 2 and val(r, 'Compare', 'Q6') == 1, 'best %s' % val(r, 'Compare', 'L6')))
# 3. marketplace ads of 10% of price
def e3(w): CHs(w)['C10'] = 0.10
scen('marketplace ads 10%', e3, lambda r: (abs(val(r, 'Compare', 'D6') - (30 - 8 - (0.2 + 0.195 * 30 + 0.25))) < 1e-12, 'mp %s' % val(r, 'Compare', 'D6')))
# 4. fewer units per event: higher fixed cost per unit and a bigger break-even
def e4(w): CHs(w)['C22'] = 20
scen('units per event 20', e4, lambda r: (abs(val(r, 'Compare', 'F6') - (30 - 8 - 160 / 20 - (0.026 * 30 + 0.1))) < 1e-12 and abs(val(r, 'Compare', 'N6') - 160 / (22 - 0.88)) < 1e-12 and abs(val(r, 'Summary', 'B12') - 8) < 1e-12, 'fair %s' % val(r, 'Compare', 'F6')))
# 5. units per event 0: no division by zero, break-even still computed from the event costs
def e5(w): CHs(w)['C22'] = 0
scen('units per event zero', e5, lambda r: (abs(val(r, 'Compare', 'F6') - (30 - 8 - 0.88)) < 1e-12 and blank(val(r, 'Summary', 'B12')) and abs(val(r, 'Compare', 'N6') - 160 / 21.12) < 1e-12, 'fair %s' % val(r, 'Compare', 'F6')))
# 6. half of the fair sales by card
def e6(w): CHs(w)['C25'] = 0.5
scen('card share 50%', e6, lambda r: (abs(val(r, 'Compare', 'F6') - (30 - 8 - 160 / 60 - 0.5 * 0.88)) < 1e-12, 'fair %s' % val(r, 'Compare', 'F6')))
# 7. wholesale price override for the candle: 18 -> net 10, margin 10 / 18
def e7(w): w['Products']['D6'] = 18
scen('wholesale override', e7, lambda r: (abs(val(r, 'Compare', 'G6') - 10) < 1e-12 and abs(val(r, 'Compare', 'K6') - 10 / 18) < 1e-12 and abs(val(r, 'Compare', 'O6') - 18) < 1e-12 and val(r, 'Compare', 'L6') == 'Marketplace', 'ws %s' % val(r, 'Compare', 'G6')))
# 8. wholesale share 70% makes wholesale win nowhere but raises its net exactly
def e8(w): CHs(w)['C28'] = 0.7
scen('wholesale share 70%', e8, lambda r: (abs(val(r, 'Compare', 'G6') - (21 - 8)) < 1e-12, 'ws %s' % val(r, 'Compare', 'G6')))
# 9. retail price 0 and COGS above price: blank row cells and negative nets with no errors
def e9(w): w['Products']['C7'] = 0; w['Products']['B8'] = 20
scen('zero price and loss-making product', e9, lambda r: (blank(val(r, 'Compare', 'D7')) and blank(val(r, 'Compare', 'L7')) and blank(val(r, 'Compare', 'N7')) and val(r, 'Compare', 'D8') < 0 and val(r, 'Compare', 'H8') < 0 and val(r, 'Compare', 'N8') == 'No profit per unit at this price' and val(r, 'Summary', 'B9') >= 1, 'D8 %s N8 %r' % (val(r, 'Compare', 'D8'), val(r, 'Compare', 'N8'))))
# 10. all products removed: zero counts and blank averages
def e10(w):
    for rr in range(6, 46):
        for c in 'ABCD': w['Products']['%s%d' % (c, rr)] = None
scen('no products', e10, lambda r: (val(r, 'Summary', 'B4') == 0 and val(r, 'Summary', 'B6') == 0 and blank(val(r, 'Summary', 'B7')) and blank(val(r, 'Summary', 'B8')), 'B4 %s' % val(r, 'Summary', 'B4')))
# 11. a tie goes to the first channel and ranks share a number
def e11(w):
    for c, v in (('C6', 0), ('C7', 0), ('C8', 0), ('C9', 0), ('C10', 0), ('C11', 0), ('C14', 0), ('C15', 0), ('C16', 0), ('C17', 0)): CHs(w)[c] = v
    CHs(w)['C20'] = 0; CHs(w)['C21'] = 0; CHs(w)['C23'] = 0; CHs(w)['C24'] = 0; CHs(w)['C28'] = 1
scen('all channels equal', e11, lambda r: (val(r, 'Compare', 'L6') == 'Marketplace' and all(val(r, 'Compare', '%s6' % c) == 1 for c in 'PQRS') and abs(val(r, 'Compare', 'D6') - 22) < 1e-12, 'best %s ranks %s' % (val(r, 'Compare', 'L6'), [val(r, 'Compare', '%s6' % c) for c in 'PQRS'])))
# 12. a fifth product added in a spare row
def e12(w): w['Products']['A12'] = 'New item'; w['Products']['B12'] = 10; w['Products']['C12'] = 40
scen('product added', e12, lambda r: (val(r, 'Compare', 'A12') == 'New item' and abs(val(r, 'Compare', 'D12') - (40 - 10 - (0.2 + 0.095 * 40 + 0.25))) < 1e-12 and val(r, 'Summary', 'B4') == 7, 'D12 %s' % val(r, 'Compare', 'D12')))
print('ALL OK' if not bad else 'FAILED'); sys.exit(1 if bad else 0)
