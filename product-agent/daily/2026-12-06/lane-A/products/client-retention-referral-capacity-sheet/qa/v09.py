import sys, datetime as dt
from openpyxl import load_workbook
wi = load_workbook(sys.argv[1]); wv = load_workbook(sys.argv[2], data_only=True)
F = K = 0
def chk(c, m):
    global F, K; K += 1
    if not c: F += 1; print('FAIL', m)
errs = [(ws.title, c.coordinate) for ws in wv.worksheets for row in ws.iter_rows() for c in row if isinstance(c.value, str) and (c.value[:2] in ('#N', '#V', '#R', '#D') or c.value.startswith('Err:'))]
chk(not errs, 'no errors'); nform = sum(1 for ws in wi.worksheets for row in ws.iter_rows() for c in row if isinstance(c.value, str) and c.value.startswith('='))
st = wi['Settings']; asof = st['B4'].value.date(); ps = st['B6'].value.date(); pe = asof; w0 = st['B8'].value.date()
ci, cv = wi['Clients'], wv['Clients']; cl = []
for r in range(5, 205):
    s = ci.cell(r, 2).value
    if s is None: continue
    s = s.date(); e = ci.cell(r, 3).value; e = e.date() if e else None; h = ci.cell(r, 4).value
    act = 'Yes' if s <= asof and (e is None or e > asof) else 'No'; ten = round(((e if e and e < asof else asof) - s).days / 30.4375, 1)
    ended = 1 if e and ps <= e <= pe else 0; a0 = 1 if s <= ps and (e is None or e > ps) else 0; a1 = 1 if s <= pe and (e is None or e > pe) else 0
    chk(cv.cell(r, 7).value == act and abs(cv.cell(r, 8).value - ten) < 0.051 and cv.cell(r, 9).value == ended and cv.cell(r, 10).value == a0 and cv.cell(r, 11).value == a1, 'client row %d' % r)
    cl.append(dict(s=s, e=e, h=h, ten=ten, ended=ended, a0=a0, a1=a1, src=ci.cell(r, 5).value))
sm = wv['Summary']; avg = (sum(x['a0'] for x in cl) + sum(x['a1'] for x in cl)) / 2
chk(sm['B5'].value == sum(x['ended'] for x in cl) and sm['B6'].value == sum(x['a0'] for x in cl) and sm['B7'].value == sum(x['a1'] for x in cl), 'counts'); chk(abs(sm['B9'].value - sum(x['ended'] for x in cl) / avg) < 1e-9, 'turnover'); chk(abs(sm['B10'].value - sum(x['ten'] for x in cl) / len(cl)) < 0.051, 'tenure')
ri = wi['Referrals']; rv = wv['Referrals']; rf = []
for r in range(5, 205):
    d = ri.cell(r, 1).value
    if d is None: continue
    d = d.date(); out, rs, av, hrs, src = ri.cell(r, 4).value, ri.cell(r, 5).value, ri.cell(r, 6).value, ri.cell(r, 3).value, ri.cell(r, 2).value
    stf = 'Yes' if out == 'Declined' and av == 'N' else 'No'; chk(rv.cell(r, 7).value == stf, 'staffing flag row %d' % r); rf.append(dict(d=d, out=out, rs=rs, stf=stf, h=hrs, src=src))
inp = [x for x in rf if ps <= x['d'] <= pe]
chk(sm['B11'].value == len(inp) and sm['B12'].value == sum(1 for x in inp if x['out'] == 'Declined') and sm['B13'].value == sum(1 for x in inp if x['stf'] == 'Yes') and sm['B14'].value == sum(x['h'] for x in inp if x['stf'] == 'Yes'), 'referral counts')
for i, rs in enumerate(['No caregiver available', 'Outside service area', 'Below our minimum hours', 'Outside our services', 'Other']): chk(sm.cell(18 + i, 1).value == rs and sm.cell(18 + i, 2).value == sum(1 for x in inp if x['rs'] == rs), 'decline reason ' + rs)
srcs = ['Hospital discharge office', 'Family referral', 'Website', 'Community group']; acc = {s: sum(x['h'] for x in inp if x['src'] == s and x['out'] == 'Accepted') for s in srcs}
order = sorted(srcs, key=lambda s: (-acc[s], srcs.index(s))); chk([sm.cell(30 + i, 1).value for i in range(4)] == order and [sm.cell(30 + i, 2).value for i in range(4)] == [acc[s] for s in order], 'sources ranked %s' % order)
cp = wv['Capacity']; ci2 = wi['Capacity']
for j in range(16):
    r = 5 + j; a = w0 + dt.timedelta(days=7 * j); b = a + dt.timedelta(days=6); sold = sum(x['h'] for x in cl if x['s'] <= b and (x['e'] is None or x['e'] >= a)); avail = ci2.cell(r, 3).value
    chk(cp.cell(r, 1).value.date() == a and cp.cell(r, 4).value == sold and cp.cell(r, 5).value == avail - sold and abs(cp.cell(r, 6).value - sold / avail) < 1e-9, 'capacity week %d' % j); chk(cp.cell(r, 7).value == ('OVER CAPACITY' if avail - sold < 0 else 'FULL' if avail == sold else 'room'), 'status wk %d' % j)
print('formulas', nform, '| checks', K, '| failed', F, '| turnover', sm['B9'].value, '| statuses', sorted(set(cp.cell(5 + j, 7).value for j in range(16)))); sys.exit(1 if F else 0)
