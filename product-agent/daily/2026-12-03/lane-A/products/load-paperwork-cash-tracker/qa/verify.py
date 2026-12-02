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
d = lambda m, dd: dtm.date(2026, m, dd)
# 1. a 3% factoring fee: fees on the three factored loads, net cash and open net cash follow
def e1(w): w['Settings']['C7'] = 0.03
scen('factoring fee 3%', e1, lambda r: (abs(val(r, 'Loads', 'T7') - 72) < 1e-9 and abs(val(r, 'Loads', 'U10') - 1891.5) < 1e-9 and abs(val(r, 'Dashboard', 'C15') - 186) < 1e-9 and abs(val(r, 'Dashboard', 'C9') - (12350 - 114)) < 1e-9 and blank(val(r, 'Dashboard', 'A17')), 'fee %s cash %s' % (val(r, 'Dashboard', 'C15'), val(r, 'Dashboard', 'C9'))))
# 2. blank as-of date uses today's date: no errors and the first week is this week's Monday
def e2(w): w['Settings']['C5'] = None
def c2(r):
    today = dtm.date.today(); mon = today - dtm.timedelta(days=today.weekday()); ser = (mon - dtm.date(1899, 12, 30)).days
    return val(r, 'Dashboard', 'A22') == ser and val(r, 'Settings', 'C6') == (today - dtm.date(1899, 12, 30)).days, 'first week %s expected %s' % (val(r, 'Dashboard', 'A22'), ser)
scen('as-of date blank uses today', e2, c2)
# 3. POD received on L-1011: Missing POD becomes Ready to invoice
def e3(w): w['Loads']['I16'] = 'Y'
scen('POD received', e3, lambda r: (val(r, 'Loads', 'O16') == 'Ready to invoice' and val(r, 'Loads', 'P16') == 'Complete' and val(r, 'Dashboard', 'B6') == 1 and val(r, 'Dashboard', 'B7') == 3 and val(r, 'Dashboard', 'B5') == 4, 'O16 %r missing POD %s ready %s' % (val(r, 'Loads', 'O16'), val(r, 'Dashboard', 'B6'), val(r, 'Dashboard', 'B7'))))
# 4. invoice L-1012 on 06-19 with 30-day terms: becomes Invoiced, due 07-19, in the week of 07-13
def e4(w): w['Loads']['J17'] = d(6, 19); w['Loads']['K17'] = 30
scen('invoice entered', e4, lambda r: (val(r, 'Loads', 'O17') == 'Invoiced' and val(r, 'Loads', 'Q17') == (d(7, 19) - d(1899, 12, 30) if False else (dtm.date(2026, 7, 19) - dtm.date(1899, 12, 30)).days) and val(r, 'Loads', 'R17') == 11 and val(r, 'Dashboard', 'B8') == 7 and val(r, 'Dashboard', 'B5') == 3, 'O17 %r R17 %r open %s' % (val(r, 'Loads', 'O17'), val(r, 'Loads', 'R17'), val(r, 'Dashboard', 'B8'))))
# 5. L-1003 paid 06-29: Paid, 67 days to pay, broker C average = (35 + 67) / 2, open invoices fall to 5
def e5(w): w['Loads']['M8'] = d(6, 29); w['Loads']['N8'] = 1500
scen('payment entered', e5, lambda r: (val(r, 'Loads', 'O8') == 'Paid' and val(r, 'Loads', 'V8') == 67 and abs(val(r, 'Brokers', 'E8') - 51) < 1e-9 and val(r, 'Dashboard', 'B8') == 5 and val(r, 'Dashboard', 'B13') == 0, 'O8 %r avg %s open %s' % (val(r, 'Loads', 'O8'), val(r, 'Brokers', 'E8'), val(r, 'Dashboard', 'B8'))))
# 6. an invoiced load without terms: no due date, drops out of past-terms and the weekly view, stays in aging
def e6(w): w['Loads']['K11'] = None
scen('terms missing', e6, lambda r: (blank(val(r, 'Loads', 'Q11')) and blank(val(r, 'Loads', 'S11')) and blank(val(r, 'Loads', 'W11')) and val(r, 'Dashboard', 'B10') == 3 and val(r, 'Dashboard', 'B31') == 5 and val(r, 'Dashboard', 'B12') == 3, 'past terms %s weekly total %s' % (val(r, 'Dashboard', 'B10'), val(r, 'Dashboard', 'B31'))))
# 7. advance rate 80%: advance on the two open factored invoices (1,950 + 1,850)
def e7(w): w['Settings']['C8'] = 0.8
scen('advance rate', e7, lambda r: (abs(val(r, 'Dashboard', 'C16') - 3040) < 1e-9, 'advance %s' % val(r, 'Dashboard', 'C16')))
scen('advance blank', lambda w: None, lambda r: (blank(val(r, 'Dashboard', 'C16')) and 'Factoring fee % is blank' in val(r, 'Dashboard', 'A17'), 'A17 %r' % val(r, 'Dashboard', 'A17')))
# 8. aging limit changed to 20 days: five open invoices qualify and the label follows
def e8(w): w['Settings']['C9'] = 20
scen('aging limit 20', e8, lambda r: (val(r, 'Dashboard', 'B11') == 5 and '20 days or more' in val(r, 'Dashboard', 'A11'), 'n %s label %r' % (val(r, 'Dashboard', 'B11'), val(r, 'Dashboard', 'A11'))))
# 9. all loads removed: zeros, no errors
def e9(w):
    for rr in range(6, 66):
        for c in 'ABCDEFGHIJKLMN': w['Loads']['%s%d' % (c, rr)] = None
scen('no loads', e9, lambda r: (val(r, 'Dashboard', 'B5') == 0 and val(r, 'Dashboard', 'C8') == 0 and val(r, 'Dashboard', 'C31') == 0 and blank(val(r, 'Brokers', 'E6')) and val(r, 'Brokers', 'B6') == 0, 'unbilled %s' % val(r, 'Dashboard', 'B5')))
# 10. a new broker with no loads: zeros and a blank average
def e10(w): w['Brokers']['A10'] = 'Broker E (SAMPLE)'
scen('new broker without loads', e10, lambda r: (val(r, 'Brokers', 'B10') == 0 and val(r, 'Brokers', 'C10') == 0 and blank(val(r, 'Brokers', 'E10')), 'B10 %s' % val(r, 'Brokers', 'B10')))
# 11. delivered with no POD and no invoice, then the delivery date removed: In transit and no paperwork flag errors
def e11(w): w['Loads']['E19'] = None
scen('delivery date removed', e11, lambda r: (val(r, 'Loads', 'O19') == 'In transit' and val(r, 'Dashboard', 'B5') == 3, 'O19 %r' % val(r, 'Loads', 'O19')))
print('ALL OK' if not bad else 'FAILED'); sys.exit(1 if bad else 0)
