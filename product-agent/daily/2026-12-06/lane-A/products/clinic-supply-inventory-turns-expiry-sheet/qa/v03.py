import sys, datetime as dt
from openpyxl import load_workbook
wi = load_workbook(sys.argv[1]); wv = load_workbook(sys.argv[2], data_only=True)
F = 0; K = 0
def chk(c, m):
    global F, K; K += 1
    if not c: F += 1; print('FAIL', m)
errs = [(ws.title, c.coordinate, c.value) for ws in wv.worksheets for row in ws.iter_rows() for c in row if isinstance(c.value, str) and (c.value in ('#N/A', '#VALUE!', '#REF!', '#DIV/0!', '#NAME?', '#NUM!', '#NULL!') or c.value.startswith('Err:'))]
chk(not errs, 'no formula errors %s' % errs[:3])
nform = sum(1 for ws in wi.worksheets for row in ws.iter_rows() for c in row if isinstance(c.value, str) and c.value.startswith('='))
st = wi['Settings']; asof = st['B4'].value.date(); win = st['B6'].value; thr = st['B7'].value
it, iv = wi['Items'], wv['Items']; rows = []
for r in range(5, 205):
    if not it.cell(r, 2).value: 
        chk(iv.cell(r, 11).value in (None, '') and iv.cell(r, 16).value in (None, ''), 'blank row %d clean' % r); continue
    cost, price, onh, use, rp, oq = [it.cell(r, c).value for c in (4, 5, 6, 7, 8, 9)]; ex = it.cell(r, 10).value; ex = ex.date() if ex else None; cat = it.cell(r, 3).value
    val = onh * cost; cogs = use * 12 * cost; doh = onh / (use / 30) if use > 0 else None
    reo = 'REORDER' if onh <= rp else ''; dte = (ex - asof).days if ex else None
    ef = '' if dte is None else ('EXPIRED' if dte < 0 else ('EXPIRING' if dte <= win else '')); ov = 'OVERSTOCK' if doh is not None and doh > thr else ''
    g = lambda c: iv.cell(r, c).value
    chk(abs(g(11) - val) < 1e-6 and abs(g(12) - cogs) < 1e-6, 'value/cogs row %d' % r); chk((g(13) is None or g(13) == '') if doh is None else abs(g(13) - doh) < 1e-6, 'days on hand row %d' % r)
    chk((g(14) or '') == reo, 'reorder row %d' % r); chk(g(15) == dte or (g(15) in (None, '') and dte is None), 'days to expiry row %d' % r); chk((g(16) or '') == ef, 'expiry flag row %d' % r); chk((g(17) or '') == ov, 'overstock row %d' % r)
    chk(abs(g(18) - (price - cost) / price) < 1e-9, 'margin row %d' % r)
    rows.append(dict(r=r, name=it.cell(r, 2).value, cat=cat, val=val, cogs=cogs, doh=doh, reo=reo, dte=dte, ef=ef, ov=ov, onh=onh, oq=oq))
cv = wv['Categories']
for i, cat in enumerate(['Pharmacy', 'Retail food', 'Supplies']):
    rr = 5 + i; rs = [x for x in rows if x['cat'] == cat]; v = sum(x['val'] for x in rs); c = sum(x['cogs'] for x in rs)
    chk(cv.cell(rr, 1).value == cat and cv.cell(rr, 2).value == len(rs), 'cat count ' + cat); chk(abs(cv.cell(rr, 3).value - v) < 1e-6 and abs(cv.cell(rr, 4).value - c) < 1e-6, 'cat value/cogs ' + cat)
    chk(abs(cv.cell(rr, 5).value - c / v) < 1e-9 and abs(cv.cell(rr, 6).value - v / (c / 365)) < 1e-6, 'turns/days ' + cat); chk(cv.cell(rr, 7).value == sum(1 for x in rs if x['reo']) and cv.cell(rr, 8).value == sum(1 for x in rs if x['ef']), 'flags ' + cat)
chk(cv['C10'].value and abs(cv['C10'].value - sum(x['val'] for x in rows)) < 1e-6 and cv['B10'].value == len(rows), 'totals')
# watch lists
w = wv['Watch']
exp = sorted([x for x in rows if x['ef']], key=lambda x: (x['dte'], x['r'])); got = [w.cell(5 + i, 2).value for i in range(30) if w.cell(5 + i, 2).value]
chk(got == [x['name'] for x in exp], 'expiring list order (%d vs %d)' % (len(got), len(exp)))
ovr = sorted([x for x in rows if x['ov']], key=lambda x: (-x['doh'], -x['r'])); got = [w.cell(5 + i, 6).value for i in range(30) if w.cell(5 + i, 6).value]
chk(got == [x['name'] for x in ovr], 'overstock list order (%d vs %d)' % (len(got), len(ovr)))
ro = [x for x in rows if x['reo']]; got = [w.cell(5 + i, 10).value for i in range(30) if w.cell(5 + i, 10).value]
chk(got == [x['name'] for x in ro], 'reorder list (%d vs %d)' % (len(got), len(ro)))
# the spec's worked example: value 400, annual COGS 2400 -> turns 6 (checked in the edge file)
print('formulas', nform, '| checks', K, '| failed', F, '| expiring', len([x for x in rows if x['ef']]), 'overstock', len([x for x in rows if x['ov']]), 'reorder', len(ro))
sys.exit(1 if F else 0)
