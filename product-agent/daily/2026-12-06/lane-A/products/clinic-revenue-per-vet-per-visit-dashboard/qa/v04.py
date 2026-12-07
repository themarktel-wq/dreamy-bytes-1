import sys, datetime as dt
from openpyxl import load_workbook
wi = load_workbook(sys.argv[1]); wv = load_workbook(sys.argv[2], data_only=True)
F = K = 0
def chk(c, m):
    global F, K; K += 1
    if not c: F += 1; print('FAIL', m)
errs = [(ws.title, c.coordinate) for ws in wv.worksheets for row in ws.iter_rows() for c in row if isinstance(c.value, str) and (c.value[:2] in ('#N', '#V', '#R', '#D') or c.value.startswith('Err:'))]
chk(not errs, 'no errors'); nform = sum(1 for ws in wi.worksheets for row in ws.iter_rows() for c in row if isinstance(c.value, str) and c.value.startswith('='))
ii, iv = wi['Inputs'], wv['Inputs']; tg = wi['Targets']; T = [tg.cell(r, 2).value for r in range(5, 10)]
rows = {}
for r in range(5, 65):
    d = ii.cell(r, 1).value
    if d is None: continue
    d = d.date(); rev, vis, inv, new, vet, sup, area, hrs = [ii.cell(r, c).value for c in range(2, 10)]
    g = lambda c: iv.cell(r, c).value
    chk(abs(g(10) - rev * 12 / vet) < 1e-6 and abs(g(11) - rev / inv) < 1e-9 and abs(g(12) - rev / vis) < 1e-9 and abs(g(13) - rev * 12 / area) < 1e-6 and abs(g(14) - rev / hrs) < 1e-9 and abs(g(15) - new / vet) < 1e-9, 'calcs row %d' % r)
    rows[d] = dict(rev=rev, vet=vet, inv=inv, area=area, new=new, r=r)
ds = sorted(rows)
for k, d in enumerate(ds):
    ly = dt.date(d.year - 1, d.month, 1); r = rows[d]['r']; v = iv.cell(r, 17).value
    if ly in rows: chk(abs(v - (rows[d]['rev'] / rows[ly]['rev'] - 1)) < 1e-9, 'yoy %s' % d)
    else: chk(v in (None, ''), 'no yoy %s' % d)
    a = iv.cell(r, 18).value
    if k >= 2: chk(abs(a - sum(rows[x]['rev'] for x in ds[k - 2:k + 1]) / 3) < 1e-6, '3mo %s' % d)
    else: chk(a in (None, ''), 'no 3mo %s' % d)
db = wv['Dashboard']; last = ds[-1]; L = rows[last]; chk(db['B4'].value.date() == last and db['B5'].value == L['r'] - 4, 'latest month %s' % last)
chk(abs(db['B8'].value - L['rev']) < 1e-9 and abs(db['B9'].value - L['rev'] * 12 / L['vet']) < 1e-6 and abs(db['B10'].value - L['rev'] / L['inv']) < 1e-9 and abs(db['B11'].value - L['rev'] * 12 / L['area']) < 1e-6 and db['B12'].value == L['new'], 'dashboard values')
for i, (val, t) in enumerate([(L['rev'] * 12 / L['vet'], T[0]), (L['rev'] / L['inv'], T[1]), (L['rev'] * 12 / L['area'], T[2]), (L['new'], T[3])], 9): chk(db.cell(i, 5).value == ('On target' if val >= t else 'Below target') and abs(db.cell(i, 4).value - (val / t - 1)) < 1e-9, 'status row %d' % i)
yoy = L['rev'] / rows[dt.date(last.year - 1, last.month, 1)]['rev'] - 1; chk(abs(db['B13'].value - yoy) < 1e-9 and db['E13'].value == ('On target' if yoy >= T[4] / 100 else 'Below target') and abs(db['D13'].value - (yoy - T[4] / 100)) < 1e-9, 'yoy row')
for k in range(12):
    d = ds[-12 + k]; chk(db.cell(18 + k, 1).value.date() == d and abs(db.cell(18 + k, 2).value - rows[d]['rev']) < 1e-9, 'trend row %d' % k)
print('formulas', nform, '| checks', K, '| failed', F, '| latest', last); sys.exit(1 if F else 0)
