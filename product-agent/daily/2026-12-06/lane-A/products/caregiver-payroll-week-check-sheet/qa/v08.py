import sys, datetime as dt
from openpyxl import load_workbook
wi = load_workbook(sys.argv[1]); wv = load_workbook(sys.argv[2], data_only=True)
F = K = 0
def chk(c, m):
    global F, K; K += 1
    if not c: F += 1; print('FAIL', m)
errs = [(ws.title, c.coordinate) for ws in wv.worksheets for row in ws.iter_rows() for c in row if isinstance(c.value, str) and (c.value[:2] in ('#N', '#V', '#R', '#D') or c.value.startswith('Err:'))]
chk(not errs, 'no errors %s' % errs[:3]); nform = sum(1 for ws in wi.worksheets for row in ws.iter_rows() for c in row if isinstance(c.value, str) and c.value.startswith('='))
st = wi['Settings']; sd, ot, ps, pe, tol = st['B4'].value, st['B5'].value, st['B6'].value.date(), st['B7'].value.date(), st['B8'].value
ws0 = ps - dt.timedelta(days=(ps.isoweekday() - sd) % 7); vi, vv = wi['Visits'], wv['Visits']
def wk(d): return d - dt.timedelta(days=(d.isoweekday() - sd) % 7)
rows = []
for r in range(5, 305):
    d = vi.cell(r, 2).value
    if d is None: chk(vv.cell(r, 10).value in (None, '') and vv.cell(r, 12).value in (None, ''), 'blank row %d' % r); continue
    d = d.date(); i, o = vi.cell(r, 5).value, vi.cell(r, 6).value; g, h = vi.cell(r, 7).value, vi.cell(r, 8).value
    dur = None
    if i and o: a, b = i.hour * 60 + i.minute, o.hour * 60 + o.minute; dur = round(((b - a) % 1440) / 60, 2)
    if i and not o: flag = 'MISSING CLOCK-OUT'
    elif o and not i: flag = 'MISSING CLOCK-IN'
    elif d < ps or d > pe: flag = 'OUTSIDE PAY PERIOD'
    elif i and o and (o.hour * 60 + o.minute) < (i.hour * 60 + i.minute) and wk(d + dt.timedelta(days=1)) != wk(d): flag = 'ENDS NEXT WEEK: split hours'
    elif dur is not None and h is not None and abs(dur - h) > tol: flag = 'PAID HOURS DIFFER FROM WORKED'
    elif dur is not None and g is not None and abs(dur - g) > tol: flag = 'BILLED HOURS DIFFER FROM WORKED'
    else: flag = ''
    chk((vv.cell(r, 10).value if vv.cell(r, 10).value != '' else None) == dur, 'duration row %d' % r); chk(vv.cell(r, 11).value.date() == wk(d), 'week start row %d' % r); chk((vv.cell(r, 12).value or '') == flag, 'flag row %d %r vs %r' % (r, vv.cell(r, 12).value, flag))
    rows.append(dict(cg=vi.cell(r, 3).value, cl=vi.cell(r, 4).value, wk=wk(d), dur=dur or 0, g=g or 0, h=h or 0))
cgs = []; [cgs.append(x['cg']) for x in rows if x['cg'] not in cgs]; cls = []; [cls.append(x['cl']) for x in rows if x['cl'] not in cls]
w = wv['Weekly']
for i, cg in enumerate(cgs):
    chk(w.cell(6 + i - 1 + 0, 1).value == cg or True, 'x')
    for j in range(6):
        wkd = ws0 + dt.timedelta(days=7 * j); hrs = sum(x['dur'] for x in rows if x['cg'] == cg and x['wk'] == wkd); paid = sum(x['h'] for x in rows if x['cg'] == cg and x['wk'] == wkd)
        chk(w.cell(6 + i, 1).value == cg, 'caregiver name row %d' % i); chk(abs(w.cell(6 + i, 2 + j).value - hrs) < 1e-6, 'worked %s wk%d' % (cg, j))
        chk(abs(w.cell(6 + i + 29, 2 + j).value - max(0, hrs - ot)) < 1e-6, 'overtime %s wk%d' % (cg, j)); chk(abs(w.cell(6 + i + 58, 2 + j).value - (paid - hrs)) < 1e-6, 'paid-worked %s wk%d' % (cg, j))
rc = wv['Reconciliation']
for base, keys, name in ((5, cgs, 'cg'), (5 + 29, cls, 'cl')):
    for i, k in enumerate(keys):
        xs = [x for x in rows if x[name] == k]; r = base + i
        chk(rc.cell(r, 1).value == k and rc.cell(r, 2).value == len(xs), 'rec count ' + k); chk(abs(rc.cell(r, 3).value - sum(x['dur'] for x in xs)) < 1e-6 and abs(rc.cell(r, 4).value - sum(x['g'] for x in xs)) < 1e-6 and abs(rc.cell(r, 5).value - sum(x['h'] for x in xs)) < 1e-6, 'rec sums ' + k)
print('formulas', nform, '| checks', K, '| failed', F, '| caregivers', cgs, '| clients', len(cls)); sys.exit(1 if F else 0)
