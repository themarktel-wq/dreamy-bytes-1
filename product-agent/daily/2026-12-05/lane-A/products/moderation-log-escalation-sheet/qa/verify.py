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
d = lambda m, dd: dtm.date(2026, m, dd)
# 1. repeat threshold 2: more members are flagged and the repeat list grows (sorted by incidents)
def e1(w): w['Settings']['C6'] = 2
scen('repeat threshold 2', e1, lambda r: (val(r, 'Summary', 'B12') == 8 and val(r, 'Members', 'F11') == 'Repeat' and val(r, 'Summary', 'A70') in ('@river_01', '@sparkfox', '@pine_88') and val(r, 'Summary', 'B77') == 2 and blank(val(r, 'Summary', 'A78')), 'repeat members %s list8 %r' % (val(r, 'Summary', 'B12'), val(r, 'Summary', 'A77'))))
# 2. a new incident for @echo under R5: second under that rule, the ladder suggests Note, action Warn differs
def e2(w):
    s = w['Incidents']
    for c, v in zip('ABCDEFGHIJ', [d(12, 2), '@echo', 'R5', '#help', 'ref-026', 'Warn', 'Mod B', 9, 'N', '']): s['%s31' % c] = v
scen('new incident', e2, lambda r: (val(r, 'Incidents', 'K31') == 1 and val(r, 'Incidents', 'L31') == 'Note' and val(r, 'Incidents', 'M31') == 'Differs from ladder' and val(r, 'Incidents', 'N31') == 2 and val(r, 'Summary', 'B5') == 26 and val(r, 'Summary', 'B20') == 1 and val(r, 'Summary', 'C20') == 9 and val(r, 'Members', 'B14') == 2 and val(r, 'Summary', 'B6') == 362, 'inc %s dec %s' % (val(r, 'Summary', 'B5'), val(r, 'Summary', 'B20'))))
# 3. a changed ladder: R3 second step Warn makes the sample's second R3 note for @river_01 differ
def e3(w): w['Rules']['D8'] = 'Warn'
scen('ladder edited', e3, lambda r: (val(r, 'Incidents', 'L8') == 'Warn' and val(r, 'Incidents', 'M8') == 'Differs from ladder' and val(r, 'Summary', 'B13') == 5, 'L8 %r B13 %s' % (val(r, 'Incidents', 'L8'), val(r, 'Summary', 'B13'))))
# 4. a rule id that is not on the Rules sheet: no suggestion, no errors
def e4(w): w['Incidents']['C6'] = 'R9'
scen('unknown rule id', e4, lambda r: (blank(val(r, 'Incidents', 'L6')) and blank(val(r, 'Incidents', 'M6')) and val(r, 'Incidents', 'K6') == 0 and val(r, 'Summary', 'B5') == 25, 'L6 %r' % val(r, 'Incidents', 'L6')))
# 5. blank rule id: ladder columns blank
def e5(w): w['Incidents']['C6'] = None
scen('blank rule id', e5, lambda r: (blank(val(r, 'Incidents', 'K6')) and blank(val(r, 'Incidents', 'L6')), 'K6 %r' % val(r, 'Incidents', 'K6')))
# 6. an empty log: zeros, blank ratios, no members, no top rules
def e6(w):
    for rr in range(6, 206):
        for c in 'ABCDEFGHIJ': w['Incidents']['%s%d' % (c, rr)] = None
scen('empty log', e6, lambda r: (val(r, 'Summary', 'B5') == 0 and val(r, 'Summary', 'B6') == 0 and blank(val(r, 'Summary', 'B8')) and blank(val(r, 'Summary', 'B10')) and val(r, 'Summary', 'B11') == 0 and blank(val(r, 'Members', 'A6')) and blank(val(r, 'Summary', 'B51')) and blank(val(r, 'Summary', 'A70')), 'incidents %s' % val(r, 'Summary', 'B5')))
# 7. a moderator who is not on the list: not counted per moderator, still counted in the totals
def e7(w): w['Incidents']['G6'] = 'Guest'
scen('moderator not listed', e7, lambda r: (val(r, 'Summary', 'B5') == 25 and sum(val(r, 'Summary', 'B%d' % k) or 0 for k in (60, 61, 62)) == 24, 'per moderator %s' % [val(r, 'Summary', 'B%d' % k) for k in (60, 61, 62)]))
# 8. the monthly summary starts in October
def e8(w): w['Settings']['C5'] = d(10, 1)
scen('summary start month', e8, lambda r: (val(r, 'Summary', 'B17') == 9 and val(r, 'Summary', 'B18') == 8 and val(r, 'Summary', 'B19') == 0 and val(r, 'Summary', 'A17') == (d(10, 1) - dtm.date(1899, 12, 30)).days, 'oct %s nov %s' % (val(r, 'Summary', 'B17'), val(r, 'Summary', 'B18'))))
# 9. ties between rules are ranked in rule order (R2 and R3 both have 6)
scen('tie between rules', lambda w: None, lambda r: (val(r, 'Summary', 'E34') == 2 and val(r, 'Summary', 'E35') == 3 and val(r, 'Summary', 'B51') == 'R1' and val(r, 'Summary', 'B52') == 'R2' and val(r, 'Summary', 'B53') == 'R3', 'ranks %s %s' % (val(r, 'Summary', 'E34'), val(r, 'Summary', 'E35'))))
# 10. escalate threshold lowered to 3: oak_tree and quill become Review
def e10(w): w['Settings']['C7'] = 3
scen('review threshold 3', e10, lambda r: (val(r, 'Members', 'F9') == 'Review for escalation' and val(r, 'Incidents', 'O12') == 'Review for escalation', 'F9 %r' % val(r, 'Members', 'F9')))
# 11. minutes edited: totals and the monthly table follow
def e11(w): w['Incidents']['H6'] = 105
scen('minutes edited', e11, lambda r: (val(r, 'Summary', 'B6') == 353 + 100 and val(r, 'Summary', 'C17') == 90 + 100 and val(r, 'Members', 'C6') == 25 + 100, 'total %s' % val(r, 'Summary', 'B6')))
# 12. last incident of a member follows a newer entry
def e12(w):
    s = w['Incidents']
    for c, v in zip('ABCDEFGHIJ', [d(12, 15), '@delta', 'R2', '#promo', 'ref-027', 'Warn', 'Mod A', 3, 'N', '']): s['%s31' % c] = v
scen('last incident updated', e12, lambda r: (val(r, 'Members', 'E12') == (d(12, 15) - dtm.date(1899, 12, 30)).days and val(r, 'Members', 'B12') == 3, 'last %s' % val(r, 'Members', 'E12')))
print('ALL OK' if not bad else 'FAILED'); sys.exit(1 if bad else 0)
